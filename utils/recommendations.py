import pandas as pd

def generate_recommendations(df: pd.DataFrame, prediction_df: pd.DataFrame = None) -> list:
    """
    Generates actionable business recommendations based on current and predicted sales.
    """
    recommendations = []
    
    if df.empty:
        return ["Not enough data to generate recommendations."]
        
    # Analyze by product
    product_qty = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)
    
    if len(product_qty) > 0:
        top_product = product_qty.index[0]
        bottom_product = product_qty.index[-1]
        
        recommendations.append({
            "type": "Inventory",
            "message": f"Increase stock for high-demand products like '{top_product}'."
        })
        
        recommendations.append({
            "type": "Marketing",
            "message": f"Run promotions or discount campaigns for slow-moving products like '{bottom_product}'."
        })
        
    # Analyze payment methods
    payment_counts = df["Payment Method"].value_counts()
    if not payment_counts.empty:
        top_payment = payment_counts.index[0]
        recommendations.append({
            "type": "Operations",
            "message": f"Optimize checkout process for '{top_payment}', as it is the most popular payment method."
        })
        
    # Example prediction-based recommendation
    if prediction_df is not None and not prediction_df.empty:
        if "Predicted_Sales" in prediction_df.columns:
            trend = prediction_df["Predicted_Sales"].diff().mean()
            if trend > 0:
                recommendations.append({
                    "type": "Strategy",
                    "message": "Sales are predicted to rise. Prepare inventory and staffing for peak periods."
                })
            elif trend < 0:
                recommendations.append({
                    "type": "Strategy",
                    "message": "Sales show a potential downward trend. Consider aggressive marketing."
                })

    if not recommendations:
        recommendations.append({"type": "General", "message": "Keep monitoring your dashboard for new insights."})
        
    return recommendations
