import pandas as pd
import re

# Load your dataset
df = pd.read_csv('data/Game_Data_2025_Total_All.csv', low_memory=False)

# Column to analyze
column_to_analyze = 'Number of Players Supported'  # Change this to any column name you want

# Fill missing values to avoid errors
df[column_to_analyze] = df[column_to_analyze].fillna('')

# Use a set to collect unique values
unique_values = set()

# Iterate over rows and split by ',' or '/'
for entry in df[column_to_analyze]:
    parts = re.split(r',\s*|/\s*', str(entry))  # Split by comma or slash with optional whitespace
    cleaned_parts = [part.strip() for part in parts if part.strip()]
    unique_values.update(cleaned_parts)

# Sort the unique values for easier reading
unique_values = sorted(unique_values)

# Print the result
print("✅ Unique values found in column '{}':\n".format(column_to_analyze))
for value in unique_values:
    print(value)

# Optionally save to a text or CSV file
with open('unique_values_from_column.txt', 'w', encoding='utf-8') as f:
    for value in unique_values:
        f.write(value + '\n')
