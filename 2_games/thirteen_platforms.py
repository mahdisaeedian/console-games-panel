import pandas as pd
import re

# Load the dataset
file_path = "data/13_Platforms_2006_2024.csv"
df = pd.read_csv(file_path, low_memory=False)

# Define the platforms of interest
platforms_of_interest = [
    "PlayStation 5", "Xbox Series", "Nintendo Switch", "PlayStation 4",
    "Xbox One", "Nintendo WiiU", "PlayStation Vita", "Nintendo 3DS",
    "Nintendo Wii", "PlayStation 3", "Xbox 360", "PSP", "Nintendo DS"
]

# Create new columns for each platform
for platform in platforms_of_interest:
    df[platform + ' Release Date'] = None


# Define a function to extract dates from the 'Other Platforms' column
def extract_release_dates(row):
    # Check 'Other Platforms' column first
    if pd.notna(row['Other Platforms']):
        for platform in platforms_of_interest:
            pattern = rf"{platform} \((.*?)\)"
            match = re.search(pattern, row['Other Platforms'])
            if match:
                df.at[row.name, platform + ' Release Date'] = match.group(1)

    # If 'Other Platforms' doesn't contain the platform, check 'Initial Platform'
    for platform in platforms_of_interest:
        if pd.isna(df.at[row.name, platform + ' Release Date']):
            if pd.notna(row['Initial Platform']) and platform in row['Initial Platform']:
                df.at[row.name, platform + ' Release Date'] = row['Corrected Release Format']

    # If both are empty, check 'Meta_Platforms'
    for platform in platforms_of_interest:
        if pd.isna(df.at[row.name, platform + ' Release Date']):
            if pd.notna(row['Meta_Platforms']) and platform in row['Meta_Platforms']:
                df.at[row.name, platform + ' Release Date'] = row['Meta_Initial Release Date']


# Apply the function to each row
df.apply(extract_release_dates, axis=1)

# Save the modified dataframe to a new CSV file
output_file_path = "output/13_Platforms_2006_2024_Dated.csv"
df.to_csv(output_file_path, index=False)

print("Processing complete. The updated file has been saved as 13_Platforms_2006_2024_Dated.csv")
