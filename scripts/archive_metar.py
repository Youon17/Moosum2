#!/usr/bin/env python3
"""Archive METAR/SPECI observations for the five Maldives airports.

Source: NOAA Aviation Weather Center Data API (public, no key).
That API only keeps about 15 days of history, so this script runs every
hour (GitHub Actions) and appends new reports to daily CSV files:

    data/obs/metar/YYYY/MM/YYYY-MM-DD.csv

Rows are de-duplicated on (station, obs_time_utc, raw_ob), so re-running is safe.
Only the Python standard library is used.
"""
from __future__ import annotations

import csv
import json
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

STATIONS = {
    "VRMM": "Velana Intl (Hulhule, Male)",
    "VRMH": "Hanimaadhoo",
    "VRMK": "Kadhdhoo",
    "VRMT": "Kaadedhdhoo",
    "VRMG": "Gan (Addu)",
}

API_URL = (
    "https://aviationweather.gov/api/data/metar"
    "?ids={ids}&format=json&hours={hours}"
)
LOOKBACK_HOURS = 6  # overlap so a missed hourly run loses nothing
ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "data" / "obs" / "metar"

FIELDS = [
    "station", "obs_time_utc", "report_time", "metar_type",
    "temp_c", "dewpoint_c", "wind_dir_deg", "wind_speed_kt", "wind_gust_kt",
    "visibility", "altimeter_hpa", "slp_hpa", "precip_in", "wx_string",
    "cover", "clouds", "lat", "lon", "elev_m", "raw_ob", "fetched_utc",
]


def fetch(retries: int = 3) -> list[dict]:
    url = API_URL.format(ids=",".join(STATIONS), hours=LOOKBACK_HOURS)
    req = urllib.request.Request(
        url, headers={"User-Agent": "Moosum2-Maldives-weather/0.1 (github.com/Yoon17/Moosum2)"}
    )
    for attempt in range(1, retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                if resp.status == 204:
                    return []
                body = resp.read().decode("utf-8")
                return json.loads(body) if body.strip() else []
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            print(f"attempt {attempt} failed: {exc}", file=sys.stderr)
            if attempt == retries:
                raise
            time.sleep(10 * attempt)
    return []


def to_row(rec: dict, fetched: str) -> dict | None:
    obs_epoch = rec.get("obsTime")
    station = rec.get("icaoId")
    if obs_epoch is None or station not in STATIONS:
        return None
    obs_time = datetime.fromtimestamp(int(obs_epoch), tz=timezone.utc)
    clouds = rec.get("clouds") or []
    return {
        "station": station,
        "obs_time_utc": obs_time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "report_time": rec.get("reportTime", ""),
        "metar_type": rec.get("metarType", ""),
        "temp_c": rec.get("temp", ""),
        "dewpoint_c": rec.get("dewp", ""),
        "wind_dir_deg": rec.get("wdir", ""),      # may be "VRB"
        "wind_speed_kt": rec.get("wspd", ""),
        "wind_gust_kt": rec.get("wgst", ""),
        "visibility": rec.get("visib", ""),       # may be "6+" (statute miles)
        "altimeter_hpa": rec.get("altim", ""),
        "slp_hpa": rec.get("slp", ""),
        "precip_in": rec.get("precip", ""),
        "wx_string": rec.get("wxString", ""),
        "cover": rec.get("cover", ""),
        "clouds": json.dumps(clouds, separators=(",", ":")),
        "lat": rec.get("lat", ""),
        "lon": rec.get("lon", ""),
        "elev_m": rec.get("elev", ""),
        "raw_ob": (rec.get("rawOb") or "").strip(),
        "fetched_utc": fetched,
    }


def append_rows(rows: list[dict]) -> int:
    by_day: dict[Path, list[dict]] = {}
    for r in rows:
        day = r["obs_time_utc"][:10]
        path = OUT_DIR / day[:4] / day[5:7] / f"{day}.csv"
        by_day.setdefault(path, []).append(r)

    added = 0
    for path, new_rows in by_day.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        existing: list[dict] = []
        if path.exists():
            with path.open(newline="", encoding="utf-8") as f:
                existing = list(csv.DictReader(f))
        seen = {(r["station"], r["obs_time_utc"], r["raw_ob"]) for r in existing}
        fresh = [
            r for r in new_rows
            if (r["station"], r["obs_time_utc"], r["raw_ob"]) not in seen
        ]
        if not fresh:
            continue
        merged = existing + fresh
        merged.sort(key=lambda r: (r["obs_time_utc"], r["station"]))
        with path.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
            w.writeheader()
            w.writerows(merged)
        added += len(fresh)
    return added


def main() -> int:
    fetched = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    records = fetch()
    rows = [r for r in (to_row(rec, fetched) for rec in records) if r]
    added = append_rows(rows)
    stations_seen = sorted({r["station"] for r in rows})
    print(f"fetched={len(records)} valid={len(rows)} added={added} stations={stations_seen}")
    missing = sorted(set(STATIONS) - set(stations_seen))
    if missing:
        print(f"note: no reports in last {LOOKBACK_HOURS} h for {missing}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
