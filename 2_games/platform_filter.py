import pandas as pd
import re

# Load the dataset
df = pd.read_csv('data/13_Platforms_2006_2025_Dated_7.csv', low_memory=False)

# Fill missing values with empty strings to avoid float/NaN errors
df['Initial Platform'] = df['Initial Platform'].fillna('')
df['Other Platforms'] = df['Other Platforms'].fillna('')

# List of platforms of interest
platforms_of_interest = [
    "PlayStation 5", "Xbox Series", "Nintendo Switch", "PlayStation 4",
    "Xbox One", "Nintendo WiiU", "Nintendo Wii", "PlayStation 3", "Xbox 360"
]

# Function to extract platform names from "Other Platforms" (removes dates in parentheses)
def extract_platforms(other_platforms):
    platforms = re.sub(r'\s*\([^)]*\)', '', str(other_platforms))  # Remove text in parentheses
    return platforms.split(', ') if platforms and platforms.lower() != 'nan' else []

# Create "All Platforms" column
df['All Platforms'] = df.apply(
    lambda row: ', '.join([str(row['Initial Platform'])] + extract_platforms(row['Other Platforms'])).strip(', '),
    axis=1
)

# Create "Interested Platforms" column by filtering platforms of interest
df['Interested Platforms'] = df['All Platforms'].apply(
    lambda platforms: ', '.join([p for p in platforms.split(', ') if p in platforms_of_interest])
)

# Save the updated DataFrame
df.to_csv('output/13_Platforms_2006_2025_Dated_8.csv', index=False)

print("✅ Platform extraction completed and saved to 'corrected_dataset_with_platforms.csv'")
