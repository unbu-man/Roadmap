-- Each row covers one product for one week. Use the last four weeks.
SELECT product,
       SUM(units_sold) AS units,
       SUM(units_sold * unit_price_usd) AS revenue_usd,
       SUM(days_out_of_stock) AS stockout_days
FROM sales
WHERE week BETWEEN 9 AND 12
GROUP BY product
ORDER BY revenue_usd DESC, product;
