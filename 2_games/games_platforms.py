import pandas as pd

# Step 1: Read the CSV file with encoding handling
file_path = 'data/Final16may.csv'
try:
    df = pd.read_csv(file_path, encoding='utf-8')
except UnicodeDecodeError:
    df = pd.read_csv(file_path, encoding='latin1')

# Check if the required columns exist
required_columns = ['Product Title', 'Platforms']
if not all(column in df.columns for column in required_columns):
    print(f"Error: One or more required columns {required_columns} are missing from the CSV.")
    exit(1)

# Step 2: Extract the relevant columns
df = df[required_columns]

# Step 3: Handle NaN values in 'Platforms' column by filling them with an empty string
df['Platforms'] = df['Platforms'].fillna('')

# Step 4: Split the Platforms column
df['Platforms List'] = df['Platforms'].str.split(',')

# Step 5: Count the number of platforms
df['Number of platforms'] = df['Platforms List'].apply(len)

# Step 6: Determine Multihoming
df['Multihoming'] = df['Number of platforms'].apply(lambda x: 1 if x > 1 else 0)

# Step 7: Create separate columns for each platform
max_platforms = 15
for i in range(max_platforms):
    df[f'Platform No{i+1}'] = df['Platforms List'].apply(lambda x: x[i].strip() if i < len(x) else '')

# Step 8: Select the required columns and order
output_columns = ['Product Title', 'Platforms', 'Number of platforms', 'Multihoming'] + [f'Platform No{i+1}' for i in range(max_platforms)]
df_output = df[output_columns]

# Save the output to a new Excel file
output_file_path = 'output/Processed_Final16may.xlsx'
df_output.to_excel(output_file_path, index=False)

print(f"Data processed and saved to {output_file_path}")
