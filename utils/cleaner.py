import pandas as pd
import numpy as np

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans the input dataset by removing duplicates, handling missing values,
    and correcting data types.
    """
    df_clean = df.copy()
    
    # 1. Remove duplicates
    df_clean = df_clean.drop_duplicates()
    
    # 2. Handle missing values
    # Drop rows where critical columns are missing
    critical_cols = ["Date", "Product", "Sales", "Quantity", "Unit Price"]
    df_clean = df_clean.dropna(subset=critical_cols)
    
    # Fill remaining missing values with appropriate defaults
    df_clean["Category"] = df_clean["Category"].fillna("Unknown")
    df_clean["Customer"] = df_clean["Customer"].fillna("Guest")
    df_clean["Payment Method"] = df_clean["Payment Method"].fillna("Unknown")
    
    # 3. Convert dates
    df_clean["Date"] = pd.to_datetime(df_clean["Date"], errors='coerce')
    df_clean = df_clean.dropna(subset=["Date"]) # drop rows where date parsing failed
    
    # 4. Convert numerical values
    num_cols = ["Quantity", "Unit Price", "Sales"]
    for col in num_cols:
        df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
    
    df_clean = df_clean.dropna(subset=num_cols) # drop rows where numerical parsing failed
    
    # Ensure Quantity is int
    df_clean["Quantity"] = df_clean["Quantity"].astype(int)
    
    # 5. Normalize text values
    text_cols = ["Product", "Category", "Customer", "Payment Method"]
    for col in text_cols:
        df_clean[col] = df_clean[col].astype(str).str.title().str.strip()
        
    return df_clean
