from transaction_cleaner import clean_transactions
from product_cleaner import clean_products
import analytics

def main():
    print("-" * 30)
    print("Starting data cleaning pipeline...")
    print("-" * 30)
    # Step 1: Clean transactions
    df_transactions = clean_transactions()
    print("-" * 30)
    # Step 2: Clean products
    df_products = clean_products()
    print("-" * 30)
    
    print("Data cleaning completed.")
    print(f"Transactions shape: {df_transactions.shape}")
    print(f"Products shape: {df_products.shape}")
    
    print("-" * 30)
    
    print("Starting data analysis")
    print("-" * 30)
    analytics.monthly_summary() # Simple montly summary (Orders / Revenue / AOV)
    print("-" * 30)
    analytics.product_summary() # Summary of products with most Revenue
    print("-" * 30)
    analytics.top_customers_summary() # Top overall customers by Revenue
    print("-" * 30)
    analytics.recency_summary() # Avearge recency summary
    print("-" * 30)
    analytics.country_summary()
    print("-" * 30)

if __name__ == "__main__":
    main()
