import pandas as pd
import os

products_path = os.path.abspath("../data/clean/clean_products.csv")
products = pd.read_csv(products_path)

print(products.head())
print("Shape:", products.shape)

# Missing values
print(products.isnull().sum())

# Duplicates
print("Duplicates:", products.duplicated().sum())

# Unique product IDs
print("Unique product_ids:", products['product_id'].nunique())
