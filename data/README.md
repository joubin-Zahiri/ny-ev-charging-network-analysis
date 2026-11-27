# Data

The notebook reads input files from this directory.

## Included Datasets

| File | Description | Source and License |
|---|---|---|
| `ny_places.csv` | New York Census places, population, and geographic coordinates | U.S. Census Bureau, 2020 Census Table P1 and Gazetteer Files |
| `ny_boundary.csv` | New York State boundary | Natural Earth, public domain |
| `ny_highways.csv` | Major highways used for map visualization | Natural Earth, public domain |

## External Datasets

AFDC station datasets are not included in this repository. Download them from the [Alternative Fuels Data Center](https://afdc.energy.gov/data_download) and place them in this directory.

| Dataset | Date | Required |
|---|---|---|
| Historical EV charging stations, New York | November 25, 2026 | Yes |
| Annual historical snapshots | December 31, 2014–2025 | Optional |
| Earlier EV charging station snapshot | September 23, 2026 | Optional |

Use the original download filenames.

## Road Distance Data

The following files are not distributed with this repository:

- `road_miles_nov25.npy`
- `road_points_nov25.csv`

The notebook contains code to regenerate these files using OSRM and OpenStreetMap data. Follow the applicable server usage policies and licensing requirements.

Road network data: © OpenStreetMap contributors.

- [OpenStreetMap copyright and licensing](https://www.openstreetmap.org/copyright)
- [OSRM](https://project-osrm.org/)
- [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)

Regenerated road distances may produce minor numerical differences from the original analysis.

## Additional Data Sources

- [U.S. Census Bureau](https://data.census.gov/)
- [Census Gazetteer Files](https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.html)
- [Natural Earth](https://www.naturalearthdata.com/)
