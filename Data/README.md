# National weekly ILI data

The bundled exports came from CDC FluView Interactive's national ILINet series via the [DS 4002 Project 2 data directory](https://github.com/camjanada/DS-4002-Project-2/tree/main/DATA). CDC provides the source data free in [FluView Interactive](https://www.cdc.gov/fluview/overview/fluview-interactive.html). Educational reuse does not imply CDC endorsement. See [CDC's reuse guidance](https://www.cdc.gov/other/agencymaterials.html).

| File | Role |
| --- | --- |
| `Influenza_Data_21-25.csv` | 208 observed weeks, 2021-W40 through 2025-W39 |
| `Influenza_Data_25-26.csv` | 53 observed weeks, 2025-W40 through 2026-W39 |
| `weekly_ili.csv` | Analysis input created from the two exports by [prepare_inputs.py](../Scripts/prepare_inputs.py) |

The raw exports have a descriptive first line above the header. For the cleaned file, one row represents one U.S. reporting week.

| Cleaned field | Meaning |
| --- | --- |
| `week_start` | Sunday date for the MMWR reporting week |
| `mmwr_year`, `mmwr_week` | CDC reporting year and week |
| `weighted_ili_pct` | National percentage of recorded outpatient visits involving ILI, weighted by state population. A value of 3 means 3%. |
| `thanksgiving`, `christmas`, `new_year` | 1 if the Sunday-to-Saturday week includes the holiday, 0 otherwise. The indicators come from dates and are known ahead of time. |
| `split` | `history` or `test` |

This series measures visits at participating providers. It can change as the mix of illnesses, visits or reporting sites changes. The case uses snapshot values, so its retrospective score may differ from a real-time workflow with late or revised reports. For the underlying definition, see [CDC surveillance methods](https://www.cdc.gov/fluview/overview/index.html).
