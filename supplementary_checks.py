import io
import json
import contextlib
import random
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import igraph as ig

plt.show = lambda *a, **k: None

nb = json.load(open("ev_charging_network_ny.ipynb"))
ns = {}
for cell in nb["cells"]:
    if cell["cell_type"] == "code":
        with contextlib.redirect_stdout(io.StringIO()):
            exec("".join(cell["source"]), ns)
        plt.close("all")
globals().update(ns)

print("1. CCS port failure with a low estimate of the CCS ports")
groups = site_groups(station_m, same_operator, 100, True)
types = df["EV Connector Types"].apply(lambda s: sum(t in s.split() for t in ["J1772COMBO", "CHADEMO", "TESLA"]))
low_station = np.where(df["ccs"], np.ceil(df["EV DC Fast Count"] / types.clip(lower=1)), 0)
low = []
for k in range(len(sites_ccs)):
    row = df[(df["point"] == sites_ccs["point"][k]) & (df["EV Network"] == sites_ccs["network"][k])].index[0]
    low.append(low_station[groups == groups[row]].sum())
low = np.maximum(np.array(low), 1)
print("ports of the CCS sites:", int(ports_ccs.sum()), "  low estimate:", int(low.sum()))
for eps in [30, 40, 50]:
    base = after_failure(R_ccs, C_ccs, eps, [])[1]
    for label, m in [("all ports", ports_ccs), ("low estimate", low)]:
        runs = failure_curve(R_ccs, C_ccs, eps, [q ** m for q in q_published[1:]], 200, 1800)[:, :, 1]
        share = [float((runs[a] < base - 1e-9).mean()) for a in range(len(runs))]
        print(eps, "miles,", label, ": share of trials with a loss at q =", list(zip(q_published[1:], share)))

print()
print("2. Leiden: six and seven communities")
runs = []
for seed in range(200):
    random.seed(seed)
    p = g50.community_leiden(objective_function="modularity", n_iterations=-1)
    runs.append((len(p), p.modularity, p.membership))
print("number of communities over 200 runs:", pd.Series([r[0] for r in runs]).value_counts().to_dict())
six = [r for r in runs if r[0] == 6]
seven = [r for r in runs if r[0] == 7]
print("modularity, six communities:", round(max(r[1] for r in six), 4), "  seven:", round(max(r[1] for r in seven), 4))
table = pd.crosstab(np.array(six[0][2]), np.array(seven[0][2]))
table.index = [sites["city"][np.array(six[0][2]) == k].value_counts().index[0] for k in table.index]
print(table)

print()
print("3. The station behind the 30-mile value of the combined series at the end of 2023")
dates = sorted(snapshots)
years = [d.year for d in dates]
if 2023 not in years or 2024 not in years:
    print("needs the annual AFDC snapshots for 2023 and 2024, see data/README.md")
    raise SystemExit

d23 = [d for d in dates if d.year == 2023][0]
d24 = [d for d in dates if d.year == 2024][0]

def combined_30(date, drop):
    h = snapshots[date]
    h = h[h["Status Code"].isin(["E", "T"]) & ~h["ID"].isin(drop)]
    extra = df[(pd.to_datetime(df["Open Date"]) <= date) & ~df["ID"].isin(snapshots[date]["ID"])]
    lat = np.append(h["Latitude"].values, extra["Latitude"].values)
    lon = np.append(h["Longitude"].values, extra["Longitude"].values)
    D = detour * miles(lat, lon, lat, lon)
    Cd = detour * miles(places["lat"].values, places["lon"].values, lat, lon)
    return coverage(build_graph(D, 30), Cd, 30, pop)[0]

base = combined_30(d23, [])
print("combined series, end of 2023:", round(base, 4))
h23 = snapshots[d23]
gone = h23[~h23["ID"].isin(snapshots[d24]["ID"]) & ~h23["ID"].isin(df["ID"])]
for _, r in gone.iterrows():
    c = combined_30(d23, [r["ID"]])
    if c < base - 1e-6:
        print("without", r["Station Name"], "in", r["City"], "(", r["EV DC Fast Count"], "ports ):", round(c, 4))
