"""Fetch two monthly Eurostat series and validate the replacement before saving."""
import csv
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/avia_paoa"
folder = Path(__file__).resolve().parent / "data"
folder.mkdir(exist_ok=True)
months = [f"{year}-{month:02}" for year in range(2015, 2026) for month in range(1, 13)]
rows = []
for code, airport in [("BE_EBBR", "Brussels"), ("BE_EBCI", "Charleroi")]:
    filters = dict(lang="EN", freq="M", unit="PAS", tra_meas="PAS_CRD",
                   rep_airp=code, schedule="TOTAL", tra_cov="TOTAL",
                   sinceTimePeriod="2015-01", untilTimePeriod="2025-12")
    url = API + "?" + urlencode(filters)
    print(url)
    with urlopen(url, timeout=90) as response:
        series = json.load(response)
    if any(size != 1 for key, size in zip(series["id"], series["size"]) if key != "time"):
        raise ValueError("Expected one series per airport")
    positions = series["dimension"]["time"]["category"]["index"]
    for month in months:
        index = str(positions[month])
        count = series["value"].get(index)
        if not isinstance(count, int) or count < 0:
            raise ValueError(f"Missing or invalid count for {airport}, {month}")
        rows.append((month, airport, code, count, series.get("status", {}).get(index, "")))
target = folder / "monthly_passengers.csv"
with target.with_suffix(".tmp").open("w", newline="") as stream:
    writer = csv.writer(stream)
    writer.writerow(["month", "airport", "airport_code", "passengers", "eurostat_flag"])
    writer.writerows(rows)
target.with_suffix(".tmp").replace(target)
