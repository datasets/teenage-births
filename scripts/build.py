"""Build data/ from archive/: births per 1,000 women aged 15 to 19, by country and year.
    python3 scripts/build.py        (standard library only)
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
GROUPS = {"WLD": "World", "SSF": "Sub-Saharan Africa", "LCN": "Latin America and the Caribbean", "SAS": "South Asia",
          "MEA": "Middle East, North Africa, Afghanistan and Pakistan", "ECS": "Europe and Central Asia",
          "EAS": "East Asia and Pacific", "NAC": "North America", "EUU": "European Union"}
# plainer names than the World Bank's
NAMES = {"BHS": "Bahamas", "COD": "DR Congo", "COG": "Congo", "CZE": "Czechia", "EGY": "Egypt", "GMB": "Gambia", "HKG": "Hong Kong",
         "IRN": "Iran", "KGZ": "Kyrgyzstan", "KNA": "Saint Kitts and Nevis", "KOR": "South Korea", "LAO": "Laos", "LCA": "Saint Lucia",
         "MAC": "Macao", "MAF": "Saint Martin (French part)", "FSM": "Micronesia", "NRU": "Nauru", "PRI": "Puerto Rico", "PRK": "North Korea", "PSE": "Palestinian territories",
         "RUS": "Russia", "SOM": "Somalia", "SVK": "Slovakia", "SYR": "Syria", "TUR": "Türkiye", "VCT": "Saint Vincent and the Grenadines",
         "VEN": "Venezuela", "VIR": "US Virgin Islands", "VNM": "Vietnam", "YEM": "Yemen", "SXM": "Sint Maarten (Dutch part)", "CIV": "Côte d'Ivoire"}


def stop(msg):
    raise SystemExit("build: " + msg)


info = {c["id"]: c for c in json.load(open(ROOT / "archive" / "countries.json"))}
region = lambda c: info[c]["region"]["value"].strip()
real = {c for c in info if region(c) != "Aggregates"}
LAST_ESTIMATE = 2023  # World Population Prospects 2024: later years are the UN's projections. Move this on when a new edition is loaded.
rate = {}
for r in json.load(open(ROOT / "archive" / "rates.json")):
    key = (r["id"], r["year"])
    if r["id"] in real or r["id"] in GROUPS:
        if key in rate:
            stop(f"{key} appears twice")
        if not 0 < r["value"] < 300:
            stop(f"{key}: {r['value']}")
        rate[key] = r["value"]
first, last = min(y for _, y in rate), max(y for _, y in rate)
have = {c for c, _ in rate}
if missing := set(GROUPS) - have:
    stop(f"missing groups {missing}")
if len(have & real) < 215:
    stop(f"only {len(have & real)} countries and territories")
for c in have:
    if any((c, y) not in rate for y in range(first, last + 1)):
        stop(f"{c} has a gap")
projected = lambda y: "yes" if y > LAST_ESTIMATE else "no"
name = lambda c: NAMES.get(c, info[c]["name"])


def write(file, head, rows):
    with open(ROOT / "data" / file, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)
    print(file, len(rows))


write("teenage-births.csv", ["country", "country_code", "region", "year", "births_per_1000_women_15_to_19", "projection"],
      [[name(c), c, region(c).replace("&", "and").replace("  ", " ").replace("and Caribbean", "and the Caribbean"), y, f"{rate[c, y]:.1f}", projected(y)] for c in sorted(have & real, key=name) for y in range(first, last + 1)])
write("regions.csv", ["region", "region_code", "year", "births_per_1000_women_15_to_19", "projection"],
      [[n, c, y, f"{rate[c, y]:.1f}", projected(y)] for c, n in GROUPS.items() for y in range(first, last + 1)])
