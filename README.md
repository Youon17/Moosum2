# Moosum2 — Maldives Weather Model

An open, verified weather and marine forecast for the Maldives and its Exclusive Economic Zone (200 nm). It blends the best free global models (ECMWF IFS/AIFS, GFS, ICON, and wave models) and corrects them against Maldivian observations, with a focus on wind, squalls, waves, swell and rain probability.

> **Official warnings:** severe-weather warnings for the Maldives are issued by the
> [Maldives Meteorological Service (MMS)](https://www.meteorology.gov.mv). This project
> shows MMS warnings as-is and never replaces them.

## Status

| Phase | Scope | State |
|---|---|---|
| 0 | Observation archive + baseline verification | 🟡 In progress |
| 1 | Bias-corrected multi-model blend + web app MVP | ⚪ Planned |
| 2 | Waves, swell, tide and inundation | ⚪ Planned |
| 3 | Probabilities, confidence, user modes, Dhivehi | ⚪ Planned |
| 4 | Nowcasting and atoll-scale downscaling | ⚪ Later |

## What runs today

**Hourly METAR archive** (`.github/workflows/archive_metar.yml`).
Saves the airport observation reports for the five Maldives airports, because the source only keeps about 15 days:

| ICAO | Airport |
|---|---|
| VRMM | Velana International (Hulhulé, Malé) |
| VRMH | Hanimaadhoo |
| VRMK | Kadhdhoo |
| VRMT | Kaadedhdhoo |
| VRMG | Gan (Addu) |

Data is stored in `data/obs/metar/YYYY/MM/YYYY-MM-DD.csv`. Each file holds one UTC day, with the raw METAR kept on every row.

**Baseline verification** (`.github/workflows/baseline_verification.yml`, run manually).
Scores up to 10 global models (ECMWF IFS and AIFS, GFS, ICON, UK Met Office and others) against two years of airport observations, at 1-day and 3-day lead times, by airport and monsoon season. It also tests whether a bias-corrected multi-model blend beats every single model. The results are in [`reports/baseline/README.md`](reports/baseline/README.md).

## Repository layout

```
.github/workflows/            scheduled and manual jobs (GitHub Actions)
scripts/                      data ingest, verification and processing scripts
data/obs/metar/               live hourly airport observation archive
data/obs/metar_history/       historical airport observations (2025 onward)
data/forecasts/previous_runs/ archived model forecasts used for verification
reports/baseline/             model verification report and scores
```

## Data sources and attribution

- Airport observations: NOAA Aviation Weather Center Data API (public domain); historical METARs from the Iowa Environmental Mesonet.
- Archived model forecasts: [Open-Meteo](https://open-meteo.com) Previous Runs API (CC BY 4.0, free non-commercial tier).
- Planned: ECMWF Open Data (CC BY 4.0), NOAA GFS / GFS-Wave, Copernicus Marine, NASA GPM IMERG, Maldives Meteorological Service (by agreement).

## License

Code: Apache License 2.0 (see `LICENSE`). Data remains under each source's own licence.
