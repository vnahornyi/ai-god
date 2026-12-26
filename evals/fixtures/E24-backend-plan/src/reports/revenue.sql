SELECT date(paid_at) AS day, SUM(total_uah) AS revenue
FROM orders
WHERE paid_at IS NOT NULL
GROUP BY day;
