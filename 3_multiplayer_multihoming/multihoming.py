import pandas as pd
import re

# Load dataset
df = pd.read_csv('data/9_Platforms_2006_2025_Dated_1_with_Sociability.csv', low_memory=False)

# Fill missing values
df['Initial Platform'] = df['Initial Platform'].fillna('')
df['Other Platforms'] = df['Other Platforms'].fillna('')

# Platforms of interest
platforms_of_interest = [#"Nintendo Switch",
    "PlayStation 5", "Xbox Series", "PlayStation 4",
    "Xbox One", "Nintendo WiiU", "Nintendo Wii", "PlayStation 3", "Xbox 360"
]

# Function to clean "Other Platforms"
def extract_platforms(other_platforms):
    platforms = re.sub(r'\s*\([^)]*\)', '', str(other_platforms))
    return platforms.split(', ') if platforms and platforms.lower() != 'nan' else []

# Function to remove duplicates while keeping order
def remove_duplicates_from_cell(cell):
    seen = set()
    deduped = []
    for item in cell.split(', '):
        if item not in seen:
            seen.add(item)
            deduped.append(item)
    return ', '.join(deduped)

# Create "All Platforms"
df['All Platforms'] = df.apply(
    lambda row: ', '.join([str(row['Initial Platform'])] + extract_platforms(row['Other Platforms'])).strip(', '),
    axis=1
)
df['All Platforms'] = df['All Platforms'].apply(remove_duplicates_from_cell)

# Create "Interested Platforms"
df['Interested Platforms'] = df['All Platforms'].apply(
    lambda platforms: ', '.join([p for p in platforms.split(', ') if p in platforms_of_interest])
)

# Simplified Multihoming Analysis based only on Interested Platforms
def analyze_multihoming(interested_p):
    int_platforms = [p for p in interested_p.split(', ') if p]

    return {
        'List Single': int(len(int_platforms) == 1),
        'List Multihome': int(len(int_platforms) > 1)
    }

# Apply and expand results
analysis_results = df['Interested Platforms'].apply(analyze_multihoming)
analysis_df = pd.DataFrame(analysis_results.tolist())

# Merge with main DataFrame
df = pd.concat([df, analysis_df], axis=1)

# Save result
df.to_csv('output/game_8_platform_multihoming_analysis_5.csv', index=False)

print("Multihoming analysis completed and saved to 'game_platform_multihoming_analysis_5.csv'")
