"""Convert the two FluView exports to one dated teaching dataset."""

import csv
from datetime import date, timedelta
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "Data"
HOLIDAYS = ("thanksgiving", "christmas", "new_year")


def week_one(year):
    jan_four = date(year, 1, 4)
    return jan_four - timedelta(days=(jan_four.weekday() + 1) % 7)


def holiday_flags(week_start):
    days = [week_start + timedelta(days=i) for i in range(7)]
    return (
        int(any(d.month == 11 and d.weekday() == 3 and 22 <= d.day <= 28 for d in days)),
        int(any((d.month, d.day) == (12, 25) for d in days)),
        int(any((d.month, d.day) == (1, 1) for d in days)),
    )


def read_export(filename, split):
    with (DATA_DIR / filename).open(newline="", encoding="utf-8-sig") as source:
        next(source)
        for row in csv.DictReader(source):
            if row["REGION TYPE"] != "National":
                raise ValueError(f"Expected a national export in {filename}")
            year, week = int(row["YEAR"]), int(row["WEEK"])
            start = week_one(year) + timedelta(weeks=week - 1)
            if week < 1 or start >= week_one(year + 1):
                raise ValueError(f"Invalid MMWR week: {year}-W{week}")
            ili = float(row["% WEIGHTED ILI"])
            if not 0 <= ili <= 100:
                raise ValueError(f"Invalid weighted ILI value at {start}")
            yield (start, year, week, row["% WEIGHTED ILI"], *holiday_flags(start), split)


def main():
    history = sorted(read_export("Influenza_Data_21-25.csv", "history"))
    test = sorted(read_export("Influenza_Data_25-26.csv", "test"))
    rows = history + test
    if (len(history), len(test)) != (208, 53):
        raise ValueError("Expected 208 historical weeks and 53 test weeks")
    for previous, current in zip(rows, rows[1:]):
        if current[0] - previous[0] != timedelta(days=7):
            raise ValueError(f"Dates are not consecutive at {current[0]}")
    with (DATA_DIR / "weekly_ili.csv").open("w", newline="", encoding="utf-8") as target:
        writer = csv.writer(target, lineterminator="\n")
        writer.writerow(("week_start", "mmwr_year", "mmwr_week", "weighted_ili_pct", *HOLIDAYS, "split"))
        writer.writerows(rows)


if __name__ == "__main__":
    main()
