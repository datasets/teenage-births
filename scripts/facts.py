"""Print the figures quoted in README.md, datapackage.json and the chart titles, from data/.
    python3 scripts/facts.py
"""
import csv, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"


def load(name, key):
    out = {}
    for r in csv.DictReader(open(DATA / name)):
        out.setdefault(r[key], {})[int(r["year"])] = float(r["births_per_1000_women_15_to_19"])
    return out


C, R = load("teenage-births.csv", "country"), load("regions.csv", "region")
new = 2023  # last estimated year; 2024 is a projection
for n, v in R.items():
    print(n, {y: v[y] for y in (1960, 1980, 2000, 2010, 2020, new, 2024)})
print("world, change since 2000: %.0f%%" % (100 * (R["World"][new] / R["World"][2000] - 1)))
top = sorted(((v[new], n) for n, v in C.items()), reverse=True)
print(len(C), "places;", sum(x > 100 for x, _ in top), "above 100:", [n for x, n in top if x > 100])
print("highest", top[:3], "lowest", top[-6:])
print("lower than in 2000:", sum(v[new] < v[2000] for v in C.values()), "; higher:", [(n, v[2000], v[new]) for n, v in C.items() if v[new] > v[2000]])
for n in ("United States", "Chile", "India", "Nigeria", "Bulgaria", "Romania", "Denmark", "South Korea"):
    print(n, {y: C[n][y] for y in (1960, 2000, 2010, 2020, new)})
print("biggest falls since 2010:", [(round(100 * (v[new] / v[2010] - 1)), n, v[2010], v[new]) for n, v in sorted(C.items(), key=lambda i: i[1][new] / i[1][2010])[:8]])
