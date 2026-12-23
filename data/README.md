# Data provenance and methodology

This repository separates two kinds of data:

- **Synthetic SEC examples:** small, illustrative measurements embedded in the existing Python scripts. The example CSV report is generated from these measurements.
- **Public SCADA electrical-load benchmark:** actual industrial electricity measurements used for a separate forecasting and data-quality research track, not measurements from the author's employer.

## Public source and licence

Flynn, C., Murphy, T., Walsh, J., & Riordan, D. (2026). *An Open Industrial Energy Dataset with Asset-Level Measurements and High-Coverage 15-Minute Aggregates from a Manufacturing Facility*. Data, 11(5), 101. [Paper DOI](https://doi.org/10.3390/data11050101).

- [Original dataset DOI](https://doi.org/10.5281/zenodo.19180972)
- [Renumics restructured copy](https://huggingface.co/datasets/renumics/industrial-asset-level-electrical-energy-dataset), revision `244cc67a7632f74c429be016555493aba5b54978`
- Dataset licence: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

Credit the original authors and the restructured copy when reusing the data. The educational CSV extract described below is a transformation of the restructured public data; it is not the original publication's full dataset.

## Educational extract

File: `data/raw/Irish_Industrial_Compressor_SCADA.csv` (local data, not committed).

The extract contains 42,361 recorded observations from anonymised compressors `comp_a` and `comp_b` between 22 May and 31 December 2025, with 15-minute UTC windows and whole-asset electrical measurements (`phase=ALL`).

| Field | Description |
| --- | --- |
| `asset_id` | Anonymised compressor identifier |
| `phase` | ALL-phase asset aggregation (avoid double-counting individual phases) |
| `window_start_utc` | Start of the UTC interval |
| `energy_kwh_15m` | Measured electrical energy for the interval, kWh |
| `demand_kw` | Mean electrical demand over the interval, kW |
| `avg_power_kw_15m` | Reliability-weighted mean power, kW |
| `observation_window_id` | Coverage profile identifier in restructured copy |
| `minutes`, `seconds_observed`, `data_coverage_pct` | Observation coverage |
| `seconds_reliable`, `reliable_coverage_pct`, `is_reliable_window` | Source reliability indicators (1 = reliable) |

### Reproducing the subset

From the pinned restructured dataset:

1. Filter `fact/fact_energy_15m.parquet` for asset IDs `comp_a` and `comp_b`. Join `dim/dim_signal_info.parquet` and retain only ALL-phase signal IDs 4, 8 and 12 (interval energy, demand and average power).
2. Check uniqueness of the asset ID, timestamp and signal ID keys, and that the selected signals share a coverage profile within each asset-window.
3. Pivot the three source signal names into separate columns, retaining all observed asset-window keys; absent signal values remain missing.
4. Join `dim/dim_observation_window.parquet` using `observation_window_id` to recover coverage and reliability values.
5. Mark timestamps as UTC, set the phase to ALL and sort by asset ID and timestamp. Preserve missing values, missing windows and existing reliability flags; do not impute the raw extract.

This extraction uses public electrical measurements only. The prepared CSV's SHA-256 is `7b11a280bcff9f7f88b62fb2e0600028e89f9575e948161cc86f0ac02dc2aac0` (specific to the prepared extract's CSV formatting).

## Analysis safeguards

- An absent observation does not establish zero consumption. Report missing intervals, observed coverage and reliability separately.
- Use only the ALL-phase representation for whole-asset energy. Do not sum it together with individual phase records.
- Interval demand is derived from the interval energy (demand = 4 × kWh for a 15-minute interval). Same-window energy and derived average power must not be used to forecast that window's demand. Construct predictors only from information available before the target interval.
- Compare chronological test forecasts with persistence and, where available, timestamp-matched prior-day baselines. Score on the same held-out windows and report exclusions.
- No measured airflow is available in these compressor streams. SEC cannot be calculated from this benchmark without additional measurements. An electrical-load anomaly is not a verified mechanical fault.
- Keep raw datasets, employer records and secrets out of commits. Publish only appropriately licensed, reproducible, non-sensitive research artefacts and documented results.

