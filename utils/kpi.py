import pandas as pd

def calculate_kpis(df: pd.DataFrame) -> dict:
    """
    Calculates key performance indicators (KPIs) from clean data.
    """
    if df.empty:
        return {}
        
    total_sales = df["Sales"].sum()
    total_revenue = total_sales # Assuming Sales = Revenue in this context
    total_orders = len(df)
    total_products_sold = df["Quantity"].sum()
    average_order_value = total_sales / total_orders if total_orders > 0 else 0
    
    # Highest selling and lowest selling products by quantity
    product_sales = df.groupby("Product")["Quantity"].sum()
    
    highest_selling_product = product_sales.idxmax() if not product_sales.empty else "N/A"
    lowest_selling_product = product_sales.idxmin() if not product_sales.empty else "N/A"
    
    return {
        "Total Sales": float(total_sales),
        "Total Revenue": float(total_revenue),
        "Total Orders": int(total_orders),
        "Total Products Sold": int(total_products_sold),
        "Average Order Value": float(average_order_value),
        "Highest Selling Product": highest_selling_product,
        "Lowest Selling Product": lowest_selling_product
    }
