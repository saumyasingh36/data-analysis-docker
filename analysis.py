import pandas as pd
import os

def main():
    print("="*50)
    print("Starting Data Analysis")
    print("="*50)

    # Define the path to the dataset relative to this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(script_dir, 'data', 'sample_dataset.csv')

    # Check if the file exists
    if not os.path.exists(data_path):
        print(f"Error: Dataset not found at {data_path}")
        return

    # Load the dataset
    try:
        df = pd.read_csv(data_path)
        print("Dataset loaded successfully.\n")
    except Exception as e:
        print(f"Failed to load dataset: {e}")
        return

    # Basic information about the dataset
    print("--- Dataset Overview ---")
    print(df.info())
    print("\n")

    print("--- First 5 Rows ---")
    print(df.head())
    print("\n")

    # Data transformation: Calculate Total Revenue per row
    df['Total_Revenue'] = df['Quantity'] * df['Price']

    # Aggregation: Total revenue by Category
    print("--- Total Revenue by Category ---")
    category_revenue = df.groupby('Category')['Total_Revenue'].sum().reset_index()
    category_revenue = category_revenue.sort_values(by='Total_Revenue', ascending=False)
    print(category_revenue.to_string(index=False))
    print("\n")

    # Aggregation: Top Selling Products by Quantity
    print("--- Top Products by Quantity Sold ---")
    product_quantity = df.groupby('Product')['Quantity'].sum().reset_index()
    product_quantity = product_quantity.sort_values(by='Quantity', ascending=False)
    print(product_quantity.to_string(index=False))
    print("\n")

    # Aggregation: Top Grossing Products by Revenue
    print("--- Top Products by Revenue ---")
    product_revenue = df.groupby('Product')['Total_Revenue'].sum().reset_index()
    product_revenue = product_revenue.sort_values(by='Total_Revenue', ascending=False)
    print(product_revenue.to_string(index=False))
    print("\n")

    # Aggregation: Daily Revenue Trend
    print("--- Daily Revenue Trend ---")
    daily_revenue = df.groupby('Date')['Total_Revenue'].sum().reset_index()
    daily_revenue = daily_revenue.sort_values(by='Date', ascending=True)
    print(daily_revenue.to_string(index=False))
    print("\n")

    # Summary statistics for numerical columns
    print("--- Summary Statistics ---")
    print(df[['Quantity', 'Price', 'Total_Revenue']].describe())
    print("\n")

    print("="*50)
    print("Data Analysis Complete")
    print("="*50)

if __name__ == "__main__":
    main()
