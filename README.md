# Industrial Gas Production Performance Intelligence

An industrial AI research project focused on compressor energy performance, industrial data quality and machine learning for gas-production facilities, including Pressure Swing Adsorption (PSA) oxygen generation.

## Engineering problem

Compressed air is an energy-intensive utility. Changes in operating conditions, equipment condition and measurement quality can obscure opportunities to improve efficiency. The objective is to investigate how data analytics and machine learning can complement conventional PLC/SCADA monitoring to support evidence-based engineering decisions.

The project develops two deliberately separate analysis tracks.

## Track 1: Specific energy consumption (synthetic experiments)

Specific energy consumption (SEC) relates the electricity used to the gas delivered:

```
SEC (kWh/Nm³) = electrical power (kW) / airflow (Nm³/h)
```

The calculation requires positive, measured airflow and power values on a consistent basis. The current illustrative experiments explore SEC calculation, reference baselines, measurement validation and supervised regression.

| Component | Description |
| --- | --- |
| [SEC fundamentals](Industrial_ai_foundations/compressor_sec_basics.py) | Calculate SEC and handle offline equipment and invalid gas volumes. |
| [Energy performance analysis](src/compressor_analysis.py) | Compare illustrative observations with a median-based SEC reference and a screening threshold. |
| [Data quality audit](src/data_quality_audit.py) | Identify missing measurements, duplicate timestamps and values requiring review; compute SEC for valid observations. |
| [Example audit report](compressor_quality_report.csv) | Output from the illustrative data-quality exercise. |
| [First SEC regression](src/first_sec_regression.py) | Fit a scikit-learn linear regression to 25 synthetic pressure, temperature and SEC observations; evaluate on a five-observation holdout. |

The thresholds and model results in this track are educational demonstrations, not validated alarm limits or evidence of performance on a real compressor. Running status, valid measurement ranges and appropriate screening policies must be defined for each deployment.

## Track 2: Real-world compressor electrical-load analysis (in development)

A public SCADA energy dataset from an Irish manufacturing facility provides a separate empirical benchmark with 15-minute electrical measurements from two compressors. The prepared educational extract contains 42,361 recorded asset-window observations, covering May–December 2025.

The benchmark will be used to:

- Analyse data coverage, missing observations and source reliability flags.
- Characterise electrical-load patterns and available interval energy.
- Compare simple forecasting baselines and classical machine-learning models on chronological holdouts.
- Investigate load anomalies and the robustness of analytical methods under incomplete data.

The public data does **not** contain delivered airflow, discharge pressure, temperature or mechanical-fault labels for these compressor streams. It cannot validate the synthetic SEC regression or establish actual equipment faults. See [data provenance and limitations](data/README.md).

## Getting started

From the repository root, create and activate a Python virtual environment and install the dependencies used by the current examples:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install pandas scikit-learn
```

Run the existing synthetic examples:

```bash
python Industrial_ai_foundations/compressor_sec_basics.py
python src/compressor_analysis.py
python src/data_quality_audit.py
python src/first_sec_regression.py
```

The quality audit writes an illustrative CSV in the working directory. The public dataset is maintained separately under `data/raw/`; no proprietary production records belong in this repository.

## Research roadmap

1. Engineering calculations, sensor data validation and statistical fundamentals.
2. Reproducible analysis of real SCADA data and leakage-aware electrical-load forecasting.
3. Time-series analysis, anomaly screening and predictive-maintenance research.
4. More advanced modelling, uncertainty analysis and interpretability.
5. Decision-support prototypes and rigorous evaluation before any consideration of deployment.

## Status and limitations

The synthetic SEC calculation, data-quality audit and initial linear-regression examples are implemented. Real SCADA analysis is being developed; no empirical forecasting results or validated fault diagnosis are claimed yet.

Future work may incorporate measured airflow, pressure, equipment status, bearing temperature, vibration, motor current, operating hours and dew point where authorised and available. Any business benefits, including lower energy costs or improved reliability, are project goals rather than demonstrated outcomes.

The project is an offline research and learning portfolio, not a production control system.
