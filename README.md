# Olist Ecommerce Analysis Project

This is my university project for data analysis using Python and SQL. 

## What I did in this project:
1. Created a SQLite database (`olist_ecommerce.db`) and made tables for orders, items, and products.
2. Inserted the ecommerce data into the database using Python Pandas.
3. Wrote a SQL query with `JOIN` and `GROUP BY` to calculate the total revenue and total orders for each product category.
4. Generated a bar chart (`category_revenue_analysis.png`) using Matplotlib and Seaborn to show which categories make the most money.

## The SQL Query I used:
```sql
SELECT p.product_category_name AS Category, SUM(i.price) AS Total_Revenue, COUNT(o.order_id) AS Total_Orders
FROM order_items i 
JOIN orders o ON i.order_id = o.order_id 
JOIN products p ON i.product_id = p.product_id
GROUP BY p.product_category_name 
ORDER BY Total_Revenue DESC;
