import pandas as pd
import os

transactions_path = os.path.abspath("../data/clean/clean_transactions.csv")
transactions = pd.read_csv(transactions_path)

products_path = os.path.abspath("../data/clean/clean_products.csv")
products = pd.read_csv(products_path)

def monthly_summary():
    # Adding Month column to dataset
    transactions['order_date'] = pd.to_datetime(transactions['order_date'])
    transactions['order_month'] = transactions['order_date'].dt.to_period('M')
    
    monthly_summary = transactions.groupby('order_month').agg(
        orders=('order_id', 'nunique'),
        revenue=('revenue', 'sum')
    ).reset_index()
    monthly_summary['AOV'] = round(monthly_summary['revenue'] / monthly_summary['orders'], 2)
    
    print(monthly_summary)
    
def product_summary():
    df = transactions.merge(products, on='product_id', how='left')
    category_revenue = df.groupby('product_category')['revenue'].sum().sort_values(ascending=False).reset_index()
    print("Revenue by Product Category:")
    print(category_revenue) 
    
import pandas as pd

def country_summary():
    summary = transactions.groupby('country').agg(
        total_orders=('order_id', 'nunique'),
        total_revenue=('revenue', 'sum'),
        unique_customers=('customer_id', 'nunique')
    ).reset_index()
    
    # Calculate averages
    summary['avg_orders_per_customer'] = summary['total_orders'] / summary['unique_customers']
    summary['avg_revenue_per_customer'] = summary['total_revenue'] / summary['unique_customers']
    
    # Sort by avg revenue per customer
    summary = summary.sort_values(by='avg_revenue_per_customer', ascending=False)
    
    print("\nCountry-level Summary (top 10 by avg revenue per customer):")
    print(summary.head(10))

def top_customers_summary():
    top_customers = transactions.groupby('customer_id').agg(
    total_revenue=('revenue', 'sum'),
    total_orders=('order_id', 'nunique')
    ).sort_values(by='total_revenue', ascending=False).reset_index()

    print(top_customers.head(10))

def recency_summary():
    latest_date = transactions['order_date'].max()
    
    recency = transactions.groupby('customer_id').agg(
        last_purchase=('order_date', 'max')
    ).reset_index()
    recency['recency_days'] = (latest_date - recency['last_purchase']).dt.days
    
    average_recency = recency['recency_days'].mean()
    print(f"Average days since last purchase: {average_recency:.1f}")