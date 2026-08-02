import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from datetime import timedelta

def train_and_predict(df: pd.DataFrame, days_to_predict: int = 30) -> pd.DataFrame:
    """
    Trains a simple Linear Regression model on daily sales and predicts future sales.
    """
    if df.empty:
        return pd.DataFrame()
        
    # Aggregate sales by date
    daily_sales = df.groupby("Date")["Sales"].sum().reset_index()
    daily_sales = daily_sales.sort_values("Date")
    
    if len(daily_sales) < 5:
        # Not enough data for meaningful prediction
        return pd.DataFrame()
        
    # Convert dates to ordinal for regression
    daily_sales["Date_Ordinal"] = daily_sales["Date"].apply(lambda x: x.toordinal())
    
    # Prepare training data
    X = daily_sales[["Date_Ordinal"]]
    y = daily_sales["Sales"]
    
    # Train model
    model = LinearRegression()
    model.fit(X, y)
    
    # Generate future dates
    last_date = daily_sales["Date"].max()
    future_dates = [last_date + timedelta(days=i) for i in range(1, days_to_predict + 1)]
    future_dates_ordinal = [[d.toordinal()] for d in future_dates]
    
    # Predict
    future_predictions = model.predict(future_dates_ordinal)
    
    # Ensure no negative predictions (sales can't be negative)
    future_predictions = np.maximum(future_predictions, 0)
    
    # Create output DataFrame
    pred_df = pd.DataFrame({
        "Date": future_dates,
        "Predicted_Sales": future_predictions
    })
    
    return pred_df
