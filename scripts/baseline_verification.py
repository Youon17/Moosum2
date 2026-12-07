#!/usr/bin/env python3
"""Baseline verification: which global model is best over the Maldives?

1. Downloads historical airport observations (METAR) for the Maldives airports
   from the Iowa Environmental Mesonet (IEM) archive.
2. Downloads archived forecasts at fixed lead times (day 1 = 24-47 h ahead,
   day 3 = 72-95 h ahead) for several global models from the Open-Meteo
   Previous Runs API.
3. Scores each model against observations (bias, MAE, RMSE, rain skill),
   by station, lead time and monsoon season, plus a simple multi-model mean
   and a bias-corrected multi-model mean (trained on the first part of the
   period, tested on the rest).

Outputs (committed by the workflow):
    data/obs/metar_history/<ICAO>.csv.gz
    data/forecasts/previous_runs/<ICAO>_<model>.csv.gz
    reports/baseline/scores.csv
    reports/baseline/README.md   (human-readable summary)

Downloads are cached, so re-running only fetches what is missing.
Data: IEM (free), Open-Meteo (CC BY 4.0, free non-commercial tier).
"""
from __future__ import annotations

import io
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

# ----------------------------------------------------------------- settings
START = date(2025, 1, 1)
END = date(2026, 11, 30)
TEST_START = pd.Timestamp("2026-01-01", tz="UTC")   # train < this <= test

STATIONS = {  # ICAO: (name, lat, lon)
    "VRMM": ("Male (Velana)", 4.1918, 73.5291),
    "VRMH": ("Hanimaadhoo", 6.7443, 73.1705),
    "VRMK": ("Kadhdhoo", 1.8592, 73.5219),
    "VRMT": ("Kaadedhdhoo", 0.4883, 72.9969),
    "VRMG": ("Gan (Addu)", -0.6934, 73.1556),
}

# Open-Meteo model identifiers. Unavailable ones are skipped automatically.
MODELS = {
    "ecmwf_ifs025": "ECMWF IFS (0.25°)",
    "ecmwf_aifs025_single": "ECMWF AIFS (AI)",
    "gfs_global": "NOAA GFS",
    "icon_global": "DWD ICON",
    "ukmo_global_deterministic_10km": "UK Met Office",
    "meteofrance_arpege_world": "Météo-France ARPEGE",
    "jma_gsm": "JMA GSM",
    "gem_global": "Canada GEM",
    "cma_grapes_global": "CMA GRAPES",
    "bom_access_global": "BoM ACCESS-G",
}
LEADS = [1, 3]  # days
VARS = {  # open-meteo name -> our name
    "temperature_2m": "temp",
    "dew_point_2m": "dew",
    "wind_speed_10m": "wspd",
    "wind_direction_10m": "wdir",
    "precipitation": "precip",
}

ROOT = Path(__file__).resolve().parent.parent
OBS_DIR = ROOT / "data" / "obs" / "metar_history"
FC_DIR = ROOT / "data" / "forecasts" / "previous_runs"
REPORT_DIR = ROOT / "reports" / "baseline"
UA = {"User-Agent": "Moosum2-Maldives-weather/0.1 (github.com/Youon17/Moosum2)"}

RAIN_CODES = ("RA", "DZ", "SH", "TS")
SEASONS = {12: "NE monsoon", 1: "NE monsoon", 2: "NE monsoon", 3: "NE monsoon",
           4: "Transition", 11: "Transition",
           5: "SW monsoon", 6: "SW monsoon", 7: "SW monsoon",
           8: "SW monsoon", 9: "SW monsoon", 10: "SW monsoon"}


def http_get(url: str, retries: int = 5, timeout: int = 180) -> bytes:
    for attempt in range(1, retries + 1):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            body = e.read()[:300].decode("utf-8", "replace")
            if e.code == 400:   # bad request (e.g. unknown model): don't retry
                raise ValueError(body) from e
            wait = 60 if e.code == 429 else 10 * attempt
            print(f"  HTTP {e.code}, retry in {wait}s: {body}", file=sys.stderr)
        except (urllib.error.URLError, TimeoutError) as e:
            wait = 10 * attempt
            print(f"  {e}, retry in {wait}s", file=sys.stderr)
        if attempt < retries:
            time.sleep(wait)
    raise RuntimeError(f"failed after {retries} attempts: {url}")


# --------------------------------------------------------------- observations
def fetch_obs(icao: str) -> pd.DataFrame:
    """Hourly observations: temp, dew (°C), wspd (kt), wdir (deg), rain (0/1)."""
    path = OBS_DIR / f"{icao}.csv.gz"
    if path.exists():
        raw = pd.read_csv(path)
    else:
        params = [("station", icao), ("data", "tmpf"), ("data", "dwpf"),
                  ("data", "drct"), ("data", "sknt"), ("data", "gust"),
                  ("data", "wxcodes"), ("data", "metar"),
                  ("year1", START.year), ("month1", START.month), ("day1", START.day),
                  ("year2", END.year), ("month2", END.month), ("day2", END.day),
                  ("tz", "Etc/UTC"), ("format", "onlycomma"), ("latlon", "no"),
                  ("missing", "empty"), ("trace", "empty"),
                  ("report_type", 3), ("report_type", 4)]
        url = ("https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?"
               + urllib.parse.urlencode(params))
        print(f"obs {icao}: downloading from IEM")
        raw = pd.read_csv(io.BytesIO(http_get(url)))
        OBS_DIR.mkdir(parents=True, exist_ok=True)
        raw.to_csv(path, index=False, compression="gzip")
    return hourly_obs(raw)


def hourly_obs(raw: pd.DataFrame) -> pd.DataFrame:
    if raw.empty:
        return pd.DataFrame(columns=["time", "temp", "dew", "wspd", "wdir", "rain"])
    df = raw.copy()
    df["valid"] = pd.to_datetime(df["valid"], utc=True)
    df["time"] = df["valid"].dt.round("h")
    df["offset"] = (df["valid"] - df["time"]).abs()
    df = df[df["offset"] <= pd.Timedelta(minutes=15)]
    df = df.sort_values("offset").drop_duplicates("time").sort_values("time")
    num = lambda c: pd.to_numeric(df.get(c), errors="coerce")
    wx = df.get("wxcodes", pd.Series("", index=df.index)).fillna("").astype(str)
    rain = wx.apply(lambda s: int(any(code in tok and not tok.startswith("VC")
                                      for tok in s.split() for code in RAIN_CODES)))
    out = pd.DataFrame({
        "time": df["time"],
        "temp": (num("tmpf") - 32) * 5 / 9,
        "dew": (num("dwpf") - 32) * 5 / 9,
        "wspd": num("sknt"),
        "wdir": num("drct"),
        "rain": rain,
    })
    return out.reset_index(drop=True)


# ------------------------------------------------------------------ forecasts
def fetch_forecast(icao: str, model: str) -> pd.DataFrame | None:
    """Long format: time, lead (days), temp, dew, wspd, wdir, precip."""
    path = FC_DIR / f"{icao}_{model}.csv.gz"
    if path.exists():
        return pd.read_csv(path, parse_dates=["time"])
    _, lat, lon = STATIONS[icao]
    hourly = [f"{v}_previous_day{d}" for d in LEADS for v in VARS]
    params = {
        "latitude": lat, "longitude": lon, "models": model,
        "hourly": ",".join(hourly), "start_date": START.isoformat(),
        "end_date": END.isoformat(), "timezone": "GMT",
        "wind_speed_unit": "kn", "cell_selection": "nearest",
    }
    url = ("https://previous-runs-api.open-meteo.com/v1/forecast?"
           + urllib.parse.urlencode(params))
    print(f"forecast {icao} {model}: downloading")
    try:
        js = json.loads(http_get(url))
    except ValueError as e:
        print(f"  skipped ({e})")
        return None
    h = js.get("hourly", {})
    times = pd.to_datetime(h.get("time", []), utc=True)
    frames = []
    for d in LEADS:
        cols = {}
        for v, short in VARS.items():
            key = next((k for k in h if k.startswith(f"{v}_previous_day{d}")), None)
            cols[short] = h[key] if key else [None] * len(times)
        f = pd.DataFrame(cols)
        f.insert(0, "lead", d)
        f.insert(0, "time", times)
        frames.append(f)
    df = pd.concat(frames, ignore_index=True)
    df = df.dropna(subset=["temp", "wspd"], how="all")
    if df.empty:
        print("  no data returned")
        return None
    FC_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False, compression="gzip")
    time.sleep(2)  # stay well under Open-Meteo rate limits
    return df


# -------------------------------------------------------------------- scoring
def angdiff(a, b):
    return np.abs((a - b + 180) % 360 - 180)


def continuous_scores(m: pd.DataFrame) -> dict:
    out = {}
    for v in ("temp", "dew", "wspd"):
        ok = m[[f"{v}_f", f"{v}_o"]].dropna()
        if len(ok) < 50:
            continue
        err = ok[f"{v}_f"] - ok[f"{v}_o"]
        out[f"{v}_n"] = len(ok)
        out[f"{v}_bias"] = err.mean()
        out[f"{v}_mae"] = err.abs().mean()
        out[f"{v}_rmse"] = np.sqrt((err ** 2).mean())
    ok = m[["wdir_f", "wdir_o", "wspd_o"]].dropna()
    ok = ok[ok["wspd_o"] >= 5]   # direction only meaningful in real wind
    if len(ok) >= 50:
        out["wdir_mae"] = angdiff(ok["wdir_f"], ok["wdir_o"]).mean()
    return out


def rain_scores(m: pd.DataFrame) -> dict:
    """6-hour windows: observed rain if any report has rain; forecast rain if
    the 6 h total is at least 1 mm. Windows need at least 4 reports."""
    d = m[["time", "precip_f", "rain_o"]].dropna().copy()
    if d.empty:
        return {}
    d["win"] = d["time"].dt.floor("6h")
    g = d.groupby("win").agg(n=("rain_o", "size"), o=("rain_o", "max"),
                             f=("precip_f", "sum"))
    g = g[g["n"] >= 4]
    if len(g) < 50:
        return {}
    o, f = g["o"] == 1, g["f"] >= 1.0
    hits, fa, miss = (o & f).sum(), (~o & f).sum(), (o & ~f).sum()
    cn = (~o & ~f).sum()
    total = hits + fa + miss + cn
    rand = (hits + fa) * (hits + miss) / total
    ets = (hits - rand) / (hits + fa + miss - rand) if (hits + fa + miss - rand) else np.nan
    return {
        "rain_windows": len(g),
        "rain_obs_freq": o.mean(),
        "rain_pod": hits / (hits + miss) if hits + miss else np.nan,
        "rain_far": fa / (hits + fa) if hits + fa else np.nan,
        "rain_freq_bias": (hits + fa) / (hits + miss) if hits + miss else np.nan,
        "rain_ets": ets,
    }


def match(obs: pd.DataFrame, fc: pd.DataFrame) -> pd.DataFrame:
    o = obs.rename(columns={c: f"{c}_o" for c in ("temp", "dew", "wspd", "wdir", "rain")})
    f = fc.rename(columns={c: f"{c}_f" for c in ("temp", "dew", "wspd", "wdir", "precip")})
    # precip_f needs every hour (for 6 h sums), so keep all forecast hours
    m = f.merge(o, on="time", how="left")
    m["season"] = m["time"].dt.month.map(SEASONS)
    return m


def multimodel_mean(fcs: dict[str, pd.DataFrame]) -> pd.DataFrame | None:
    if len(fcs) < 3:
        return None
    stack = pd.concat([f.assign(model=k) for k, f in fcs.items()])
    rad = np.deg2rad(stack["wdir"])
    stack["u"], stack["v"] = np.sin(rad), np.cos(rad)
    g = stack.groupby(["time", "lead"])
    mm = g[["temp", "dew", "wspd", "precip", "u", "v"]].mean()
    mm["members"] = g["temp"].count()
    mm = mm[mm["members"] >= 3]
    mm["wdir"] = (np.rad2deg(np.arctan2(mm["u"], mm["v"])) + 360) % 360
    return mm.drop(columns=["u", "v", "members"]).reset_index()


def bias_corrected(m: pd.DataFrame) -> pd.DataFrame:
    """Remove the mean error by hour of day, learned on the training period."""
    m = m.copy()
    m["hour"] = m["time"].dt.hour
    train = m[m["time"] < TEST_START]
    for v in ("temp", "dew", "wspd"):
        bias = (train[f"{v}_f"] - train[f"{v}_o"]).groupby(train["hour"]).mean()
        m[f"{v}_f"] = m[f"{v}_f"] - m["hour"].map(bias).fillna(0)
    m["wspd_f"] = m["wspd_f"].clip(lower=0)
    return m.drop(columns="hour")


def score_rows(m: pd.DataFrame, station: str, model: str) -> list[dict]:
    rows = []
    for lead, ml in m.groupby("lead"):
        groups = [("All", ml)] + list(ml.groupby("season"))
        groups += [("Test period (2026)", ml[ml["time"] >= TEST_START])]
        for season, part in groups:
            r = {"station": station, "model": model, "lead_day": lead, "subset": season}
            r.update(continuous_scores(part))
            r.update(rain_scores(part))
            rows.append(r)
    return rows


# --------------------------------------------------------------------- report
def model_label(k: str) -> str:
    return {"MULTI_MEAN": "Multi-model mean",
            "MULTI_MEAN_BC": "Multi-model mean, bias-corrected"}.get(k, MODELS.get(k, k))


def ranking_table(s: pd.DataFrame, col: str, lead: int, subset: str,
                  ascending=True, fmt="{:.2f}", target: float | None = None) -> str:
    """Rank models by the station-average of `col`. With `target`, rank by
    closeness of that average to the target (e.g. bias 0, frequency bias 1)."""
    d = s[(s["lead_day"] == lead) & (s["subset"] == subset)].dropna(subset=[col])
    if d.empty:
        return "_No data._\n"
    # average across stations, weighting each station equally
    piv = d.pivot_table(index="model", columns="station", values=col)
    piv = piv.dropna(axis=1, how="all")
    complete = piv.dropna()        # only models with data at every station
    if complete.empty:
        return "_No data._\n"
    complete = complete.assign(mean=complete.mean(axis=1))
    if target is not None:
        complete = complete.assign(_k=(complete["mean"] - target).abs()).sort_values("_k").drop(columns="_k")
    else:
        complete = complete.sort_values("mean", ascending=ascending)
    cols = [c for c in complete.columns if c != "mean"]
    lines = ["| Rank | Model | All stations | " + " | ".join(cols) + " |",
             "|---|---|---|" + "---|" * len(cols)]
    for i, (k, row) in enumerate(complete.iterrows(), 1):
        cells = " | ".join(fmt.format(row[c]) for c in cols)
        lines.append(f"| {i} | {model_label(k)} | **{fmt.format(row['mean'])}** | {cells} |")
    return "\n".join(lines) + "\n"


def write_report(scores: pd.DataFrame, coverage: list[dict]) -> None:
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    scores.to_csv(REPORT_DIR / "scores.csv", index=False, float_format="%.4f")
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    md = [f"# Baseline verification — Maldives airports\n",
          f"Generated {now}. Period {START} to {END}. "
          f"Forecasts: Open-Meteo Previous Runs API (CC BY 4.0). "
          f"Observations: METAR via Iowa Environmental Mesonet.\n",
          "Lead day 1 = forecasts issued 24–47 h earlier; lead day 3 = 72–95 h earlier. "
          "Lower MAE is better. Models are ranked by the average over stations "
          "(only models with data at every station are ranked).\n",
          "## Data coverage\n",
          "| Station | Hourly obs | Rain reports | Models with data |",
          "|---|---|---|---|"]
    for c in coverage:
        md.append(f"| {c['station']} | {c['obs_hours']} | {c['rain_hours']} | {c['models']} |")
    md.append("")
    sections = [  # title, column, ascending, format, target
        ("Wind speed — MAE (knots)", "wspd_mae", True, "{:.2f}", None),
        ("Wind speed — bias (knots, + = forecast too strong)", "wspd_bias", True, "{:+.2f}", 0.0),
        ("Wind direction — mean absolute error (degrees, obs ≥ 5 kt)", "wdir_mae", True, "{:.0f}", None),
        ("Temperature — MAE (°C)", "temp_mae", True, "{:.2f}", None),
        ("Dew point — MAE (°C)", "dew_mae", True, "{:.2f}", None),
        ("Rain in 6 h — Equitable Threat Score (higher is better)", "rain_ets", False, "{:.3f}", None),
        ("Rain in 6 h — frequency bias (1 = right number of rain forecasts)", "rain_freq_bias", True, "{:.2f}", 1.0),
    ]
    # The bias-corrected blend was trained on 2025, so it is only shown in the
    # out-of-sample 2026 test tables below.
    raw = scores[scores["model"] != "MULTI_MEAN_BC"]
    for lead in LEADS:
        md.append(f"## Lead day {lead} — whole period\n")
        for title, col, asc, fmt, target in sections:
            md.append(f"### {title}\n")
            md.append(ranking_table(raw, col, lead, "All", asc, fmt, target))
    md.append("## By monsoon season (lead day 1, wind speed MAE, knots)\n")
    for season in ("NE monsoon", "Transition", "SW monsoon"):
        md.append(f"### {season}\n")
        md.append(ranking_table(raw, "wspd_mae", 1, season, True, "{:.2f}"))
    md.append("## Does blending and bias correction help? (test period 2026, lead day 1)\n")
    md.append("Bias correction is learned from 2025 only and tested on 2026, so this is a fair "
              "out-of-sample test.\n")
    for title, col in (("Wind speed MAE (knots)", "wspd_mae"), ("Temperature MAE (°C)", "temp_mae"),
                       ("Dew point MAE (°C)", "dew_mae")):
        md.append(f"### {title}\n")
        md.append(ranking_table(scores, col, 1, "Test period (2026)", True, "{:.2f}"))
    md.append("## Caveats\n")
    md.append("- METAR wind is reported in whole knots; rain is taken from the present-weather "
              "code (RA, SH, DZ, TS), not from measured amounts.\n"
              "- Airports sit on islands; model grid cells are mostly ocean. Part of every error "
              "is this scale mismatch, which is exactly what local correction is meant to fix.\n"
              "- Bias tables are ranked by closeness to zero (wind bias) or one (rain frequency bias).\n")
    (REPORT_DIR / "README.md").write_text("\n".join(md), encoding="utf-8")


# ----------------------------------------------------------------------- main
def main() -> int:
    all_rows, coverage = [], []
    for icao in STATIONS:
        try:
            obs = fetch_obs(icao)
        except Exception as e:  # keep going if one station fails
            print(f"obs {icao} failed: {e}", file=sys.stderr)
            obs = hourly_obs(pd.DataFrame())
        print(f"obs {icao}: {len(obs)} hourly reports")
        fcs = {}
        for model in MODELS:
            try:
                fc = fetch_forecast(icao, model)
            except Exception as e:
                print(f"forecast {icao} {model} failed: {e}", file=sys.stderr)
                fc = None
            if fc is not None:
                fc["time"] = pd.to_datetime(fc["time"], utc=True)
                fcs[model] = fc
        coverage.append({"station": icao, "obs_hours": len(obs),
                         "rain_hours": int(obs["rain"].sum()) if len(obs) else 0,
                         "models": len(fcs)})
        if obs.empty:
            continue
        for model, fc in fcs.items():
            all_rows += score_rows(match(obs, fc), icao, model)
        mm = multimodel_mean(fcs)
        if mm is not None:
            m = match(obs, mm)
            all_rows += score_rows(m, icao, "MULTI_MEAN")
            all_rows += score_rows(bias_corrected(m), icao, "MULTI_MEAN_BC")
    scores = pd.DataFrame(all_rows)
    if scores.empty:
        print("No scores could be computed.", file=sys.stderr)
        REPORT_DIR.mkdir(parents=True, exist_ok=True)
        (REPORT_DIR / "README.md").write_text(
            "# Baseline verification\n\nNo scores could be computed. Coverage:\n\n"
            + json.dumps(coverage, indent=2), encoding="utf-8")
        return 1
    write_report(scores, coverage)
    print(f"done: {len(scores)} score rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
