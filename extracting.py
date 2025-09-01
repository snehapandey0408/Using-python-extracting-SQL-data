import mysql.connector
import pandas as pd

# connect to MySQL
conn = mysql.connector.connect(
    host="127.0.0.1",
    user="username",     # change this
    password="password",   # change this
    database="merchandise_db"
)

cursor = conn.cursor()

# ==============================
# 1) Customers Table
# ==============================
print("="*80)
print("1) Customers (first 50 rows)")
print("="*80)
cursor.execute("SELECT * FROM customers LIMIT 50;")
rows = cursor.fetchall()
columns = [desc[0] for desc in cursor.description]  # get column names

df_customers = pd.DataFrame(rows, columns=columns)
print(df_customers.head(50).to_string(index=True))
# ==============================
# 2) Products Table
# ==============================
print("\n" + "="*80)
print("2) Products")
print("="*80)

cursor.execute("SELECT * FROM products;")
rows = cursor.fetchall()
columns = [desc[0] for desc in cursor.description]

df_products = pd.DataFrame(rows, columns=columns)
print(df_products.to_string(index=True))

#===========================
# 3) Most expensive Product
#==========================
print("\n"+"="*80)
print("3)Most expensive products")
print("="*80)
import mysql.connector
import pandas as pd

# connect to MySQL
conn = mysql.connector.connect(
    host="127.0.0.1",
    user="snehauser",     # change this
    password="TestPass123!",   # change this
    database="merchandise_db"
)

cursor = conn.cursor()

# ==============================
# 1) Customers Table
# ==============================
print("="*80)
print("1) Customers (first 50 rows)")
print("="*80)

cursor.execute("SELECT * FROM customers LIMIT 50;")
rows = cursor.fetchall()
columns = [desc[0] for desc in cursor.description]

df_customers = pd.DataFrame(rows, columns=columns)
print(df_customers.head(50).to_string(index=True))

# ==============================
# 2) Products Table
# ==============================
print("\n" + "="*80)
print("2) Products")
print("="*80)

cursor.execute("SELECT * FROM products;")
rows = cursor.fetchall()
columns = [desc[0] for desc in cursor.description]

df_products = pd.DataFrame(rows, columns=columns)
print(df_products.to_string(index=True))

# ==============================
# 3) Most Expensive Product
# ==============================
print("\n" + "="*80)
print("3) Most Expensive Product")
print("="*80)
cursor.execute("SELECT * FROM products ORDER BY price DESC LIMIT 1;")
rows = cursor.fetchall()
columns = [desc[0] for desc in cursor.description]

df_expensive = pd.DataFrame(rows, columns=columns)
print(df_expensive.to_string(index=False))

# ==============================
# 4) Least in Stock Product
# ==============================
print("\n" + "="*80)
print("4) Least in Stock Product")
print("="*80)

cursor.execute("SELECT * FROM products ORDER BY stock ASC LIMIT 1;")
rows = cursor.fetchall()
columns = [desc[0] for desc in cursor.description]

df_least_stock = pd.DataFrame(rows, columns=columns)
print(df_least_stock.to_string(index=False))


cursor.close()
conn.close()
