import pandas as pd
from dateutil import parser
import re

# Load the dataset
df = pd.read_csv('data/MobyMetaMissingRecordsDone.csv', low_memory=False)

# Function to extract the earliest date from the first platform in "Other Platforms"
def extract_earliest_date(platforms):
    try:
        first_date = re.search(r'\((.*?)\)', str(platforms))
        if first_date:
            return first_date.group(1)
        return None
    except Exception:
        return None

# Function to correct the date format based on available information
def correct_date_format(date):
    date_str = str(date)
    try:
        # Case: "1-Nov"
        if re.match(r'^\d{1,2}-[A-Za-z]{3}$', date_str):
            parts = date_str.split('-')
            year = int(parts[0])
            year = f"20{year:02d}" if year <= 24 else f"19{year:02d}"
            month = parser.parse(parts[1]).strftime('%m')
            return f'{month}/01/{year}', 'N/A', f'{month}/01/{year}'

        # Case: Year only
        elif re.match(r'^\d{4}$', date_str):
            year = int(date_str)
            if year > 2024 or year < 1900:
                return 'N/A', 'N/A', 'N/A'
            return f'01/01/{date_str}', 'N/A', f'01/01/{date_str}'

        # Case: Month and Year only
        elif re.match(r'^[A-Za-z]+\s\d{4}$', date_str) or re.match(r'^\d{2}/\d{4}$', date_str):
            parsed_date = parser.parse(date_str)
            year = parsed_date.year
            if year > 2024 or year < 1900:
                return 'N/A', 'N/A', 'N/A'
            return f'{parsed_date.strftime("%m")}/01/{year}', 'N/A', f'{parsed_date.strftime("%m")}/01/{year}'

        # Case: Full Date
        else:
            parsed_date = parser.parse(date_str)
            year = parsed_date.year
            if year > 2024 or year < 1900:
                return 'N/A', 'N/A', 'N/A'
            return parsed_date.strftime(f'%m/%d/{year}'), parsed_date.strftime(f'%m/%d/{year}'), parsed_date.strftime(f'%m/%d/{year}')
    except Exception:
        return None, None, None

# Extract earliest platform date
df['Earliest Platform Date'] = df['Other Platforms'].apply(extract_earliest_date)

# Apply date correction logic
df['Corrected Release Format'], df['Full Date'], df['Assumed Date'] = zip(*df.apply(
    lambda row: correct_date_format(row['Earliest Platform Date']) if row['Earliest Platform Date'] else correct_date_format(row['Release Date']),
    axis=1
))

# Extract year
df['Year'] = df['Corrected Release Format'].apply(lambda x: x.split('/')[-1] if x and x != 'N/A' else None)

# Format year and month as YYYYMM
def format_year_and_month(date_str):
    if date_str is None or 'N/A' in date_str:
        return 'N/A'
    elif '/' in date_str:
        parts = date_str.split('/')
        return f"{parts[2]}{parts[0].zfill(2)}"
    else:
        return None

df['Year and Month'] = df['Corrected Release Format'].apply(format_year_and_month)

# Add Exact Release Date column
df['Exact Release Date'] = df['Release Date']

# Reorder columns
df = df[['Exact Release Date', 'Earliest Platform Date', 'Corrected Release Format', 'Year', 'Year and Month', 'Full Date', 'Assumed Date']]

# Save to CSV
df.to_csv('output/corrected_dataset_with_yyyy_mm_format_9.csv', index=False)

print("Date correction and formatting completed and saved to 'corrected_dataset_with_yyyy_mm_format_8.csv'")
