import pandas as pd

def compare_values(dev, pub):
    if dev == pub:
        return 'same'
    elif dev != '' and pub != '' and len(dev) > 10 and len(pub) > 10 and dev[:10] == pub[:10]:
        return 'similar'
    else:
        return 'different'

# Step 1: Read the CSV file with encoding handling
file_path = 'data/Final16may.csv'
try:
    df = pd.read_csv(file_path, encoding='utf-8')
except UnicodeDecodeError:
    df = pd.read_csv(file_path, encoding='latin1')

# Check if the required columns exist
required_columns = ['Developer', 'Publisher']
if not all(column in df.columns for column in required_columns):
    print(f"Error: One or more required columns {required_columns} are missing from the CSV.")
    exit(1)

df = df[required_columns]

# Step 2: Handle NaN values by filling them with an empty string
df['Developer'] = df['Developer'].fillna('')
df['Publisher'] = df['Publisher'].fillna('')

# Step 3: Apply the comparison function
df['Condition'] = df.apply(lambda row: compare_values(row['Developer'], row['Publisher']), axis=1)

# Step 4: Select the required columns and order
output_columns = ['Developer', 'Publisher', 'Condition']
df_output = df[output_columns]

# Save the output to a new CSV file
output_file_path = 'output/Developer_Publisher_Comparison.csv'
df_output.to_csv(output_file_path, index=False)

print(f"Data processed and saved to {output_file_path}")
