# One Week Ahead

**DS 4002 CS3 case study · Zichen Luo**

You are the junior analyst for a fictional national respiratory-illness briefing. Compare three ways to forecast next week's share of outpatient visits involving influenza-like illness (ILI). Decide whether the holiday calendar earns a place in your forecast.

## Start here

1. Read the [Hook](Hook.pdf) and the [Student Rubric](Rubric.pdf).
2. Read the [CDC FluView excerpt](Supplemental-Materials/01-CDC-Outpatient-Illness-Surveillance.pdf) and the [technical reading](Supplemental-Materials/02-Forecast-Evaluation-Reading.pdf). The [case study explainer](Supplemental-Materials/01-FluView-Explainer.pdf) is optional.
3. Review the [data dictionary](Data/README.md). Use the 208 historical weeks to fit the provided models and evaluate them on the same 53 weeks of 2025-26.

## Run the starter code

Use Python 3.11 or 3.12. Download the complete repository ZIP or clone it, then open a terminal in the repository folder. A virtual environment is recommended.

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r Scripts/requirements.txt
python Scripts/forecast.py
```

On macOS/Linux, use `python3` to create the environment if `python` is unavailable. The first run writes `work/model_forecasts.csv` with 53 date-matched rows containing the actual, ARIMA and ARIMAX values. If you need to reconstruct the supplied cleaned CSV from the provided exports, run `python Scripts/prepare_inputs.py`.

Complete the baseline, scoring and plot TODOs in `Scripts/student_analysis.py` (or implement them in a notebook). Then run `python Scripts/student_analysis.py` to write the weekly comparison and accuracy summary. Submit your analysis code, the 53-row comparison CSV and the one-page decision brief with its chart and MAE table.

## Keep the forecast clock straight

Both fitted models use ARIMA(1,1,1) without drift. ARIMAX also uses indicators for the weeks containing Thanksgiving Day, December 25 or January 1. Fit the coefficients on the historical block. For each test week, issue a forecast using previously observed ILI and the calendar, reveal that week's value, and then update the model state. Compute the previous-week baseline before filtering to the test block.

This exercise fixes model specifications and coefficients using the history block. The [original Project 2 analysis](https://github.com/camjanada/DS-4002-Project-2) included a model-selection stage and refitted models during rolling evaluation. Expect differences in scores. The original repository is credited as the project source and contains results for its separate workflow.

## Credits and references

The case study adapts *Forecasting Weekly Influenza-Like Illness Visits*, DS 4002 Project 2 by The Pink Tigers (Shawn Chen, Arya Rajesh, Zichen Luo and Camila Janada). The [upstream MIT notice](LICENSE.md) applies to material reused from Project 2. The Lutz et al. article excerpt is licensed separately under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The data originate with [CDC FluView Interactive](https://www.cdc.gov/fluview/overview/fluview-interactive.html).

See the [reading list](Supplemental-Materials/README.md) for data context and forecast evaluation. This historical classroom exercise uses aggregate surveillance data and is independent of CDC.
