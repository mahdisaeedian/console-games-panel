import pandas as pd
import re
from collections import Counter

# Function to clean individual platform names
def clean_platform(platform_str):
    if isinstance(platform_str, str):  # Check if the value is a string
        # Remove all parentheses and their contents using regex
        cleaned_platforms = re.sub(r'\s*\([^)]*\)', '', platform_str)
        return cleaned_platforms.strip()  # Remove any leading or trailing whitespace
    return platform_str  # Return the original value if it's not a string

# Function to process platforms
def process_platforms(platforms_list):
    platform_count = {}
    new_platforms = []
    duplicated_platforms = []

    for platform in platforms_list:
        if platform in platform_count:
            platform_count[platform] += 1
            duplicated_platforms.append(platform)
        else:
            platform_count[platform] = 1
            new_platforms.append(platform)

    return new_platforms, duplicated_platforms

# Read the CSV file with encoding handling and specify dtype to avoid DtypeWarning
file_path = 'data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv'
try:
    df = pd.read_csv(file_path, encoding='utf-8', dtype=str)
except UnicodeDecodeError:
    df = pd.read_csv(file_path, encoding='latin1', dtype=str)

# Print column names for debugging
print("Columns in the CSV file:", df.columns.tolist())

# Check if the required columns exist
required_columns = ['Allplatforms', 'Meta_Platforms', 'Initial Platform']
if not all(column in df.columns for column in required_columns):
    missing_columns = [column for column in required_columns if column not in df.columns]
    print(f"Error: The following required columns are missing from the CSV: {missing_columns}")
    exit(1)

# Extract the relevant columns
df = df[required_columns]

# Handle NaN values in platform columns by filling them with an empty string
df['Allplatforms'] = df['Allplatforms'].fillna('')
df['Meta_Platforms'] = df['Meta_Platforms'].fillna('')
df['Initial Platform'] = df['Initial Platform'].fillna('')

# Clean and process platforms
df['Cleaned Allplatforms'] = df['Allplatforms'].apply(clean_platform)
df['Cleaned Meta Platforms'] = df['Meta_Platforms'].apply(clean_platform)
df['Cleaned Initial Platform'] = df['Initial Platform'].apply(clean_platform)

# Combine and process platforms
df['Total Platforms'] = df['Cleaned Allplatforms'] + ', ' + df['Cleaned Meta Platforms'] + ', ' + df['Cleaned Initial Platform']
df['Total Platforms'] = df['Total Platforms'].replace(r'\s*,\s*', ', ', regex=True).str.strip()

# Split the total platforms into lists for processing
df['Total Platforms List'] = df['Total Platforms'].str.split(',').apply(
    lambda x: [platform.strip() for platform in x if platform.strip()])

# Process platforms
df['New Platforms'], df['Duplicated Platforms'] = zip(*df['Total Platforms List'].apply(process_platforms))

# Count the number of platforms
df['Number of All Platforms'] = df['Total Platforms List'].apply(len)
df['Number of New Platforms'] = df['New Platforms'].apply(len)

# Convert list columns to strings without square brackets
df['Total Platforms'] = df['Total Platforms List'].apply(lambda x: ', '.join(x))
df['New Platforms'] = df['New Platforms'].apply(lambda x: ', '.join(x))
df['Duplicated Platforms'] = df['Duplicated Platforms'].apply(lambda x: ', '.join(x))

# Create separate columns for each platform (up to 20 platforms)
max_platforms = 20
for i in range(max_platforms):
    df[f'Platform No{i + 1}'] = df['Total Platforms List'].apply(lambda x: x[i] if i < len(x) else '')

# Select the required columns and order
output_columns = ['Cleaned Allplatforms', 'Cleaned Meta Platforms', 'Cleaned Initial Platform', 'Total Platforms', 'Number of All Platforms', 'New Platforms', 'Number of New Platforms', 'Duplicated Platforms'] + [f'Platform No{i + 1}' for i in range(max_platforms)]
df_output = df[output_columns]

# Save the processed data to a new CSV file
output_file_path = 'output/Processed_Platforms.csv'
df_output.to_csv(output_file_path, index=False)

print(f"Data processed and saved to {output_file_path}")

# Count the occurrences of each platform in the New Platforms column, ignoring empty cells
all_platforms = df['New Platforms'].str.split(', ').explode()
all_platforms = all_platforms[all_platforms != '']  # Filter out empty cells
platform_counts = Counter(all_platforms)

# Create a DataFrame from the platform counts
platform_counts_df = pd.DataFrame(platform_counts.items(), columns=['Platform', 'Occurrences'])
platform_counts_file_path = 'data/Platform_Occurrences.csv'
platform_counts_df.to_csv(platform_counts_file_path, index=False)

print(f"Platform occurrences saved to {platform_counts_file_path}")
