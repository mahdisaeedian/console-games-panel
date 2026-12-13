import pandas as pd
import re
import random

# Load the dataset
file_path = "data/game_8_platform_analysed.csv"
df = pd.read_csv(file_path, low_memory=False)

# Define the platforms of interest
platforms_of_interest = [
    "PlayStation 5", "Xbox Series", "PlayStation 4",
    "Xbox One", "Nintendo WiiU",
    "Nintendo Wii", "PlayStation 3", "Xbox 360"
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
                date_value = match.group(1)
                # If the extracted value is only a year, generate a random date in that year
                if re.fullmatch(r"\d{4}", date_value):
                    random_month = random.randint(1, 12)
                    random_day = random.randint(1, 28)  # Keep it safe for all months
                    date_value = f"{random_month:02d}/{random_day:02d}/{date_value}"
                df.at[row.name, platform + ' Release Date'] = date_value

    # If 'Other Platforms' doesn't contain the platform, check 'Initial Platform'
    for platform in platforms_of_interest:
        if pd.isna(df.at[row.name, platform + ' Release Date']):
            if pd.notna(row['Initial Platform']) and platform in row['Initial Platform']:
                df.at[row.name, platform + ' Release Date'] = row['Initial Release Date']

# Apply the function to each row
df.apply(extract_release_dates, axis=1)

# Save the modified dataframe to a new CSV file
output_file_path = "output/8_Platforms_2006_2025_Dated.csv"
df.to_csv(output_file_path, index=False)

print("Processing complete. The updated file has been saved as 8_Platforms_2006_2025_Dated.csv")
