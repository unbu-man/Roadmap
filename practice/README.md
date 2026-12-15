# One shop, five data jobs

[Career map](../README.md) · [Study plan](../plan.md) · [Open the CSV](sales.csv)

A shop sells umbrellas and bottles. The owner sees umbrella sales fall in week 8 and wants to reduce the next order. **What would you check before agreeing?**

This is a synthetic teaching dataset. Each row is a product in one week. Weeks run from 1 to 12. Prices are whole US dollars per unit. A stockout day means the product was unavailable that day. Revenue here is units sold times unit price. We have no costs, returns, inventory balances, weather or supplier lead times.

## Choose a starting point

**Spreadsheet path.** Download [sales.csv](sales.csv) and open it in Excel, Numbers or Google Sheets. Add a revenue column with `=C2*D2` and fill down. Make a pivot table with product as rows, week as a filter and sums of units and revenue as values. Select weeks 9–12. Then plot all 12 weeks with separate lines for each product.

**Python and SQL path.** From the repository root, run the following with Python 3.9 or later. The script uses a temporary in-memory SQLite database and the Python standard library.

```sh
python3 practice/run.py
```

On Windows you can also use `py practice/run.py`. Read [report.sql](report.sql) and change the week filter to 5–8. Run again. Only the report should change. The forecast uses its own fixed test window in [run.py](run.py).

## Try one assignment before opening the answers

| Role | Assignment | Hand in |
| --- | --- | --- |
| Data Analyst | Compare weeks 7 and 8. Check whether the shop could sell umbrellas every day. | One annotated chart and a two-sentence recommendation |
| BI Analyst | Build a product filter and show units, revenue and stockout days. | A dashboard that matches the SQL totals |
| Data Engineer | Copy the dataset, duplicate a row, then try a missing row and an impossible stockout count separately. | Three failing tests and one clean run. Restore the original after each test |
| Data Scientist | Predict weekly sales using last week and the mean of the previous three weeks. Which rule works better for each product? | Four predictions per rule per product and an error table |
| Data Product Manager | Decide what the owner should see before ordering. | A sketch with one decision, one warning and one missing input |

<details>
<summary><strong>Check the report and the decision</strong></summary>

| Product | Units in weeks 9–12 | Revenue | Stockout days |
| --- | ---: | ---: | ---: |
| Umbrella | 103 | $618 | 0 |
| Bottle | 74 | $296 | 0 |
| Total | 177 | $914 | 0 |

Umbrella sales fell from 19 to 14 units, a decline of about 26%. The shop ran out for three days in week 8. Sales alone cannot tell us how many customers wanted an umbrella. Check availability and supplier lead time before cutting the order. Dividing by the four available days gives a clue but assumes those days represent the whole week.

</details>

<details>
<summary><strong>Check the forecasts</strong></summary>

For week 9, last week's umbrella sales give a forecast of 14. The trailing average gives (17 + 19 + 14) / 3 = 16.67. Actual sales were 23. Repeat for weeks 10–12, adding each week's actual sales to the history only after predicting it.

Mean absolute error (MAE) is the average size of the misses, ignoring their direction. For umbrellas the last-week errors are 9, 1, 3 and 2, so MAE is 15 / 4 = 3.75 units.

| Product | Last week MAE | Three-week mean MAE | Lower error in this window |
| --- | ---: | ---: | --- |
| Umbrella | 3.75 | 5.67 | Last week |
| Bottle | 1.75 | 1.25 | Three-week mean |

The two products favor different rules. Four test weeks per product give weak evidence about future performance. This forecasts recorded sales. Estimating lost demand requires more information.

</details>

## Make the project your own

Try a second test window ending in week 8. Explain how the stockout affects the result. Then use a longer permitted dataset and reserve fresh weeks for a final check. For a purchasing recommendation, add inventory on hand, deliveries already scheduled, lead time and the costs of overstocking and running out.
