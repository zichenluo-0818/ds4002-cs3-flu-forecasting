"""Generate one-week-ahead forecasts using the provided fixed model specifications."""

import argparse
from pathlib import Path

import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

ROOT = Path(__file__).resolve().parents[1]
HOLIDAYS = ["thanksgiving", "christmas", "new_year"]
TARGET = "weighted_ili_pct"


def forecast_test(data):
    """Fit once on history; update model state after each test-week observation."""
    data = data.set_index("week_start").asfreq("W-SUN")
    if data[TARGET].isna().any():
        raise ValueError("The dataset must contain a numeric ILI value for each Sunday")
    history = data.loc[data["split"].eq("history")]
    test = data.loc[data["split"].eq("test")]
    if len(history) != 208 or len(test) != 53 or history.index[-1] >= test.index[0]:
        raise ValueError("Expected a chronological 208-week history and 53-week test")

    y_history = history[TARGET]
    arima = ARIMA(y_history, order=(1, 1, 1), trend="n").fit()
    arimax = ARIMA(y_history, exog=history[HOLIDAYS], order=(1, 1, 1), trend="n").fit()
    if not all(model.mle_retvals["converged"] for model in (arima, arimax)):
        raise RuntimeError("A historical model fit failed to converge")

    records = []
    for week in test.index:
        # Calendar flags are available in advance, even for the week being forecast.
        calendar = test.loc[[week], HOLIDAYS]
        history_prediction = float(arima.forecast(steps=1).iloc[0])
        holiday_prediction = float(arimax.forecast(steps=1, exog=calendar).iloc[0])
        # Reveal this week's actual only after issuing both forecasts.
        observed = test.loc[[week], TARGET]
        records.append((week, float(observed.iloc[0]), history_prediction, holiday_prediction))
        arima = arima.append(observed, refit=False)
        arimax = arimax.append(observed, exog=calendar, refit=False)

    return pd.DataFrame(records, columns=["week_start", "actual", "arima", "arimax"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "work" / "model_forecasts.csv")
    args = parser.parse_args()
    data = pd.read_csv(ROOT / "Data" / "weekly_ili.csv", parse_dates=["week_start"])
    forecasts = forecast_test(data)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    forecasts.to_csv(args.output, index=False)
    print(f"Saved {len(forecasts)} forecasts to {args.output}")


if __name__ == "__main__":
    main()
