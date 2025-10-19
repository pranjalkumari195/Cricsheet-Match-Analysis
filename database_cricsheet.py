import pandas as pd
from sqlalchemy import create_engine
import os

# Create database connection
db_path = r"D:\Cricsheet Match Data Analysis\cricsheet.db"
engine = create_engine(f"sqlite:///{db_path}")

# Folder where CSV files are stored
csv_folder = r"D:\Cricsheet Match Data Analysis"

# Load CSVs into pandas
tables = {
    "test_matches": "test_matches_summary.csv",
    "odi_matches": "odi_matches_summary.csv",
    "t20_matches": "t20_matches_summary.csv",
    "ipl_matches": "ipl_matches_summary.csv"
}

# Insert each CSV into the database
for table_name, csv_file in tables.items():
    csv_path = os.path.join(csv_folder, csv_file)
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        df.to_sql(table_name, con=engine, if_exists='replace', index=False)
        print(f"✅ Table '{table_name}' loaded successfully with {len(df)} records.")
    else:
        print(f"⚠️ CSV file not found for {table_name}: {csv_path}")

print("\n🎯 All available match data loaded into database successfully!")
