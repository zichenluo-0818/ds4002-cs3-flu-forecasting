"""Starter code for the comparison students submit."""

import pandas as pd

from forecast import ROOT, TARGET


def last_week_baseline(data):
    """Return a frame with week_start and naive for each of the 53 test weeks."""
    # TODO: Create the lag on the full ordered series before taking test rows.
    # The first test forecast should use the final historical observation.
    raise NotImplementedError("Build the previous-week baseline")


def summarize_accuracy(comparison):
    """Return one row per method with MAE and signed improvement versus naive."""
    # TODO: Score naive, arima and arimax on the same rows. A negative
    # improvement means a forecast method fared worse than the baseline.
    raise NotImplementedError("Calculate the accuracy table")


def main():
    data = pd.read_csv(ROOT / "Data" / "weekly_ili.csv", parse_dates=["week_start"])
    forecasts = pd.read_csv(ROOT / "work" / "model_forecasts.csv", parse_dates=["week_start"])
    baseline = last_week_baseline(data)
    comparison = forecasts.merge(baseline, on="week_start", how="left", validate="one_to_one")
    if len(comparison) != 53 or comparison[["actual", "naive", "arima", "arimax"]].isna().any().any():
        raise ValueError("Expected 53 complete sets of predictions")
    scores = summarize_accuracy(comparison)
    comparison.to_csv(ROOT / "work" / "weekly_comparison.csv", index=False)
    scores.to_csv(ROOT / "work" / "accuracy.csv", index=False)
    # TODO: Plot actual and all three forecasts; mark the two weeks in your brief.


if __name__ == "__main__":
    main()
