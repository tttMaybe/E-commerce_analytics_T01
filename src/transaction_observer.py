import duckdb
import os

csv_path = os.path.abspath("../data/clean/clean_transactions.csv")

con = duckdb.connect(database=':memory:')

df = con.execute(f"""
    SELECT *
    FROM '{csv_path}'
""").df()

print("Initial data shape:", df.shape)
print(df.isnull().sum())
print("Duplicates:", df.duplicated().sum())
print("Test rows (customer_id=0 or 999999):", df[(df['customer_id']==0) | (df['customer_id']==999999)].shape[0])
print(df.dtypes)