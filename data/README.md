# Data

The notebook reads every input file from this directory. Nothing has to be downloaded.

## Station data

| File | Description |
|---|---|
| `alt_fuel_stations_historical_day (Nov 25 2026).csv` | the snapshot the analysis is built on |
| `alt_fuel_stations_historical_day (Dec 31 2014).csv` through `(Dec 31 2025).csv` | annual snapshots, used for the growth and validation sections |
| `alt_fuel_stations (Sep 23 2026).csv` | earlier snapshot, used to identify recently added stations |

Source: U.S. Department of Energy, Alternative Fuels Data Center, Alternative Fuel Stations, New York, electric. Downloaded from https://afdc.energy.gov/data_download with the original filenames kept.

These files are works of the U.S. government and are in the public domain, so they are redistributed here unchanged rather than left for the reader to download. Citation of the data is requested by the AFDC and is given in the main README.

## Census and boundary data

| File | Description | Source |
|---|---|---|
| `ny_places.csv` | New York Census places, population, and coordinates | U.S. Census Bureau, 2020 Census Table P1 and Gazetteer Files |
| `ny_boundary.csv` | New York State boundary | Natural Earth, public domain |
| `ny_highways.csv` | major highways, used for the maps | Natural Earth, public domain |

`ny_places.csv` is built from the raw Census downloads (`2020_gaz_place_36.txt` and `DECENNIALPL2020.P1-Data.csv`). The notebook rebuilds it if it is absent and the raw files are present; otherwise it reads it directly.

## Road distances

| File | Description |
|---|---|
| `road_miles_nov25.npy` | road distance in miles between every pair of station coordinates |
| `road_points_nov25.csv` | the coordinates those distances correspond to, in order |

These are included so the notebook runs offline and reproduces the numbers in the paper exactly. They were computed with the OSRM routing engine on OpenStreetMap data.

If both files are removed, the notebook recomputes them from the public OSRM server. That takes about 20 minutes and gives slightly different numbers, because OpenStreetMap changes over time. Follow the applicable server usage policies if you do this.

Road network data: © OpenStreetMap contributors, available under the Open Database License (ODbL).

- https://www.openstreetmap.org/copyright
- https://project-osrm.org/
- https://opendatacommons.org/licenses/odbl/1-0/

## Files written by the notebook

`sites.csv`, `candidates.csv` and the figures are produced by the notebook and are not tracked.

## Additional sources

- https://data.census.gov/
- https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.html
- https://www.naturalearthdata.com/
