import pandas as pd
import re

def extract_min_max_players(value):
    if pd.isna(value) or value == '':
        return None, None
    value = str(value).strip()

    range_match = re.search(r'(\d+)\s*-\s*(\d+)', value)
    plus_match = re.search(r'(\d+)\+', value)
    exact_match = re.search(r'(\d+)', value)

    if range_match:
        min_val, max_val = range_match.groups()
        return int(min_val), int(max_val)
    elif plus_match:
        min_val = plus_match.group(1)
        return int(min_val), 100  # Assuming 100 as the upper bound for "+" cases
    elif exact_match:
        min_val = exact_match.group(1)
        return int(min_val), int(min_val)  # Exact number of players
    else:
        return None, None  # In case the value doesn't match any known pattern

def process_offline_online_flag(value):
    return 1 if pd.notna(value) and str(value).strip() != '' else 0

# Read the CSV file
file_path = 'data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv'
df = pd.read_csv(file_path, encoding='utf-8', dtype={'Number': str})

# Ensure 'Number' column exists and is not modified
if 'Number' not in df.columns:
    df['Number'] = df.index.astype(str)

# Process the data
df['Offline'] = df['Number of Offline Players'].apply(process_offline_online_flag)
df['Online'] = df['Number of Online Players'].apply(process_offline_online_flag)

df[['Min offline', 'Max offline']] = df['Number of Offline Players'].apply(extract_min_max_players).apply(pd.Series)
df[['Min online', 'Max online']] = df['Number of Online Players'].apply(extract_min_max_players).apply(pd.Series)
df[['Min support', 'Max support']] = df['Number of Players Supported'].apply(extract_min_max_players).apply(pd.Series)

# Calculate 'Total Min' and 'Total Max'
df['Total Min'] = df[['Min offline', 'Min online', 'Min support']].min(axis=1)
df['Total Max'] = df[['Max offline', 'Max online', 'Max support']].max(axis=1)

# Create a 'HasValue' column
output_columns = ['Offline', 'Online', 'Min offline', 'Max offline', 'Min online', 'Max online', 'Min support',
                  'Max support', 'Total Min', 'Total Max']
df['HasValue'] = df.apply(
    lambda row: 1 if (row['Offline'] == 1 or row['Online'] == 1 or row[output_columns[2:]].notnull().any()) else 0, axis=1)

# Select and order the columns for output
output_columns = ['Number', 'HasValue'] + output_columns
df_output = df[output_columns]

# Save the processed data to a new CSV file
output_file_path = 'output/Processed_Players_Flags_and_Stats_with_Number.csv'
df_output.to_csv(output_file_path, index=False)
print(f"Processed data saved to {output_file_path}")

# Print some information about the output DataFrame
print(f"Number of rows in output: {len(df_output)}")
print(f"Columns in output: {df_output.columns.tolist()}")
print(f"First few rows of output:")
print(df_output.head().to_string())

# Print value counts for HasValue column
print("\nValue counts for HasValue column:")
print(df_output['HasValue'].value_counts())

# Print some statistics for numeric columns
numeric_columns = ['Min offline', 'Max offline', 'Min online', 'Max online', 'Min support', 'Max support', 'Total Min', 'Total Max']
print("\nStatistics for numeric columns:")
print(df_output[numeric_columns].describe())