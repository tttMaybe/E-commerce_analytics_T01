import duckdb
import pandas as pd
import os
from datetime import datetime

def clean_transactions():
    output_dir = "../data/clean"
    csv_path = os.path.abspath("../data/raw/transactions.csv")
    df = pd.read_csv(csv_path)

    print("Initial data shape:", df.shape)

    df_clean = df.drop_duplicates()  # Remove duplicates

    # Remove test customers and test product rows
    df_clean = df_clean[
        (df_clean['customer_id'] != 0) & 
        (df_clean['customer_id'] != 999999)
    ]
    df_clean = df_clean[df_clean['product_category'] != 'TEST']
    print("After cleaning duplicates and test rows:", df_clean.shape)

    # Date cleaning
    def parse_date(x):
        for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%d-%m-%Y", "%Y/%m/%d", "%Y-%m-%d %H:%M:%S"):
            try:
                return datetime.strptime(x, fmt)
            except:
                continue
        return pd.NaT

    df_clean['order_date'] = df_clean['order_date'].astype(str).apply(parse_date)
    df_clean['order_date'] = pd.to_datetime(df_clean['order_date'], errors='coerce')
    df_clean = df_clean.dropna(subset=['order_date'])
    print("After removing invalid dates:", df_clean.shape)

    # Country normalization
    df_clean['country'] = df_clean['country'].str.strip()
    df_clean['country'] = df_clean['country'].replace({
        'Austraila': 'Australia', 'Austrlia': 'Australia',
        'Cnada': 'Canada', 'Canda': 'Canada',
        'United States': 'USA', 'Unted States': 'USA', 'U.S.A': 'USA', 'US': 'USA',
        'U.K': 'UK',
        'Frnce': 'France', 'Frnce' : 'France', 'Fance': 'France',
        'Germny': 'Germany', 'Gremany': 'Germany',
        'Jpan': 'Japan', 'Japn': 'Japan'
    })

    # Product category normalization
    df_clean['product_category'] = df_clean['product_category'].replace({
        'Electroncs': 'Electronics', 'Electornics': 'Electronics',
        'Fashon': 'Fashion', 'Fahsion': 'Fashion',
        'Homee': 'Home', 'Hmoe': 'Home',
        'Toyss': 'Toys', 'Tyo': 'Toys',
        'Boks': 'Books', 'Bookss': 'Books',
        'Sprts': 'Sports', 'Sportss': 'Sports',
    })

    # Clean revenue and quantity
    df_clean['revenue'] = df_clean['revenue'].replace(r'[\$,]', '', regex=True).astype(float)
    df_clean['quantity'] = pd.to_numeric(df_clean['quantity'], errors='coerce')

    df_clean.to_csv(os.path.join(output_dir, 'clean_transactions.csv'), index=False)
    print(f"Cleaned dataset saved to {output_dir}")

    return df_clean
