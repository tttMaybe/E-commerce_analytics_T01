import pandas as pd
import os

def clean_products():
    products_path = os.path.abspath("../data/raw/products.csv")
    products = pd.read_csv(products_path)

    output_dir = "../data/clean"
    print("Shape:", products.shape)

    # Convert to int (coerce invalid entries)
    products['product_id'] = pd.to_numeric(products['product_id'], errors='coerce')

    # Drop rows with invalid product_id
    products = products.dropna(subset=['product_id'])
    products['product_id'] = products['product_id'].astype(int)

    # Drop duplicates
    products = products.drop_duplicates(subset=['product_id'])
    
    # Removing whitespaces
    products['product_name'] = products['product_name'].str.strip()
    products['brand'] = products['brand'].str.strip()

    # Removing missing values from "Brand"
    products['brand'] = products['brand'].fillna('Unknown')

    # Removing currency symbols or commas if present
    products['base_price'] = products['base_price'].replace(r'[\$,]', '', regex=True)
    products['base_price'] = pd.to_numeric(products['base_price'], errors='coerce')

    # Removing products with zero or negative prices:
    products = products[products['base_price'] > 0]

    products.to_csv(os.path.join(output_dir, 'clean_products.csv'), index=False)
    print(f"Cleaned dataset saved to {output_dir}")
    
    return products