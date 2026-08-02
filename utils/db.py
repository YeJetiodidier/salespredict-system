import sqlite3
import pandas as pd
import os

# Get path to 'database/database.db' relative to this file
DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "database", "database.db"))

def save_data(df: pd.DataFrame, table_name: str = "sales_data"):
    """Saves the DataFrame to SQLite database."""
    # Ensure database directory exists
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    
    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql(table_name, conn, if_exists="replace", index=False)

def load_data(table_name: str = "sales_data") -> pd.DataFrame:
    """Loads the DataFrame from SQLite database."""
    if not os.path.exists(DB_PATH):
        return None
        
    with sqlite3.connect(DB_PATH) as conn:
        try:
            # Check if table exists
            cursor = conn.cursor()
            cursor.execute(f"SELECT name FROM sqlite_master WHERE type='table' AND name='{table_name}'")
            if cursor.fetchone() is None:
                return None
                
            df = pd.read_sql(f"SELECT * FROM {table_name}", conn)
            
            # SQLite stores dates as text, so parse them back if Date column exists
            if "Date" in df.columns:
                df["Date"] = pd.to_datetime(df["Date"], errors='coerce')
                
            return df
        except Exception:
            return None
