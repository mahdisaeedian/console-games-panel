import pandas as pd
import numpy as np
from datetime import datetime

# Assuming your data is in a CSV file called 'games_data.csv'
df = pd.read_csv('data/13_Platforms_2006_2025_Dated.csv')

# Define the platforms we're interested in
platforms = [
    "PlayStation 5", "Xbox Series", "Nintendo Switch", "PlayStation 4",
    "Xbox One", "Nintendo WiiU", "PlayStation Vita", "Nintendo 3DS",
    "Nintendo Wii", "PlayStation 3", "Xbox 360", "PSP", "Nintendo DS"
]

# The column names are already in your dataset
release_date_columns = [
    "PlayStation 5 Release Date", "Xbox Series Release Date", "Nintendo Switch Release Date",
    "PlayStation 4 Release Date", "Xbox One Release Date", "Nintendo WiiU Release Date",
    "PlayStation Vita Release Date", "Nintendo 3DS Release Date", "Nintendo Wii Release Date",
    "PlayStation 3 Release Date", "Xbox 360 Release Date", "PSP Release Date",
    "Nintendo DS Release Date"
]

# Define binary attribute columns (0-1 values)
binary_attributes = [
    "Add-on", "Game","Complete Single Home", "List Single", "Totally Multihome",
    "List Multihome", "Online Mode", "Offline Mode", "Is Multiplayer", "Single (Num)",
    " Multi (Num)",	'Online (Num)',	"Total Online",	"Total Multi"
]

# Create a dictionary to map full platform names to abbreviated versions
platform_abbreviations = {
    "PlayStation 5": "PS5",
    "Xbox Series": "XS",
    "Nintendo Switch": "NS",
    "PlayStation 4": "PS4",
    "Xbox One": "XOne",
    "Nintendo WiiU": "WiiU",
    "PlayStation Vita": "PSV",
    "Nintendo 3DS": "3DS",
    "Nintendo Wii": "Wii",
    "PlayStation 3": "PS3",
    "Xbox 360": "X360",
    "PSP": "PSP",
    "Nintendo DS": "DS"
}

# Create an empty list to store our results
results = []

# Process each platform
for i, platform in enumerate(platforms):
    col_name = release_date_columns[i]

    # Convert date strings to datetime objects
    df[col_name] = pd.to_datetime(df[col_name], errors='coerce')

    # Drop rows where this platform doesn't have a release date
    platform_df = df.dropna(subset=[col_name])

    if not platform_df.empty:
        # Create a temporary dataframe with year and month columns
        temp_df = pd.DataFrame({
            'Year': platform_df[col_name].dt.year,
            'Month': platform_df[col_name].dt.month
        })

        # Group by year and month, then count total games
        counts = temp_df.groupby(['Year', 'Month']).size().reset_index(name='Total_Games')

        # Now count games with each attribute
        for attr in binary_attributes:
            if attr in platform_df.columns:
                # Create a mask for games with this attribute
                attr_mask = platform_df[attr] == 1

                # Create temp df with only games having this attribute
                attr_temp_df = pd.DataFrame({
                    'Year': platform_df[attr_mask][col_name].dt.year,
                    'Month': platform_df[attr_mask][col_name].dt.month
                })

                # If there are games with this attribute
                if not attr_temp_df.empty:
                    # Count games by year and month
                    attr_counts = attr_temp_df.groupby(['Year', 'Month']).size().reset_index(name=f'{attr}')

                    # Merge with main counts
                    counts = pd.merge(counts, attr_counts, on=['Year', 'Month'], how='left')
                else:
                    # If no games have this attribute, add a column of zeros
                    counts[f'{attr}'] = 0
            else:
                print(f"Warning: Attribute {attr} not found in dataset")
                counts[f'{attr}'] = 0

        # Fill NaN values with 0 (for year/month combinations where no games have a particular attribute)
        counts = counts.fillna(0)

        # Add platform column
        counts['Console'] = platform_abbreviations[platform]

        # Rearrange columns to put Console, Year, Month first
        first_cols = ['Console', 'Year', 'Month', 'Total_Games']
        other_cols = [col for col in counts.columns if col not in first_cols]
        counts = counts[first_cols + other_cols]

        # Append to results
        results.append(counts)

# Combine all results
if results:
    final_df = pd.concat(results, ignore_index=True)

    # Sort by Console, Year, Month
    final_df = final_df.sort_values(['Console', 'Year', 'Month'])

    # Convert Year and Month to integers
    final_df['Year'] = final_df['Year'].astype(int)
    final_df['Month'] = final_df['Month'].astype(int)

    # Convert count columns to integers
    count_cols = ['Total_Games'] + binary_attributes
    for col in count_cols:
        if col in final_df.columns:
            final_df[col] = final_df[col].astype(int)

    # Print the result
    print(final_df)

    # Save to a CSV file
    final_df.to_csv('output/games_by_month_with_attributes.csv', index=False)

    print("Results saved to 'games_by_month_with_attributes.csv'")
else:
    print("No valid release dates found in the dataset.")