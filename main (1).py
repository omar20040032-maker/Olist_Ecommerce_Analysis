import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

conn = sqlite3.connect("olist_ecommerce.db")
data_orders = {
    'order_id': ['o1', 'o2', 'o3', 'o4', 'o5', 'o6', 'o7', 'o8'],
    'customer_id': ['c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7', 'c8'],
    'order_status': ['delivered']*8,
    'order_purchase_timestamp': ['2026-01-10', '2026-01-15', '2026-02-12', '2026-02-20', '2026-03-05', '2026-03-18', '2026-04-02', '2026-04-25']
}
data_items = {
    'order_id': ['o1', 'o2', 'o3', 'o4', 'o5', 'o6', 'o7', 'o8'],
    'product_id': ['p1', 'p2', 'p1', 'p3', 'p2', 'p4', 'p1', 'p3'],
    'price': [100.0, 150.0, 100.0, 200.0, 150.0, 300.0, 100.0, 200.0]
}
data_products = {
    'product_id': ['p1', 'p2', 'p3', 'p4'],
    'product_category_name': ['Electronics', 'Health_Beauty', 'Watches_Gifts', 'Auto']
}
pd.DataFrame(data_orders).to_sql('orders', conn, if_exists='replace', index=False)
pd.DataFrame(data_items).to_sql('order_items', conn, if_exists='replace', index=False)
pd.DataFrame(data_products).to_sql('products', conn, if_exists='replace', index=False)

query = """
SELECT p.product_category_name AS Category, SUM(i.price) AS Total_Revenue, COUNT(o.order_id) AS Total_Orders
FROM order_items i JOIN orders o ON i.order_id = o.order_id JOIN products p ON i.product_id = p.product_id
GROUP BY p.product_category_name ORDER BY Total_Revenue DESC;
"""
analysis_df = pd.read_sql_query(query, conn)
plt.figure(figsize=(10, 5))
sns.barplot(x='Category', y='Total_Revenue', data=analysis_df, palette='viridis')
plt.title('Total Revenue by Product Category (Olist Analysis)')
plt.savefig('category_revenue_analysis.png')
print("--- SUCCESS ---")
conn.close()
