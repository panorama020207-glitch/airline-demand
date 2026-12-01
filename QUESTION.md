# How did international airline passenger traffic change from 1949 to 1960?

I will investigate two parts of this question. How fast did annual passenger traffic grow, and which months were consistently busy or quiet relative to their own year?

## Data and plan

The AirPassengers series contains one observation per month, measured in thousands of passengers. I will sum the months to compare annual totals. Then I will divide each month's count by its own year's monthly average so that later, busier years do not dominate the seasonal comparison.

Dataset documentation: https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/AirPassengers.html

CSV source: https://raw.githubusercontent.com/jbrownlee/Datasets/master/airline-passengers.csv
