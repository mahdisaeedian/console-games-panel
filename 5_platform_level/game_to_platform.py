import pandas as pd
import numpy as np
from datetime import datetime

# Assuming your data is in a CSV file called 'games_data.csv'
# If your file has a different name or format, adjust the following line accordingly
df = pd.read_csv('data/8_Platforms_2006_2025_Dated_with_Categories_only_8.csv')
print(df.head())
# Define the platforms we're interested in
platforms = [
    "PlayStation 5", "Xbox Series", "PlayStation 4",
    "Xbox One", "Nintendo WiiU",
    "Nintendo Wii", "PlayStation 3", "Xbox 360"
]
# The column names are already in your dataset, so we'll use them directly
release_date_columns = [
    "PlayStation 5 Release Date", "Xbox Series Release Date",
    "PlayStation 4 Release Date", "Xbox One Release Date", "Nintendo WiiU Release Date",
    "Nintendo Wii Release Date",
    "PlayStation 3 Release Date", "Xbox 360 Release Date"
]

# Create a dictionary to map full platform names to abbreviated versions
platform_abbreviations = {
    "PlayStation 5": "PS5",
    "Xbox Series": "XS",
    "PlayStation 4": "PS4",
    "Xbox One": "XOne",
    "Nintendo WiiU": "WiiU",
    "Nintendo Wii": "Wii",
    "PlayStation 3": "PS3",
    "Xbox 360": "X360",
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

        # Group by year and month, then count
        counts = temp_df.groupby(['Year', 'Month']).size().reset_index(name='Count')

        # Add platform column
        counts['Console'] = platform_abbreviations[platform]

        # Rearrange columns to match desired output
        counts = counts[['Console', 'Year', 'Month', 'Count']]

        # Append to results
        results.append(counts)

# Combine all results
if results:
    final_df = pd.concat(results, ignore_index=True)

    # Sort by Console, Year, Month
    final_df = final_df.sort_values(['Console', 'Year', 'Month'])

    # Convert Year and Month to integers if they're not already
    final_df['Year'] = final_df['Year'].astype(int)
    final_df['Month'] = final_df['Month'].astype(int)

    # Print the result
    print(final_df)

    # Optionally save to a CSV file
    final_df.to_csv('output/8_platforms_games_released_by_month.csv', index=False)

    print("Results saved to 'games_released_by_month.csv'")
else:
    print("No valid release dates found in the dataset.")