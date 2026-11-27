# Data

The notebook reads all input files from this folder. File names are matched by pattern, so the original download names can be kept.

## Files in this repository

|File|Content|Source and license|
|-|-|-|
|`ny\\\_places.csv`|Census 2020 places in New York with population and center point|U.S. Census Bureau, 2020 Census redistricting data (P.L. 94-171), Table P1, and 2020 Gazetteer file for places. Work of the U.S. Government. Please cite the Census Bureau.|
|`road\\\_miles\\\_nov25.npy`, `road\\\_points\\\_nov25.csv`|road distances in miles between the 792 coordinates of the open DC fast stations, and the list of those coordinates|Computed in November 2026 with the public OSRM server (router.project-osrm.org) from OpenStreetMap data. © OpenStreetMap contributors. These two files are made available under the Open Database License (ODbL) 1.0, https://opendatacommons.org/licenses/odbl/1-0/|
|`ny\\\_boundary.csv`, `ny\\\_highways.csv`|outline of New York State and major highways, used only for drawing maps|Natural Earth, 1:10m admin 1 states and provinces, and roads. Public domain.|

## Files to download

The station files of the Alternative Fuels Data Center (AFDC) are not in this repository. Download them from https://afdc.energy.gov/data\_download and put them in this folder.

|File|How to get it|Needed|
|-|-|-|
|`alt\\\_fuel\\\_stations\\\_historical\\\_day (Nov 25 2026).csv`|Dataset: Alternative fuel stations (historical). Fuel type: Electric. State: New York. Date: November 25, 2026. Format: CSV.|yes|
|`alt\\\_fuel\\\_stations\\\_historical\\\_day (Dec 31 2014).csv` to `(Dec 31 2025).csv`|the same download for December 31 of each year from 2014 to 2025|optional, for the growth analysis (Section 11)|
|`alt\\\_fuel\\\_stations (Sep 23 2026).csv`|an earlier current-stations download, used only for one comparison in Section 1.1|optional|

The AFDC provides the data "as is" under its Data Download Terms and Conditions, shown on the download page.

## Rebuilding the other files

* `ny\\\_places.csv`: if the file is missing, the notebook builds it from `2020\\\_gaz\\\_place\\\_36.txt` (2020 Gazetteer file for places, New York, https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.html) and `DECENNIALPL2020.P1-Data.csv` (Table P1 for all places in New York, https://data.census.gov).
* Road distances: if the two files are missing, the notebook downloads them from the OSRM server. Please respect the usage policy of the server. The results then differ slightly from the paper.
* `ny\\\_boundary.csv` and `ny\\\_highways.csv`: if they are missing, the maps are drawn without outline and highways.

