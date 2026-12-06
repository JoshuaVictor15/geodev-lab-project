
# Month 3: Geospatial Python and Automation

## The question
>Which Populated Wards in Kaltungo LGA, Gombe State have poor access to health facilities based on population distribution and the shortest available road-network to the nearest health facility?

## What the pipeline does
- [x] Stage One: Reads ward boundaries, health facilities, population, DEM, and NDVI datasets.
- [x] Stage Two: Prepare: Reprojects spatial datasets to EPSG:32632 and repairs invalid geometries.
- [x] Stage Three: Performs spatial calculations and joins population data.
- [x] Stage Four: Check: Validates facility counts and ensures coverage percentages fall between 0% and 100%.
- [x] Stage Five: Export: Saves the final analysis results for mapping and reporting.
#### Indicators it produce
- `area_km2` – Total ward area in square kilometres.
- `facilities` – Number of health facilities per ward.
- `nearest_km` – Distance from ward centroid to nearest health facility.
- `pct_beyond_5km` – Percentage of ward area beyond 5 km from health facilities.
- `mean_elev_m` – Average elevation per ward.
- `mean_ndvi` – Average vegetation index per ward.
- `popsum` – Total population per ward.

## How to run it
1. Clone the repository and run `uv sync` to install the environment.
2. Put the input files in place (see data-notes.md for sources).
3. From the repository root:    
```bash
uv run Month_3/Week_14/pipeline.py

```
## Inputs

| File | Source | Notes |
|---|---|---|
| `Reproject_Kaltungo_Wards.gpkg` | [GRID3](https://data.grid3.org/datasets/0824aded5f5a4d39b10871c667aa8ccf_0/explore?filters=eyJsZ2FuYW1lIjpbIkthbHR1bmdvIl19&location=9.831131%2C11.496417%2C10) | Kaltungo LGA ward boundaries used for spatial analysis. |
| `Kaltungo_Health_Facilities_raw.csv` | [GRID3](https://data.grid3.org/datasets/a0ed9627a8b240ff8b315a84575754a4_0/explore?location=9.926774%2C11.494199%2C10) | Health facility locations containing latitude and longitude coordinates. |
| `kaltungo_ward_population.csv` | [WorldPop(processed using zonal statistics)](https://hub.worldpop.org/geodata/summary?id=74736) | Ward population records used for attribute joining (`popsum`). Ward-level population totals derived by applying zonal sum statistics to the population raster using Kaltungo ward boundaries.  |
| `SRTMGL1.tif` | [SRTMGL1](https://portal.opentopography.org/rasterOutput?jobId=rt1795550930496) | Digital Elevation Model (DEM) used to calculate mean ward elevation. |
| `my_ndvi.tif` | [LC09_L2SP_186053_20260125_20260126_02_T1](https://earthexplorer.usgs.gov/scene/metadata/full/5e83d14f2fc39685/LC91860532026025LGN01/) | NDVI raster used to calculate average vegetation index |

## Outputs

| File | What it holds |
|---|---|
| `ward_indicators.gpkg` | Spatial ward dataset containing calculated accessibility, population, elevation, and NDVI indicators. |
| `ward_indicators.csv` | Attribute table containing calculated indicators for all 10 wards without geometry. |
| `facility_reach_map.png` | Map showing the percentage of each ward's area beyond 5 km from health facilities. |
| `pipeline.log` | Processing records, validation messages, warnings, and pipeline execution information. |

**Output folder:** [Output](./Week_14/outputs/)

## Findings
The analysis covered **10 wards in Kaltungo LGA**, identifying **107 health facilities**, with Kaltungo East having the highest number (23), while Bule/Kaltin and Yiri had the lowest (1 each). **Yiri recorded the greatest distance from its ward centroid to the nearest health facility (5.18 km)** and the highest percentage of land beyond 5 km from health facilities (52.5%), followed by Wange (14.3%) and Kaltungo East (10.5%). Kaltungo West had the highest population (92,439), while Yiri had the lowest (6,308). Mean elevation ranged from **332.9 m in Awak to 571.4 m in Wange**, while mean NDVI ranged from **0.218 in Kaltungo West to 0.306 in Yiri**.

## Limitations
The indicators have the following limitations:
- **Road-network accessibility:** The pipeline uses straight-line (Euclidean) distances rather than shortest road-network routes, so it does not account for road connectivity, actual travel distances, terrain barriers, or travel time.
- **Population distribution:** The analysis uses total ward populations rather than the spatial distribution of residents, making it impossible to determine how many people live beyond 5 km from health facilities.
- **5 km accessibility:** The percentage beyond 5 km represents ward land area, not the percentage of residents without access to healthcare.
- **Facility availability:** Facility counts do not indicate healthcare quality, staffing, equipment, capacity, or operational status.

## Weekly work
- [x] [Week 10](./Week_10/) GeoPandas
- [x] [Week 11](./Week_11/) CRS and spatial operations
- [x] [Week 12](./Week_12/) Rasters
- [x] [Week 13](./Week_13/) Batch processing
- [x] [Week 14](./Week_14/) Pipeline
