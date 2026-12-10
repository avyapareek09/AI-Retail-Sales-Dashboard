import pandas as pd
from sqlalchemy import create_engine

# Paste your CSV path here
csv_path = r"C:\Users\LENOVO\Desktop\AI-Retail-Sales-Dashboard\Sample - Superstore for Tableau 9.x versions.csv"

# Read the CSV
df = pd.read_csv(csv_path)

# Connect to MySQL
engine = create_engine(
    "mysql+pymysql://root:4200@localhost/retail_sales_dashboard"
)

# Import into MySQL
df.to_sql(
    "orders",
    con=engine,
    if_exists="replace",
    index=False
)

print("✅ Data imported successfully!")