# Baseline verification — Maldives airports

Generated 2026-12-07 11:17 UTC. Period 2025-01-01 to 2026-11-30. Forecasts: Open-Meteo Previous Runs API (CC BY 4.0). Observations: METAR via Iowa Environmental Mesonet.

Lead day 1 = forecasts issued 24–47 h earlier; lead day 3 = 72–95 h earlier. Lower MAE is better. Models are ranked by the average over stations (only models with data at every station are ranked).

## Data coverage

| Station | Hourly obs | Rain reports | Models with data |
|---|---|---|---|
| VRMM | 16213 | 1158 | 10 |
| VRMH | 12358 | 816 | 10 |
| VRMK | 0 | 0 | 10 |
| VRMT | 0 | 0 | 10 |
| VRMG | 12526 | 798 | 10 |

## Lead day 1 — whole period

### Wind speed — MAE (knots)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | ECMWF AIFS (AI) | **2.19** | 2.25 | 2.36 | 1.97 |
| 2 | Multi-model mean | **2.31** | 2.42 | 2.51 | 1.99 |
| 3 | DWD ICON | **2.32** | 2.68 | 2.08 | 2.19 |
| 4 | Météo-France ARPEGE | **2.44** | 2.63 | 2.16 | 2.53 |
| 5 | JMA GSM | **2.51** | 2.61 | 2.63 | 2.29 |
| 6 | ECMWF IFS (0.25°) | **2.69** | 2.77 | 2.96 | 2.32 |
| 7 | NOAA GFS | **2.70** | 2.78 | 2.85 | 2.45 |
| 8 | Canada GEM | **2.77** | 2.87 | 2.96 | 2.47 |
| 9 | BoM ACCESS-G | **2.78** | 2.99 | 3.07 | 2.27 |
| 10 | CMA GRAPES | **2.88** | 2.87 | 3.33 | 2.45 |
| 11 | UK Met Office | **2.95** | 3.05 | 3.28 | 2.51 |

### Wind speed — bias (knots, + = forecast too strong)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | Météo-France ARPEGE | **+0.16** | +0.31 | +1.03 | -0.85 |
| 2 | DWD ICON | **+0.38** | +0.63 | +0.58 | -0.06 |
| 3 | ECMWF AIFS (AI) | **+0.50** | +0.37 | +1.46 | -0.35 |
| 4 | JMA GSM | **+0.57** | +0.42 | +1.53 | -0.23 |
| 5 | Canada GEM | **+0.95** | +0.67 | +2.04 | +0.12 |
| 6 | Multi-model mean | **+0.97** | +0.90 | +1.79 | +0.22 |
| 7 | BoM ACCESS-G | **+1.17** | +1.14 | +2.02 | +0.36 |
| 8 | NOAA GFS | **+1.22** | +1.13 | +1.92 | +0.60 |
| 9 | ECMWF IFS (0.25°) | **+1.25** | +1.20 | +2.13 | +0.43 |
| 10 | CMA GRAPES | **+1.33** | +1.18 | +2.38 | +0.43 |
| 11 | UK Met Office | **+1.70** | +1.56 | +2.61 | +0.94 |

### Wind direction — mean absolute error (degrees, obs ≥ 5 kt)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | ECMWF AIFS (AI) | **20** | 24 | 18 | 17 |
| 2 | Multi-model mean | **22** | 27 | 20 | 19 |
| 3 | ECMWF IFS (0.25°) | **23** | 29 | 21 | 20 |
| 4 | NOAA GFS | **24** | 29 | 22 | 22 |
| 5 | DWD ICON | **24** | 31 | 21 | 21 |
| 6 | JMA GSM | **25** | 30 | 24 | 21 |
| 7 | UK Met Office | **25** | 30 | 23 | 22 |
| 8 | BoM ACCESS-G | **25** | 31 | 23 | 23 |
| 9 | Canada GEM | **26** | 33 | 22 | 23 |
| 10 | CMA GRAPES | **28** | 35 | 25 | 24 |
| 11 | Météo-France ARPEGE | **32** | 37 | 31 | 27 |

### Temperature — MAE (°C)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | UK Met Office | **1.31** | 1.43 | 1.21 | 1.30 |
| 2 | CMA GRAPES | **1.36** | 1.42 | 1.27 | 1.38 |
| 3 | Canada GEM | **1.36** | 1.45 | 1.25 | 1.38 |
| 4 | BoM ACCESS-G | **1.37** | 1.45 | 1.27 | 1.39 |
| 5 | Multi-model mean | **1.40** | 1.36 | 1.37 | 1.47 |
| 6 | DWD ICON | **1.44** | 1.41 | 1.40 | 1.51 |
| 7 | JMA GSM | **1.49** | 1.40 | 1.51 | 1.55 |
| 8 | ECMWF AIFS (AI) | **1.49** | 1.41 | 1.48 | 1.58 |
| 9 | Météo-France ARPEGE | **1.50** | 1.43 | 1.49 | 1.57 |
| 10 | NOAA GFS | **1.59** | 1.45 | 1.60 | 1.72 |
| 11 | ECMWF IFS (0.25°) | **1.60** | 1.50 | 1.62 | 1.70 |

### Dew point — MAE (°C)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | JMA GSM | **1.00** | 0.82 | 1.07 | 1.11 |
| 2 | Météo-France ARPEGE | **1.11** | 0.97 | 1.13 | 1.22 |
| 3 | DWD ICON | **1.14** | 0.97 | 1.16 | 1.30 |
| 4 | Canada GEM | **1.30** | 1.20 | 1.30 | 1.40 |
| 5 | Multi-model mean | **1.50** | 1.35 | 1.52 | 1.62 |
| 6 | UK Met Office | **1.52** | 1.46 | 1.39 | 1.71 |
| 7 | CMA GRAPES | **1.69** | 1.46 | 1.74 | 1.87 |
| 8 | BoM ACCESS-G | **1.76** | 1.55 | 2.07 | 1.65 |
| 9 | ECMWF AIFS (AI) | **1.81** | 1.77 | 1.71 | 1.96 |
| 10 | ECMWF IFS (0.25°) | **1.87** | 1.77 | 1.86 | 1.97 |
| 11 | NOAA GFS | **2.32** | 2.19 | 2.37 | 2.40 |

### Rain in 6 h — Equitable Threat Score (higher is better)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | ECMWF AIFS (AI) | **0.277** | 0.297 | 0.236 | 0.298 |
| 2 | Multi-model mean | **0.202** | 0.204 | 0.177 | 0.224 |
| 3 | UK Met Office | **0.194** | 0.181 | 0.170 | 0.231 |
| 4 | ECMWF IFS (0.25°) | **0.194** | 0.188 | 0.174 | 0.219 |
| 5 | DWD ICON | **0.158** | 0.138 | 0.146 | 0.190 |
| 6 | JMA GSM | **0.156** | 0.165 | 0.118 | 0.185 |
| 7 | Météo-France ARPEGE | **0.155** | 0.129 | 0.158 | 0.176 |
| 8 | NOAA GFS | **0.147** | 0.140 | 0.147 | 0.155 |
| 9 | CMA GRAPES | **0.132** | 0.115 | 0.136 | 0.146 |
| 10 | BoM ACCESS-G | **0.124** | 0.100 | 0.135 | 0.137 |
| 11 | Canada GEM | **0.096** | 0.100 | 0.043 | 0.145 |

### Rain in 6 h — frequency bias (1 = right number of rain forecasts)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | UK Met Office | **1.27** | 1.32 | 1.28 | 1.21 |
| 2 | Canada GEM | **0.61** | 0.61 | 0.22 | 1.00 |
| 3 | Météo-France ARPEGE | **1.46** | 1.44 | 1.46 | 1.47 |
| 4 | ECMWF AIFS (AI) | **1.50** | 1.58 | 1.57 | 1.34 |
| 5 | NOAA GFS | **1.56** | 1.71 | 1.44 | 1.53 |
| 6 | ECMWF IFS (0.25°) | **1.62** | 1.47 | 1.82 | 1.57 |
| 7 | DWD ICON | **1.69** | 1.71 | 1.66 | 1.71 |
| 8 | CMA GRAPES | **1.75** | 1.83 | 1.77 | 1.64 |
| 9 | BoM ACCESS-G | **1.87** | 2.51 | 1.16 | 1.96 |
| 10 | Multi-model mean | **1.98** | 2.05 | 1.93 | 1.94 |
| 11 | JMA GSM | **2.07** | 2.08 | 2.18 | 1.94 |

## Lead day 3 — whole period

### Wind speed — MAE (knots)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | ECMWF AIFS (AI) | **2.31** | 2.43 | 2.39 | 2.11 |
| 2 | Multi-model mean | **2.45** | 2.62 | 2.60 | 2.14 |
| 3 | DWD ICON | **2.57** | 2.95 | 2.24 | 2.52 |
| 4 | JMA GSM | **2.73** | 2.90 | 2.80 | 2.49 |
| 5 | Météo-France ARPEGE | **2.81** | 3.26 | 2.44 | 2.74 |
| 6 | NOAA GFS | **2.87** | 3.12 | 2.88 | 2.61 |
| 7 | ECMWF IFS (0.25°) | **2.87** | 3.06 | 3.05 | 2.51 |
| 8 | Canada GEM | **3.07** | 3.16 | 3.28 | 2.76 |
| 9 | CMA GRAPES | **3.14** | 3.19 | 3.54 | 2.69 |
| 10 | UK Met Office | **3.16** | 3.33 | 3.42 | 2.74 |
| 11 | BoM ACCESS-G | **3.18** | 3.45 | 3.36 | 2.72 |

### Wind speed — bias (knots, + = forecast too strong)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | DWD ICON | **+0.39** | +0.51 | +0.63 | +0.02 |
| 2 | Météo-France ARPEGE | **+0.39** | +0.71 | +1.23 | -0.78 |
| 3 | ECMWF AIFS (AI) | **+0.43** | +0.25 | +1.39 | -0.34 |
| 4 | JMA GSM | **+0.56** | +0.29 | +1.60 | -0.22 |
| 5 | NOAA GFS | **+0.94** | +1.00 | +1.65 | +0.15 |
| 6 | Multi-model mean | **+0.96** | +0.83 | +1.81 | +0.23 |
| 7 | Canada GEM | **+1.07** | +0.57 | +2.25 | +0.39 |
| 8 | ECMWF IFS (0.25°) | **+1.18** | +1.17 | +2.00 | +0.38 |
| 9 | CMA GRAPES | **+1.26** | +0.84 | +2.55 | +0.39 |
| 10 | BoM ACCESS-G | **+1.28** | +1.24 | +2.04 | +0.57 |
| 11 | UK Met Office | **+1.82** | +1.81 | +2.63 | +1.02 |

### Wind direction — mean absolute error (degrees, obs ≥ 5 kt)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | ECMWF AIFS (AI) | **22** | 27 | 19 | 19 |
| 2 | Multi-model mean | **25** | 32 | 22 | 21 |
| 3 | ECMWF IFS (0.25°) | **27** | 35 | 24 | 23 |
| 4 | NOAA GFS | **29** | 35 | 24 | 26 |
| 5 | DWD ICON | **29** | 38 | 25 | 25 |
| 6 | Canada GEM | **29** | 37 | 25 | 26 |
| 7 | JMA GSM | **30** | 38 | 27 | 26 |
| 8 | UK Met Office | **30** | 38 | 27 | 25 |
| 9 | BoM ACCESS-G | **31** | 39 | 27 | 27 |
| 10 | CMA GRAPES | **32** | 40 | 28 | 28 |
| 11 | Météo-France ARPEGE | **40** | 51 | 36 | 34 |

### Temperature — MAE (°C)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | UK Met Office | **1.37** | 1.47 | 1.27 | 1.37 |
| 2 | Canada GEM | **1.38** | 1.47 | 1.26 | 1.40 |
| 3 | BoM ACCESS-G | **1.39** | 1.46 | 1.30 | 1.41 |
| 4 | CMA GRAPES | **1.39** | 1.44 | 1.32 | 1.42 |
| 5 | Multi-model mean | **1.44** | 1.39 | 1.41 | 1.52 |
| 6 | DWD ICON | **1.45** | 1.44 | 1.40 | 1.52 |
| 7 | Météo-France ARPEGE | **1.53** | 1.46 | 1.51 | 1.61 |
| 8 | JMA GSM | **1.55** | 1.45 | 1.57 | 1.63 |
| 9 | ECMWF AIFS (AI) | **1.58** | 1.46 | 1.57 | 1.70 |
| 10 | NOAA GFS | **1.65** | 1.49 | 1.67 | 1.78 |
| 11 | ECMWF IFS (0.25°) | **1.69** | 1.58 | 1.67 | 1.81 |

### Dew point — MAE (°C)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | JMA GSM | **1.03** | 0.81 | 1.12 | 1.15 |
| 2 | DWD ICON | **1.08** | 0.87 | 1.14 | 1.23 |
| 3 | Météo-France ARPEGE | **1.12** | 0.97 | 1.12 | 1.26 |
| 4 | Canada GEM | **1.29** | 1.18 | 1.31 | 1.37 |
| 5 | Multi-model mean | **1.48** | 1.30 | 1.53 | 1.61 |
| 6 | UK Met Office | **1.58** | 1.46 | 1.52 | 1.74 |
| 7 | ECMWF AIFS (AI) | **1.70** | 1.64 | 1.61 | 1.83 |
| 8 | CMA GRAPES | **1.72** | 1.48 | 1.78 | 1.88 |
| 9 | ECMWF IFS (0.25°) | **1.78** | 1.63 | 1.81 | 1.90 |
| 10 | BoM ACCESS-G | **1.82** | 1.61 | 2.15 | 1.70 |
| 11 | NOAA GFS | **2.46** | 2.28 | 2.54 | 2.56 |

### Rain in 6 h — Equitable Threat Score (higher is better)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | ECMWF AIFS (AI) | **0.214** | 0.223 | 0.194 | 0.226 |
| 2 | Multi-model mean | **0.159** | 0.153 | 0.141 | 0.184 |
| 3 | ECMWF IFS (0.25°) | **0.150** | 0.134 | 0.150 | 0.165 |
| 4 | Météo-France ARPEGE | **0.137** | 0.112 | 0.136 | 0.161 |
| 5 | UK Met Office | **0.132** | 0.140 | 0.086 | 0.171 |
| 6 | DWD ICON | **0.122** | 0.108 | 0.102 | 0.156 |
| 7 | JMA GSM | **0.116** | 0.098 | 0.107 | 0.144 |
| 8 | CMA GRAPES | **0.103** | 0.108 | 0.081 | 0.120 |
| 9 | NOAA GFS | **0.095** | 0.082 | 0.092 | 0.111 |
| 10 | BoM ACCESS-G | **0.088** | 0.070 | 0.122 | 0.073 |
| 11 | Canada GEM | **0.075** | 0.071 | 0.027 | 0.128 |

### Rain in 6 h — frequency bias (1 = right number of rain forecasts)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | UK Met Office | **1.29** | 1.43 | 1.19 | 1.25 |
| 2 | Canada GEM | **0.55** | 0.56 | 0.18 | 0.92 |
| 3 | NOAA GFS | **1.48** | 1.55 | 1.46 | 1.42 |
| 4 | Météo-France ARPEGE | **1.54** | 1.36 | 1.75 | 1.52 |
| 5 | ECMWF AIFS (AI) | **1.75** | 1.84 | 1.72 | 1.67 |
| 6 | CMA GRAPES | **1.76** | 1.72 | 1.97 | 1.59 |
| 7 | ECMWF IFS (0.25°) | **1.81** | 1.65 | 1.93 | 1.85 |
| 8 | BoM ACCESS-G | **1.83** | 2.27 | 1.35 | 1.88 |
| 9 | DWD ICON | **1.97** | 2.28 | 1.76 | 1.88 |
| 10 | Multi-model mean | **2.22** | 2.23 | 2.31 | 2.13 |
| 11 | JMA GSM | **2.35** | 2.29 | 2.47 | 2.28 |

## By monsoon season (lead day 1, wind speed MAE, knots)

### NE monsoon

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | ECMWF AIFS (AI) | **1.84** | 2.33 | 1.44 | 1.76 |
| 2 | Multi-model mean | **2.10** | 2.67 | 1.82 | 1.81 |
| 3 | DWD ICON | **2.28** | 2.79 | 1.96 | 2.08 |
| 4 | ECMWF IFS (0.25°) | **2.41** | 2.96 | 2.14 | 2.13 |
| 5 | JMA GSM | **2.48** | 2.71 | 2.46 | 2.26 |
| 6 | Canada GEM | **2.55** | 3.14 | 2.13 | 2.37 |
| 7 | CMA GRAPES | **2.55** | 2.73 | 2.60 | 2.32 |
| 8 | BoM ACCESS-G | **2.57** | 3.04 | 2.30 | 2.36 |
| 9 | NOAA GFS | **2.58** | 3.06 | 2.28 | 2.40 |
| 10 | UK Met Office | **2.69** | 3.22 | 2.59 | 2.25 |

### Transition

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | Multi-model mean | **2.01** | 2.40 | 1.69 | 1.93 |
| 2 | ECMWF AIFS (AI) | **2.01** | 2.33 | 1.76 | 1.95 |
| 3 | DWD ICON | **2.17** | 2.54 | 1.81 | 2.16 |
| 4 | JMA GSM | **2.25** | 2.59 | 1.94 | 2.22 |
| 5 | ECMWF IFS (0.25°) | **2.34** | 2.70 | 2.15 | 2.16 |
| 6 | Météo-France ARPEGE | **2.44** | 2.73 | 1.96 | 2.62 |
| 7 | BoM ACCESS-G | **2.44** | 2.62 | 2.52 | 2.18 |
| 8 | CMA GRAPES | **2.45** | 2.86 | 2.06 | 2.43 |
| 9 | Canada GEM | **2.48** | 2.81 | 2.11 | 2.54 |
| 10 | NOAA GFS | **2.52** | 2.90 | 2.22 | 2.43 |
| 11 | UK Met Office | **2.55** | 2.96 | 2.26 | 2.43 |

### SW monsoon

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | ECMWF AIFS (AI) | **2.35** | 2.21 | 2.77 | 2.06 |
| 2 | DWD ICON | **2.38** | 2.68 | 2.19 | 2.26 |
| 3 | Météo-France ARPEGE | **2.44** | 2.59 | 2.22 | 2.50 |
| 4 | Multi-model mean | **2.48** | 2.33 | 3.01 | 2.11 |
| 5 | JMA GSM | **2.60** | 2.58 | 2.88 | 2.32 |
| 6 | NOAA GFS | **2.80** | 2.64 | 3.26 | 2.49 |
| 7 | ECMWF IFS (0.25°) | **2.91** | 2.72 | 3.53 | 2.47 |
| 8 | Canada GEM | **2.94** | 2.77 | 3.54 | 2.51 |
| 9 | UK Met Office | **3.13** | 3.04 | 3.71 | 2.65 |
| 10 | CMA GRAPES | **3.16** | 2.93 | 4.02 | 2.53 |
| 11 | BoM ACCESS-G | **3.22** | 3.08 | 4.39 | 2.18 |

## Does blending and bias correction help? (test period 2026, lead day 1)

Bias correction is learned from 2025 only and tested on 2026, so this is a fair out-of-sample test.

### Wind speed MAE (knots)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | Multi-model mean, bias-corrected | **1.94** | 2.08 | 1.82 | 1.92 |
| 2 | ECMWF AIFS (AI) | **2.09** | 2.21 | 2.12 | 1.95 |
| 3 | Multi-model mean | **2.21** | 2.36 | 2.38 | 1.90 |
| 4 | DWD ICON | **2.26** | 2.69 | 1.96 | 2.12 |
| 5 | JMA GSM | **2.43** | 2.65 | 2.41 | 2.22 |
| 6 | Météo-France ARPEGE | **2.44** | 2.63 | 2.16 | 2.53 |
| 7 | ECMWF IFS (0.25°) | **2.56** | 2.69 | 2.80 | 2.19 |
| 8 | NOAA GFS | **2.63** | 2.73 | 2.79 | 2.38 |
| 9 | Canada GEM | **2.73** | 2.87 | 2.93 | 2.38 |
| 10 | CMA GRAPES | **2.75** | 2.90 | 3.00 | 2.35 |
| 11 | UK Met Office | **2.87** | 3.03 | 3.26 | 2.32 |

### Temperature MAE (°C)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | Multi-model mean, bias-corrected | **0.73** | 0.83 | 0.70 | 0.66 |
| 2 | UK Met Office | **1.31** | 1.45 | 1.19 | 1.30 |
| 3 | Canada GEM | **1.35** | 1.45 | 1.25 | 1.36 |
| 4 | CMA GRAPES | **1.36** | 1.43 | 1.29 | 1.38 |
| 5 | Multi-model mean | **1.39** | 1.35 | 1.37 | 1.45 |
| 6 | DWD ICON | **1.42** | 1.40 | 1.40 | 1.47 |
| 7 | JMA GSM | **1.45** | 1.38 | 1.46 | 1.50 |
| 8 | ECMWF AIFS (AI) | **1.47** | 1.39 | 1.46 | 1.55 |
| 9 | Météo-France ARPEGE | **1.49** | 1.41 | 1.53 | 1.54 |
| 10 | ECMWF IFS (0.25°) | **1.58** | 1.48 | 1.60 | 1.66 |
| 11 | NOAA GFS | **1.61** | 1.45 | 1.63 | 1.74 |

### Dew point MAE (°C)

| Rank | Model | All stations | VRMG | VRMH | VRMM |
|---|---|---|---|---|---|
| 1 | Multi-model mean, bias-corrected | **0.66** | 0.54 | 0.63 | 0.81 |
| 2 | JMA GSM | **1.01** | 0.80 | 0.89 | 1.32 |
| 3 | Météo-France ARPEGE | **1.10** | 0.96 | 0.94 | 1.41 |
| 4 | DWD ICON | **1.16** | 1.00 | 0.95 | 1.53 |
| 5 | Canada GEM | **1.32** | 1.19 | 1.12 | 1.65 |
| 6 | Multi-model mean | **1.52** | 1.36 | 1.32 | 1.88 |
| 7 | UK Met Office | **1.52** | 1.44 | 1.25 | 1.88 |
| 8 | CMA GRAPES | **1.71** | 1.45 | 1.55 | 2.12 |
| 9 | ECMWF AIFS (AI) | **1.86** | 1.78 | 1.60 | 2.20 |
| 10 | ECMWF IFS (0.25°) | **1.91** | 1.80 | 1.69 | 2.22 |
| 11 | NOAA GFS | **2.41** | 2.25 | 2.24 | 2.75 |

## Caveats

- METAR wind is reported in whole knots; rain is taken from the present-weather code (RA, SH, DZ, TS), not from measured amounts.
- Airports sit on islands; model grid cells are mostly ocean. Part of every error is this scale mismatch, which is exactly what local correction is meant to fix.
- Bias tables are ranked by closeness to zero (wind bias) or one (rain frequency bias).
