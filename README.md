# My GeoDev Lab Africa Project  
>This project will identify and map populated communities in Kaltungo LGA where geographic access to healthcare is relatively poor by combining population distribution, health-facility locations, and shortest road-network travel distances.
## The Question
>Which Populated Wards and Settlements in Kaltungo LGA, Gombe State have poor access to health facilities based on population distribution and the shortest available road-network to the nearest health facility?
# Month 1: GIS Foundation and Data EcoSystem
- [x] [Week 1](project-brief.md): Project brief with a source link for every dataset
- [x] [Week 2](data-note.md): Data Downloaded, opened and described
- [x] [Week 3](data-preparation.md): Reprojected, clipped and quality checked
- [x] [Week 4](month-1-summary.md
): First Spatial Analysis

# Month 2: Development Environment and Early Python
- [x] [Week 5](Screenshot/Week_5_Screenshot.png): set up Python, VS Code and the terminal. [hello.py](hello.py) runs.
- [x] [Week 6](pyproject.toml) Set up the project with [uv](uv.lock) and added pandas. [check.py](check.py) prints the pandas version.
- [x] [Week 7](Screenshot/week7.png) [analyse.py](analyse.py) reads [wards.csv](wards.csv), converts each area and classifies each ward.
- [x] [Week 8](Screenshot/week8.png) [inspect_data.py](inspect_data.py) summarizes Area and Unique IDs in my [Ward_Boundaries.csv](Ward_Boundaries.csv) data.
- [x] [Week 9](Screenshot/week9.png) Consolidation and Refractoring
## Month 2 Reflection
What clicked: Transitioning from manual scripts to clean, Python functions.
Still fuzzy: Sharpening confidence in handling mixed data types during automated cleaning.
Capstone insight: Structured function design turns raw Month 1 spatial data into reliable, repeatable outputs.
# Month 3 Geospatial Python Automation
- [x] [Week 10](Month_3/Week_10/): GeoPandas. Loaded, checked, joined and mapped my [Health Facilities in Kaltungo LGA](Month_3/Week_10/my_map.png) in code.
- [x] [Week 11](Month_3/Week_11/): Week 11: CRS and spatial operations. Reprojected to EPSG:32632 and measured [Facility count](Month_3/Week_11/my_count.py) and [Kaltungo LGA](Month_3/Week_11/my_crs.py) area in km2. Limitation: Facility count only counts the number of health facilites in each ward but do not give details about there quality of service.
- [x] [Week 12](Month_3/Week_12/): Rasters. Computed [NDVI](Month_3/Week_12/my_map.png) for Kaltungo LGA and summarised [DEM](Month_3/Week_12/my_zonal.py) mean per polygon (ward boundary).
- [x] [Week 13](Month_3/Week_13/): Batch processing. [my_batch.py](Month_3/Week_13/my_batch.py) CSV to GeoPackage point conversion for every file in a folder and logs each run.
- [x] [Week 14](Month_3/Week_14/): Pipeline. One command builds ward-level health facility accessibility, population, elevation, and NDVI indicators for Kaltungo LGA, Gombe State.

### Month 3 Reflection
The idea that finally clicked for me this month was **processing and automation**, especially how a pipeline can automate everything from raw data processing to the final map with just one command. What is still fuzzy is my ability to rewrite the entire code independently without referring to previous scripts or learning materials. **My pipeline revealed that healthcare accessibility varies across Kaltungo LGA, with Yiri Ward having the poorest geographical access, as 52.5% of its land area lies beyond 5 km from a health facility.**


Built over twelve months with Geodev Lab Africa, cohort one. See [project-brief.md](project-brief.md) for the full brief.
