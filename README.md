# Two Belgian airports, two recovery paths

[**View the project website →**](https://panorama020207-glitch.github.io/airline-demand/)

How did passenger traffic at Brussels and Charleroi recover relative to 2019, and which airport had the stronger July–August peak?

## Main findings

| Measure | Brussels Airport | Charleroi Airport |
|---|---:|---:|
| 2025 passenger traffic relative to 2019 | 9.6% below | 37.2% above |
| First year after 2019 to regain its 2019 traffic | Below baseline through 2025 | 2022 |
| July–August daily traffic above the annual daily average, 2023–2025 | 22.4% | 15.4% |

Charleroi returned to its 2019 passenger total in 2022. Brussels had the stronger July–August peak in both periods studied.

![Annual passenger traffic at Brussels and Charleroi, indexed to 2019](figures/recovery.png)

[Recovery chart (PDF)](figures/recovery.pdf) · [Summer traffic chart (PDF)](figures/summer.pdf)

## Data and methods

The project uses 264 monthly passenger counts from January 2015 through December 2025, covering arrivals and departures at both airports. [Eurostat dataset](https://ec.europa.eu/eurostat/databrowser/product/view/AVIA_PAOA) · [Project data (CSV)](data/monthly_passengers.csv)

- **Recovery.** I summed the monthly counts by calendar year and divided each airport’s annual total by its own 2019 total, then multiplied by 100. An index of 100 means traffic matched its 2019 level.
- **Summer traffic.** For each airport and year, I divided the average daily traffic in July and August by the annual daily average, subtracted 1, and multiplied by 100. I averaged the resulting percentages for 2015–2019 and 2023–2025, giving each year equal weight.

The recovery measure uses full calendar years. The summer measure covers July and August. The results describe changes in traffic. The causes are outside the scope of the analysis.

## Reproduce the analysis

From the repository folder on macOS, run these commands with Python 3 installed.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 analysis.py
```

The script uses the included CSV, prints the results, and recreates both figures as PDFs and PNGs.

- [QUESTION.md](QUESTION.md) — research question and analysis plan
- [download_data.py](download_data.py) — retrieves the monthly counts from Eurostat
- [analysis.py](analysis.py) — calculates the results and generates the figures
- [index.html](index.html) — project website source
