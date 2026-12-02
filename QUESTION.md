# Passenger traffic at Brussels and Charleroi airports

How did passenger traffic at Brussels and Charleroi airports recover relative to 2019, and which airport had the stronger July–August peak?

The initial project explored historical international traffic. I refined the question to compare two Belgian airports using a common definition and a directly traceable official source.

## Data

Eurostat, Air passenger transport by type of schedule, transport coverage and main airports (avia_paoa). January 2015 through December 2025, monthly passenger counts. Reporting airports: Brussels (BE_EBBR) and Charleroi/Brussels South (BE_EBCI). Measure: passengers carried, arrivals and departures combined. Unit: individual passengers. Total schedule and total transport coverage.

[Official Eurostat table](https://ec.europa.eu/eurostat/databrowser/product/view/AVIA_PAOA) · [Belgian methodology](https://ec.europa.eu/eurostat/cache/metadata/en/avia_pa_esms_be.htm)

## Methods

1. Sum the monthly counts by airport and year. Express each annual total as a percentage of that airport’s 2019 total. Recovery means the first full calendar year after 2019 with an index of at least 100.
2. Within each airport and year, divide July–August passengers per day by full-year passengers per day. Subtract one and multiply by 100 for the summer premium. Compare the mean yearly premiums for 2015–2019 and 2023–2025, giving each year equal weight. The recovery graph retains the disruption years 2020–2022, which are excluded from the summer comparison.
