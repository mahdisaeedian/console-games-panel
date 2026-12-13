import pandas as pd
import re

# Function to clean individual platform names
def clean_platform(platform_str):
    if isinstance(platform_str, str):  # Check if the value is a string
        # Remove all parentheses and their contents using regex
        cleaned_platforms = re.sub(r'\s*\([^)]*\)', '', platform_str)
        return cleaned_platforms.strip()  # Remove any leading or trailing whitespace
    return platform_str  # Return the original value if it's not a string

# Read the CSV file with encoding handling and specify dtype to avoid DtypeWarning
file_path = 'data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv'
try:
    df = pd.read_csv(file_path, encoding='utf-8', dtype=str)
except UnicodeDecodeError:
    df = pd.read_csv(file_path, encoding='latin1', dtype=str)

# Check if the required columns exist
if 'New Platforms' not in df.columns:
    print("Error: The 'New Platforms' column is missing from the CSV.")
    exit(1)

# Clean the New Platforms column
df['Cleaned New Platforms'] = df['New Platforms'].apply(clean_platform)

# List of platforms to check with exact word boundaries
platforms_to_check = [
    r'\bPlayStation 5\b', r'\bXbox Series\b', r'\bNintendo Switch\b', r'\bPlayStation 4\b', r'\bXbox One\b',
    r'\bNintendo WiiU\b', r'\bPlayStation Vita\b', r'\bNintendo 3DS\b', r'\bNintendo Wii\b',
    r'\bPlayStation 3\b', r'\bXbox 360\b', r'\bPSP\b', r'\bNintendo DS\b'
]

# Initialize new columns with 0
platform_columns = [re.sub(r'\\b', '', platform) for platform in platforms_to_check]  # Remove word boundaries for column names
for platform in platform_columns:
    df[platform] = 0
df['OtherPlatforms'] = 0

# Function to update platform columns based on the presence of specific platforms
def update_platform_columns(platforms_str, idx):
    if isinstance(platforms_str, str):
        found_other = False
        for i, platform in enumerate(platforms_to_check):
            if re.search(platform, platforms_str):
                df.at[idx, platform_columns[i]] = 1

        # Check for platforms not in the list
        for platform in platforms_str.split(','):
            platform = platform.strip()
            if platform and not any(re.search(p, platform) for p in platforms_to_check):
                found_other = True

        # If any platform not in the list is found, set OtherPlatforms to 1
        if found_other:
            df.at[idx, 'OtherPlatforms'] = 1

# Iterate over the DataFrame and update platform columns
for idx, row in df.iterrows():
    update_platform_columns(row['Cleaned New Platforms'], idx)

# Save the updated DataFrame to a new CSV file
output_file_path = 'output/Processed_Platforms_With_Flags_5.csv'
df.to_csv(output_file_path, index=False)

print(f"Data processed and saved to {output_file_path}")
