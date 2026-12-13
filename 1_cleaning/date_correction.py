import pandas as pd
from dateutil import parser
import re

# Load the dataset
df = pd.read_csv('data/Integrated_Total_MobyMetaVG_SafeMode_Working_ForDate.csv', low_memory=False)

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
def correct_date_format(date, meta_initial_date=None):
    date_str = str(date)
    try:
        # Case: "1-Nov", where "1" represents the year
        if re.match(r'^\d{1,2}-[A-Za-z]{3}$', date_str):
            parts = date_str.split('-')
            year = int(parts[0])
            year = f"20{year:02d}" if year <= 24 else f"19{year:02d}"  # Correct year interpretation
            month = parser.parse(parts[1]).strftime('%m')
            return f'{month}/01/{year}', 'N/A', f'{month}/01/{year}'

        # Case: Year only
        elif re.match(r'^\d{4}$', date_str):
            year = int(date_str)
            if year > 2024 or year < 1900:
                return 'N/A', 'N/A', 'N/A'  # Handle years out of range
            return f'01/01/{date_str}', 'N/A', f'01/01/{date_str}'

        # Case: Month and Year only
        elif re.match(r'^[A-Za-z]+\s\d{4}$', date_str) or re.match(r'^\d{2}/\d{4}$', date_str):
            parsed_date = parser.parse(date_str)
            year = parsed_date.year
            if year > 2024 or year < 1900:
                return 'N/A', 'N/A', 'N/A'  # Handle years out of range
            return f'{parsed_date.strftime("%m")}/01/{year}', 'N/A', f'{parsed_date.strftime("%m")}/01/{year}'

        # Case: Full Date
        else:
            parsed_date = parser.parse(date_str)
            year = parsed_date.year
            if year > 2024 or year < 1900:
                return 'N/A', 'N/A', 'N/A'  # Handle years out of range
            return parsed_date.strftime(f'%m/%d/{year}'), parsed_date.strftime(f'%m/%d/{year}'), parsed_date.strftime(f'%m/%d/{year}')
    except Exception:
        # Fallback to Meta_Initial Release Date if available and valid
        if meta_initial_date:
            try:
                parsed_date = parser.parse(meta_initial_date)
                year = parsed_date.year
                if year <= 2024 and year >= 1900:
                    return parsed_date.strftime('%m/%d/%Y'), parsed_date.strftime('%m/%d/%Y'), parsed_date.strftime('%m/%d/%Y')
            except Exception:
                pass
        return None, None, None

# Apply the function to extract the earliest date from "Other Platforms"
df['Earliest Platform Date'] = df['Other Platforms'].apply(extract_earliest_date)

# Use the earliest date if available, otherwise use the original "Release Date"
df['Corrected Release Format'], df['Full Date'], df['Assumed Date'] = zip(*df.apply(
    lambda row: correct_date_format(row['Earliest Platform Date'], row['Meta_Initial Release Date']) if row['Earliest Platform Date'] else correct_date_format(row['Release Date'], row['Meta_Initial Release Date']),
    axis=1
))

# Extract year and year/month columns
df['Year'] = df['Corrected Release Format'].apply(lambda x: x.split('/')[-1] if x and x != 'N/A' else None)

# Format Year and Month in YYYYMM
def format_year_and_month(date_str):
    if date_str is None or 'N/A' in date_str:
        return 'N/A'
    elif '/' in date_str:
        parts = date_str.split('/')
        return f"{parts[2]}{parts[0].zfill(2)}"  # Format as YYYYMM
    else:
        return None

df['Year and Month'] = df['Corrected Release Format'].apply(lambda x: format_year_and_month(x))

# Add Exact Release Date and Meta_Initial Release columns
df['Exact Release Date'] = df['Release Date']
df['Meta_Initial Release'] = df['Meta_Initial Release Date']

# Reorder the columns according to the specified order, placing the new columns first
df = df[['Exact Release Date', 'Meta_Initial Release', 'Earliest Platform Date', 'Corrected Release Format', 'Year', 'Year and Month', 'Full Date', 'Assumed Date']]

# Save the updated DataFrame back to a CSV file
df.to_csv('output/corrected_dataset_with_yyyy_mm_format_7.csv', index=False)

print("Date correction and formatting completed and saved to 'corrected_dataset_with_yyyy_mm_format.csv'")
