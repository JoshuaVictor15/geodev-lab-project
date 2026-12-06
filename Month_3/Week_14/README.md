# Week 14: Build Week, My Analysis Pipeline

## What this folder contains
### Pipeline and Pipeline tool
- [x] `pipeline.py`: Automates Kaltungo health facility accessibility mapping analysis.
- [x] `ward_tools.py`: Provides reusable GIS functions for Kaltungo analysis.

### Outputs derived from running `pipeline.py`
- [x] `ward_indicators.csv`: Generated CSV for Kaltungo that contains the mean for the two rasters NDVI and DEM.
- [x] `ward_indicators.gpkg`:  Wards geopakage that also holds the coverage percent beyond 5km and the mean for NDVI and DEM 
- [x] `facility_reach_map.png`: Health facilities reach map
- [x] `pipeline.log`: Logs information about the pipeline


## How to run it
From the repository root:
```bash
uv run Month_3/Week_14/pipeline.py
```

## What went wrong and how I fixed it
- `TypeError`: The `prepare()` function received arguments incorrectly. Corrected `prepare()` to accept two arguments.
- `ModuleNotFoundError`: Python couldn't find `ward_tools`. Located `ward_tools.py` and corrected the import.
- `File-saving problem`: my PC wasn't saving some code changes, causing old errors to persist. I restarted VS Code to fix that.



