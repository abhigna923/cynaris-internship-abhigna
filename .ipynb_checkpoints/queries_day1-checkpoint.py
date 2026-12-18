import sqlite3
import pandas as pd
conn = sqlite3.connect("sales.db")
cursor = conn.cursor()
cursor.execute("DROP TABLE IF EXISTS sales")
cursor.execute("""
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    region TEXT,
    amount DECIMAL(10,2),
    sale_date DATE,
    quantity INTEGER,
    discount DECIMAL(4,2)
)
""")
sales_data = [
    (1, 'Laptop', 'North', 85000, '2026-01-15', 2, 0.05),
    (2, 'Phone', 'South', 45000, '2026-02-20', 5, 0.10),
    (3, 'Tablet', 'East', 32000, '2026-01-28', 3, 0.00),
    (4, 'Laptop', 'West', 85000, '2026-03-10', 1, 0.15),
    (5, 'Phone', 'North', 45000, '2026-02-05', 4, 0.05),
    (6, 'Headphones', 'South', 8000, '2026-03-15', 10, 0.00),
    (7, 'Tablet', 'North', 32000, '2026-04-01', 2, 0.08),
    (8, 'Laptop', 'East', 85000, '2026-01-20', 3, 0.10),
    (9, 'Phone', 'West', 45000, '2026-04-18', 6, 0.00),
    (10, 'Headphones', 'East', 8000, '2026-02-28', 8, 0.05),
    (11, 'Tablet', 'South', 32000, '2026-03-22', 1, 0.12),
    (12, 'Laptop', 'South', 85000, '2026-05-10', 2, None)
]
cursor.executemany(
    "INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?, ?)",
    sales_data
)
conn.commit()
q1 = pd.read_sql_query(
    "SELECT * FROM sales", conn
)
print("\n1. All Sales Records\n", q1)
q2 = pd.read_sql_query(
    "SELECT product, amount FROM sales", conn
)
print("\n2. Product and Amount\n", q2)
q3 = pd.read_sql_query(
    "SELECT * FROM sales WHERE region='North' AND amount > 40000",
    conn
)
print("\n3. North Region with Amount Above 40000\n", q3)
q4 = pd.read_sql_query(
    "SELECT * FROM sales WHERE region='North' OR region='South'",
    conn
)
print("\n4. North or South Region\n", q4)
q5 = pd.read_sql_query(
    "SELECT * FROM sales WHERE NOT product='Laptop'",
    conn
)
print("\n5. Products Other Than Laptop\n", q5)
q6 = pd.read_sql_query(
    "SELECT * FROM sales WHERE product LIKE 'Lap%'",
    conn
)
print("\n6. Products Starting With Lap\n", q6)
q7 = pd.read_sql_query(
    "SELECT * FROM sales WHERE region IN ('East', 'West')",
    conn
)
print("\n7. East and West Regions\n", q7)
q8 = pd.read_sql_query(
    "SELECT * FROM sales WHERE amount BETWEEN 30000 AND 50000",
    conn
)
print("\n8. Amount Between 30000 and 50000\n", q8)
q9 = pd.read_sql_query(
    "SELECT * FROM sales WHERE discount IS NULL",
    conn
)
print("\n9. Missing Discount Records\n", q9)
q10 = pd.read_sql_query(
    "SELECT * FROM sales WHERE sale_date >= '2026-03-01'",
    conn
)
print("\n10. Sales From March Onwards\n", q10)
q3.to_csv("north_sales.csv", index=False)
print("\nCSV exported successfully: north_sales.csv")
conn.close()
