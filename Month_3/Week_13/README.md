# Week 13: Batch Processing and Automation

## What this folder contains
### Guided Scripts
- [x] `paths_demo.py`: Lists CSV files and prepares the output folder.
- [x] `batch_convert.py`: Batch converts facility CSV files into GeoPackage points, logs errors and generates a processing summary.
- [x] `batch_summary.csv`: The CSV output generated from running `batch_convert.py`
- [x] `batch_run.log`: Contains the log data which contains the time and info about `batch_convert.py`


### Independent Challenge
- [x] `my_batch.py`: Batch converts facility CSV files into GeoPackage points, logs errors and generates a processing summary from my data
- [x] `my_batch_summary.csv`: The CSV output generated from running `my_batch.py`
- [x] `my_batch_run.log`: Contains the log data which contains the time and info about `my_batch.py`

## How to run it
From the repository root:
```bash
uv run Month_3/Week_13/script.py
```

## What went wrong and how I fixed it
- The second CSV broke because of the column holding the Latitude coordinate was named `LT` pushing a ValueError `Missing columns: ['latitude']`. I fixed that by standardising the Latitude column with the right label as `latitude` in the code.

- Log Info: 2026-12-01 22:54:28,401 INFO Converted Kaltungo_Health_Facilities_raw.csv: 107 points
2026-12-01 22:54:28,409 ERROR Failed on Kaltungo_HF.csv: Missing columns: ['latitude']
2026-12-01 22:54:28,421 INFO Finished 2 files in 0.2 seconds
2026-12-01 22:57:25,053 INFO Converted Kaltungo_Health_Facilities_raw.csv: 107 points
2026-12-01 22:57:25,119 INFO Converted Kaltungo_HF.csv: 107 points
2026-12-01 22:57:25,125 INFO Finished 2 files in 0.3 seconds


