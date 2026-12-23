"""Download the birth rate of women aged 15 to 19 by country (World Bank indicator SP.ADO.TFRT, from the UN).
    python3 scripts/fetch.py        (standard library only)

Writes archive/rates.json, archive/countries.json (names and regions) and archive/sources.json.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
API = "https://api.worldbank.org/v2/"
FILES = {"rates.json": API + "country/all/indicator/SP.ADO.TFRT?format=json&per_page=30000",
         "countries.json": API + "country?format=json&per_page=500"}


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=180) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {e}")
            time.sleep(10 * attempt)


ARCHIVE.mkdir(exist_ok=True)
files = []
for name, url in FILES.items():
    body = get(url)
    d = json.loads(body)
    if len(d) != 2 or d[0]["pages"] != 1:
        raise SystemExit(f"fetch: {name} isn't the single page expected: {str(d)[:200]}")
    keep = d[1] if name == "countries.json" else [
        {"id": r["countryiso3code"], "name": r["country"]["value"], "year": int(r["date"]), "value": r["value"]} for r in d[1] if r["value"] is not None]
    (ARCHIVE / name).write_text("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in keep) + "\n]\n")
    files.append({"name": name, "url": url, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest(), "updatedByWorldBank": d[0].get("lastupdated", "")})
    print(name, len(keep))
(ARCHIVE / "sources.json").write_text(json.dumps({"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
    "note": "rates.json keeps the code, name, year and value of each row that has a value; countries.json is as served", "files": files}, indent=2) + "\n")
