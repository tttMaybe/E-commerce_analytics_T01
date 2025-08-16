import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta
import os

# Specify the output directory (relative path)
output_dir = '../data/raw'

# Ensure the output directory exists
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# Initialize Faker for realistic data
fake = Faker()
Faker.seed(42)
np.random.seed(42)
random.seed(42)

# --- Generate products.csv ---
n_products = 500
product_categories = ['Electronics', 'Fashion', 'Home', 'Sports', 'Books', 'Toys']
brands = ['Sony', 'Apple', 'Adidas', 'Nike', 'Bosch', 'Penguin', 'Lego', 'Reebok', 'Samsung', '']
products_data = {
    'product_id': range(100, 100 + n_products),
    'product_name': [fake.catch_phrase() + ' Product' for _ in range(n_products)],
    'brand': [random.choice(brands) for _ in range(n_products)],
    'base_price': np.round(np.random.uniform(5.0, 1000.0, n_products), 2)
}
df_products = pd.DataFrame(products_data)
# Set ~5% of brands to missing
df_products.loc[np.random.choice(df_products.index, int(n_products * 0.05), replace=False), 'brand'] = ''
# Save to specified path
df_products.to_csv(os.path.join(output_dir, 'products.csv'), index=False)

# --- Generate transactions.csv ---
n_transactions = 50000
customer_ids = np.random.randint(10000, 99999, n_transactions)
# Add ~0.5% invalid customer_ids (0 or 999999)
invalid_indices = np.random.choice(n_transactions, int(n_transactions * 0.005), replace=False)
customer_ids[invalid_indices[:len(invalid_indices)//2]] = 0
customer_ids[invalid_indices[len(invalid_indices)//2:]] = 999999

# Generate dates (2023–2024)
start_date = datetime(2023, 1, 1)
end_date = datetime(2024, 12, 31)
dates = [start_date + timedelta(days=random.randint(0, (end_date - start_date).days)) for _ in range(n_transactions)]
# Mixed date formats
date_formats = ['%Y-%m-%d', '%m/%d/%Y', '%Y-%m-%d %H:%M:%S']
order_dates = []
for d in dates:
    fmt = random.choice(date_formats)
    if random.random() < 0.01:  # ~1% missing dates
        order_dates.append('')
    else:
        order_dates.append(d.strftime(fmt))

# Product IDs (some invalid)
valid_product_ids = df_products['product_id'].values
product_ids = np.random.choice(valid_product_ids, n_transactions).astype(float)  # Use float to allow np.nan
# ~1% invalid/blank product_ids
invalid_product_indices = np.random.choice(n_transactions, int(n_transactions * 0.01), replace=False)
invalid_choices = np.random.choice([99999, np.nan], len(invalid_product_indices))
product_ids[invalid_product_indices] = invalid_choices

# Product categories with typos and TEST rows
typo_categories = {
    'Electronics': ['Electroncs', 'Electornics'],
    'Fashion': ['Fashon', 'Fahsion'],
    'Home': ['Hmoe', 'Homee'],
    'Sports': ['Sprts', 'Sportss'],
    'Books': ['Boks', 'Bookss'],
    'Toys': ['Toyss', 'Tyo']
}
categories = np.random.choice(product_categories, n_transactions)
# ~2% typos
typo_indices = np.random.choice(n_transactions, int(n_transactions * 0.02), replace=False)
for idx in typo_indices:
    cat = categories[idx]
    categories[idx] = random.choice(typo_categories[cat])
# ~0.5% TEST rows
test_indices = np.random.choice(n_transactions, int(n_transactions * 0.005), replace=False)
categories[test_indices] = 'TEST'

# Countries with typos and blanks
countries = ['USA', 'Canada', 'Germany', 'UK', 'Japan', 'Australia', 'France']
country_typos = {
    'USA': [' USA ', 'U.S.A', 'US'],
    'Canada': ['Cnada', 'Canda'],
    'Germany': ['Germny', 'Gremany'],
    'UK': [' UK ', 'U.K'],
    'Japan': ['Jpan', 'Japn'],
    'Australia': ['Austrlia', 'Austraila'],
    'France': ['Frnce', 'Fance']
}
country_list = np.random.choice(countries, n_transactions)
# ~2% typos
typo_country_indices = np.random.choice(n_transactions, int(n_transactions * 0.02), replace=False)
for idx in typo_country_indices:
    country_list[idx] = random.choice(country_typos[country_list[idx]])
# ~1% blanks
blank_country_indices = np.random.choice(n_transactions, int(n_transactions * 0.01), replace=False)
country_list[blank_country_indices] = ''

# Quantities (some strings)
quantities = np.random.randint(1, 11, n_transactions).astype(str)
# ~0.5% string quantities
string_qty_indices = np.random.choice(n_transactions, int(n_transactions * 0.005), replace=False)
string_quantities = ['one', 'two', 'three', 'four', 'five']
quantities[string_qty_indices] = np.random.choice(string_quantities, len(string_qty_indices))

# Revenue (some with symbols/commas)
revenues = np.round(np.random.uniform(1.0, 5000.0, n_transactions), 2).astype(str)
# ~0.5% malformed revenue
malformed_rev_indices = np.random.choice(n_transactions, int(n_transactions * 0.005), replace=False)
for idx in malformed_rev_indices:
    rev = revenues[idx]
    if random.random() < 0.5:
        revenues[idx] = f'${rev}'
    else:
        revenues[idx] = f'{float(rev):,.2f}'

# Order IDs with ~0.5% duplicates
order_ids = list(range(100000, 100000 + n_transactions))
dup_indices = np.random.choice(n_transactions, int(n_transactions * 0.005), replace=False)
for idx in dup_indices:
    order_ids[idx] = random.choice(order_ids[:idx])

# Create transactions DataFrame
df_transactions = pd.DataFrame({
    'order_id': order_ids,
    'customer_id': customer_ids,
    'order_date': order_dates,
    'product_id': product_ids,
    'product_category': categories,
    'country': country_list,
    'quantity': quantities,
    'revenue': revenues
})

# Ensure some products are never sold
unused_products = np.random.choice(valid_product_ids, 50, replace=False)
df_transactions = df_transactions[~df_transactions['product_id'].isin(unused_products)]

# Save to specified path
df_transactions.to_csv(os.path.join(output_dir, 'transactions.csv'), index=False)

print(f"Generated transactions.csv and products.csv in {output_dir}")