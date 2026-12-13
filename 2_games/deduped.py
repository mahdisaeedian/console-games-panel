import pandas as pd
import re

# Load the dataset
df = pd.read_csv('data/MobyMetaMissingRecordsDoneToAdd.csv', low_memory=False)

# Fill missing values to avoid float/NaN issues
df['Initial Platform'] = df['Initial Platform'].fillna('')
df['Other Platforms'] = df['Other Platforms'].fillna('')

# Define platforms of interest
platforms_of_interest = [
    "PlayStation 5", "Xbox Series", "Nintendo Switch", "PlayStation 4",
    "Xbox One", "Nintendo WiiU", "PlayStation Vita", "Nintendo 3DS",
    "Nintendo Wii", "PlayStation 3", "Xbox 360", "PSP", "Nintendo DS"
]

# Function to extract platform names from "Other Platforms" (remove release dates)
def extract_platforms(other_platforms):
    platforms = re.sub(r'\s*\([^)]*\)', '', str(other_platforms))  # Remove everything in parentheses
    return platforms.split(', ') if platforms and platforms.lower() != 'nan' else []

# Function to remove duplicates in a comma-separated platform list (preserving order)
def remove_duplicates_from_cell(cell):
    seen = set()
    deduped = []
    for item in cell.split(', '):
        if item not in seen:
            seen.add(item)
            deduped.append(item)
    return ', '.join(deduped)

# Build "All Platforms" column
df['All Platforms'] = df.apply(
    lambda row: ', '.join([str(row['Initial Platform'])] + extract_platforms(row['Other Platforms'])).strip(', '),
    axis=1
)

# Deduplicate "All Platforms"
df['All Platforms'] = df['All Platforms'].apply(remove_duplicates_from_cell)

# Create "Interested Platforms" column
df['Interested Platforms'] = df['All Platforms'].apply(
    lambda platforms: ', '.join([p for p in platforms.split(', ') if p in platforms_of_interest])
)

# Save final result
df.to_csv('output/corrected_dataset_with_platforms_deduped_2.csv', index=False)

print("Completed! Cleaned dataset saved to 'corrected_dataset_with_platforms_deduped.csv'")
