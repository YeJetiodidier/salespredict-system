import pandas as pd
import re

def validate_dataset(df: pd.DataFrame) -> tuple[bool, str, pd.DataFrame]:
    """
    Validates that the uploaded dataset contains the required columns,
    allowing for common column name variations.
    Renames columns to the standard format and returns the modified DataFrame.
    Returns (True, "Success", renamed_df) if valid, else (False, error_message, df).
    """
    column_mapping = {
        "Date": ["date", "order date", "sales date", "created at", "timestamp"],
        "Product": ["product", "item", "product name", "item name", "article"],
        "Category": ["category", "product category", "department", "type"],
        "Quantity": ["quantity", "qty", "amount", "units sold"],
        "Unit Price": ["unit price", "price", "cost", "item price"],
        "Sales": ["sales", "total", "total amount", "revenue", "sales amount"],
        "Customer": ["customer", "client", "buyer", "customer name", "user"],
        "Payment Method": ["payment method", "payment", "payment type", "transaction type"]
    }
    
    # Normalize input dataframe columns to lower case alphanumeric + spaces
    def normalize_col(col_name):
        return re.sub(r'[^a-zA-Z0-9\s]', ' ', str(col_name)).lower().strip()
        
    actual_columns = {col: normalize_col(col) for col in df.columns}
    
    missing_columns = []
    rename_dict = {}
    
    # Try to map every required column
    for standard_col, synonyms in column_mapping.items():
        found = False
        for actual_col, normalized in actual_columns.items():
            if normalized in synonyms:
                rename_dict[actual_col] = standard_col
                found = True
                break
        
        if not found:
            missing_columns.append(standard_col)
            
    if missing_columns:
        error_msg = f"Missing required columns: {', '.join(missing_columns)}. Please ensure your dataset contains these fields."
        return False, error_msg, df
        
    # Rename the DataFrame columns to match the standard
    renamed_df = df.rename(columns=rename_dict)
    
    return True, "Dataset is valid and columns have been standardized.", renamed_df
