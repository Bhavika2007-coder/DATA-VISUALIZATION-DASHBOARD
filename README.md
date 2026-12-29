# Task 3: Data Visualization Dashboard

Charts built with Python (Matplotlib and Seaborn) on a restaurant tips dataset of 244 bills.

![Dashboard](dashboard.png)

## Charts
| Chart | Shows |
|---|---|
| Bar | Total sales by day |
| Line | Average bill by group size, for lunch and dinner |
| Pie | Share of sales by day |
| Histogram | Distribution of bill amounts |
| Scatter | Relationship between bill and tip |

## Key insights
- Saturday has the highest sales (36.8%), followed by Sunday (33.7%).
- Friday has the lowest sales (6.8%).
- Most bills are small to medium.
- Bigger groups generally spend more. Some group sizes have very few bills.
- Bigger bills tend to get bigger tips.

## Files
- visualize.py: code for the charts
- tips.csv: dataset
- dashboard.png: output

## How to run
    pip install pandas matplotlib seaborn
    python visualize.py
