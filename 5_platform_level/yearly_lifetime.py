import pandas as pd
import sqlite3
from datetime import datetime
import numpy as np

# Function to calculate lifetime accumulation and its natural log
def calculate_lifetime(df, group_by_cols, columns_of_interest):
    # Calculate lifetime accumulations and their natural logs for the specified columns
    for col in columns_of_interest:
        lifetime_col = 'Lifetime_' + col
        df[lifetime_col] = df.groupby(group_by_cols)[col].cumsum()  # Lifetime accumulation
        df['Ln_' + lifetime_col] = np.log(df[lifetime_col].replace(0, np.nan))  # Natural log, handling zeros

    return df

# Connect to SQLite database
conn = sqlite3.connect('game_data.db')

# Specify the file name and sheet name
file_name = 'data/PlatformLevel_Small_19Oct_classified.xlsx'
#sheet_name = 'Global'

# Define chunk size for processing the file in smaller batches
chunksize = 10000

# Define the updated columns of interest for lifetime calculation
columns_of_interest = [
    'NumberOfGames',
    'SingleHome',
    'MultiHome',
    'InternetBased',
    'Online',
    'Offline',
    'SingleTotal',
    'CoupleTotal',
    'MultiTotal',
    'NotSingleTotal',
    'SH.SP.OF',
    'SH.SP.ON',
    'SH.CP.OF',
    'SH.CP.ON',
    'SH.MP.OF',
    'SH.MP.ON',
    'SH.NSP.OF',
    'SH.NSP.ON',
    'MH.SP.OF',
    'MH.SP.ON',
    'MH.CP.OF',
    'MH.CP.ON',
    'MH.MP.OF',
    'MH.MP.ON',
    'MH.NSP.OF',
    'MH.NSP.ON',
]

# Read the Excel file
df = pd.read_excel(file_name)

# Drop the existing table (if it exists) to avoid schema mismatch issues
conn.execute('DROP TABLE IF EXISTS game_data')

# Process the dataframe in chunks
for start in range(0, len(df), chunksize):
    end = start + chunksize
    chunk = df.iloc[start:end].copy()

    # Convert 'Date' to datetime
    chunk['Date'] = pd.to_datetime(chunk['Date'], format='%m/%d/%Y')

    # Add 'Month' and 'Year' for grouping, though we're only calculating lifetime
    chunk['Year'] = chunk['Date'].dt.year
    chunk['Month'] = chunk['Date'].dt.month

    # Calculate lifetime accumulations and their logarithms for the columns of interest
    chunk = calculate_lifetime(chunk, ['Platform Name'], columns_of_interest)

    # Append the processed chunk to the SQLite database
    chunk.to_sql('game_data', conn, if_exists='append', index=False)

    print(f"Processed rows {start} to {end}")

# Query the database to get the final result with all processed data
final_df = pd.read_sql_query("SELECT * FROM game_data", conn)

# Save the final result to a new Excel file
final_df.to_excel('output/LifeTime_PlatformLevel_Small_19Oct_classified.xlsx', index=False)

# Close the SQLite connection
conn.close()

print("Lifetime accumulation and Ln values have been successfully calculated and saved.")
