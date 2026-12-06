"""Kaltungo LGA Month 3 pipeline skeleton: from raw data to an analysis-ready ward dataset.

Run from the root of your repository:
    uv run Month_3/Week_14/pipeline.py
"""
import logging
import time
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

import ward_tools as wt

#----- settings: the only part I edit for my project -----
WARDS = Path("data/processed/Reproject_Kaltungo_Wards.gpkg")
WARDS_LAYER = "Reproject_Kaltungo_Wards"
FACILITIES_CSV = Path("data/raw/Kaltungo_Health_Facilities_raw.csv")
POPULATION_CSV = Path("data/raw/kaltungo_ward_population.csv")
DEM = Path("data/raw/SRTMGL1.tif")
NDVI = Path("data/processed/my_ndvi.tif")
WORKING_CRS = "EPSG:32632"
REACH_M = 5000
OUT_DIR = Path("Month_3/Week_14/outputs")
# ---------------------------------------------------- #

OUT_DIR.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler(OUT_DIR / "pipeline.log", mode="w"),
        logging.StreamHandler(),
    ],
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)
log = logging.getLogger("pipeline")

def load():
    """Read every input and report how many rows each one has."""
    wards = wt.load_layer(WARDS, WARDS_LAYER)
    facilities = wt.load_points_from_csv(FACILITIES_CSV)
    population = pd.read_csv(POPULATION_CSV)
    log.info("Loaded %d wards, %d facilities, %d population rows",
             len(wards), len(facilities), len(population))
    return wards, facilities, population


def prepare(wards, facilities):
    """Put both vector layers in the working CRS with valid geometry."""
    wards = wt.prepare(wards, WORKING_CRS)
    facilities = wt.prepare(facilities, WORKING_CRS)
    log.info("Reprojected everything %s", WORKING_CRS)
    return wards, facilities


def analyse(wards, facilities, population):
    """Add one indicator column at a time, then join the population table."""
    wards["area_km2"] = (wards.area / 1_000_000).round(2)
    wards = wt.count_points(wards, facilities, "wardname", "facilities")
    wards = wt.nearest_distance_km(wards, facilities, "nearest_km")
    wards = wt.percent_beyond(wards, facilities, REACH_M, "pct_beyond_5km")
    wards = wt.zonal_mean(wards, DEM, "mean_elev_m", decimals=1)
    wards = wt.zonal_mean(wards, NDVI, "mean_ndvi", decimals=3)

    wards["join_key"] = wards["wardname"].apply(wt.clean_name)
    population["join_key"] = population["ward_name"].apply(wt.clean_name)
    wards = wards.merge(
        population[["join_key", "popsum"]], on="join_key", how="left"
    )
    matched = wards["popsum"].notna().sum()
    if matched < len(wards):
        log.warning("population matched only %d of %d wards",
                    matched, len(wards))
    wards = wards.drop(columns="join_key")
    log.info("Analysis complete")
    return wards


def check(wards, facilities):
    """Test results against things that must be true, and warn if not."""
    counted = wards["facilities"].sum()
    if counted != len(facilities):
        outside = len(facilities) - counted
        log.warning("%d facilities fall outside every ward", outside)
    else:
        log.info("Check passed: all %d facilities counted once", counted)
    
    pct = wards["pct_beyond_5km"]
    if ((pct < 0) | (pct > 100)).any():
        log.warning("Some percentages are outside 0 to 100")
    else:
        log.info("Check passed: every percentage is between 0 and 100")

def export(wards, facilities):
    """Write the dataset, a table and a map into the outputs folder."""
    wards.to_file(OUT_DIR / "ward_indicators.gpkg", layer="ward_indicators")
    table = wards.drop(columns="geometry")
    table.to_csv(OUT_DIR / "ward_indicators.csv", index=False)

    fig, ax = plt.subplots(figsize=(7, 8))
    wards.plot(ax=ax, column="pct_beyond_5km", cmap="YlOrRd", legend=True,
               edgecolor="#037E8E", legend_kwds={"label": "% of ward beyond 5 km"})
    facilities.plot(ax=ax, color="#0B1f33", markersize=10)
    ax.set_title("Kaltungo LGA Health facility reach by ward")
    ax.set_axis_off()
    fig.savefig(OUT_DIR / "facility_reach_map.png", dpi=150, bbox_inches="tight")
    log.info("Wrote outputs to %s", OUT_DIR)    


def main():
    """Run the five stages in order: this is the table of contents."""
    start = time.perf_counter()
    wards, facilities, population = load()
    wards, facilities = prepare(wards, facilities)
    wards = analyse(wards, facilities, population)
    check(wards, facilities)
    export(wards, facilities)
    log.info("Pipeline finished in %.1f seconds", time.perf_counter() - start)

if __name__ == "__main__":
    main()
