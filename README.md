# Coverage Is Not Connectivity

Connectivity thresholds, critical stations, and the cost of robustness in New York State's EV fast-charging network.

Course project for SSIE 641 Advanced Topics in Network Science, Binghamton University, Fall 2026.
Instructor: Sadamori Kojaku.

Authors: Joubin Zahiri Khameneh, Shamim Sharbaf, Zeinab Davoudmanesh

## What the project does

Public policy describes fast-charging networks by a spacing standard, the largest distance allowed between consecutive chargers. This project treats the standard as a variable. The 684 public DC fast-charging sites recorded in New York State on November 25, 2026 are the nodes of a network, and two sites are linked when the road distance between them is at most the standard.

Research questions:

1. At which spacing standard does the network become fully connected, and where does it separate when the standard is tightened?
2. Which sites hold the network together, and which kinds of failure threaten statewide travel?
3. How many additional stations would stricter standards require, with and without the requirement that coverage survives the loss of any single site?

Main results:

- The network is fully connected from 43.0 miles and has no single point of failure from 45.7 miles.
- At 30 miles 98.7% of the sites are connected, but five northern cities are cut off. Connectivity of sites and coverage of cities are different things.
- Random site failures and independent port failures change little. Removing 13 low-degree corridor sites, the outage of one corridor operator, or a regional outage in the lower Hudson Valley divides the state.
- Stricter standards down to 35 miles need a few additional stations in the North Country, and more if coverage must survive the loss of any single site.

## Files

| File | Content |
|---|---|
| `ev_charging_network_ny.ipynb` | the complete analysis, with outputs |
| `supplementary_checks.py` | three supplementary calculations reported in the paper (see below) |
| `requirements.txt` | Python packages |
| `data/` | input files, see `data/README.md` |

## How to run

1. Install the packages: `pip install -r requirements.txt`
2. Open `ev_charging_network_ny.ipynb` and run all cells from top to bottom. This takes about 6 minutes. Figures and intermediate files are written to the `data` folder.
3. Optional: `python supplementary_checks.py` (about 8 minutes).

Every input file is in `data`, including the station snapshots and the precomputed road distances, so the notebook needs no internet connection and no separate download. If the road-distance files are removed, the notebook downloads the distances from the public OSRM server instead, which takes about 20 minutes and gives slightly different numbers, because OpenStreetMap changes over time.

## Supplementary calculations

Three numbers in the paper are not produced by the notebook. `supplementary_checks.py` runs the code of the notebook and then computes them:

1. The port-failure result for the CCS network with a low estimate of the number of CCS ports (18% of the trials instead of 10%).
2. The comparison of the six-community and seven-community solutions of the Leiden algorithm.
3. The station behind the 30-mile value of the combined growth series at the end of 2023.

The figure of stations added with and without the single-failure rule was redrawn for the paper from the table of Section 12, to mark the cases in which the target was not fully reached.

## Reproducibility note

A site that combines several stations is represented by its largest station. When two stations of a site have the same number of ports, the choice depends on the sort order of the installed pandas and NumPy versions. This changed one link in our runs (30,130 or 30,131 links at 50 miles). The numbers in the paper come from the run with 30,130 links. No other reported result is affected.

## Data sources

All input files are included in `data`. The station snapshots are U.S. government works in the public domain and are redistributed here unchanged.

- U.S. Department of Energy, Alternative Fuels Data Center: alternative fuel stations, New York, electric.
- U.S. Census Bureau: 2020 Census redistricting data, Table P1, and 2020 Gazetteer file for places.
- Road distances: OSRM routing engine on OpenStreetMap data. © OpenStreetMap contributors, available under the Open Database License (ODbL), https://www.openstreetmap.org/copyright
- Natural Earth: state boundary and roads for the maps. Made with Natural Earth.

Details and licenses are in `data/README.md`.
