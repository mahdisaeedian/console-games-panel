import pandas as pd
import numpy as np
from datetime import datetime

# Assuming your data is in a CSV file called 'games_data.csv'
df = pd.read_csv('data/8_nonhandheld_by_month_and_lifetime_attributes_2006_2025.csv')

# Define the platforms we're interested in
platforms = [
    "PlayStation 5", "Xbox Series", "PlayStation 4",
    "Xbox One", "Nintendo WiiU", "Nintendo Wii", "PlayStation 3", "Xbox 360"
]

# The column names are already in your dataset
release_date_columns = [
    "PlayStation 5 Release Date", "Xbox Series Release Date",
    "PlayStation 4 Release Date", "Xbox One Release Date", "Nintendo WiiU Release Date",
    "Nintendo Wii Release Date", "PlayStation 3 Release Date", "Xbox 360 Release Date"
]

# Define binary attribute columns (0-1 values)
binary_attributes = ['Online',	'Offline',
                     'SinglePlayer',	'MultiPlayer',
                     'SingleHome',	'MultiHome',
                     "SP_Of_SH",	"MP_Of_SH",	"SP_On_SH",
                     "MP_On_SH",	"SP_Of_MH",	"MP_Of_MH",
                     "SP_On_MH",	"MP_On_MH", 'rank_Index']


# Define non-binary attribute columns (numerical values to be summed)
nonbinary_attributes = ['Sociability_Index_v1',	'Sociability_Index_v2',	'Sociability_Index_v3',
                        'Sociability_Index_v4', 'Quality_Index', 'Quality_Rank_Boosted']

# Create a dictionary to map full platform names to abbreviated versions
platform_abbreviations = {
    "PlayStation 5": "PS5",
    "Xbox Series": "XS",
    "Nintendo Switch": "NS",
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
    df[col_name] = pd.to_datetime(df[col_name], errors='coerce')

    # Create a copy to avoid SettingWithCopyWarning
    platform_df = df.dropna(subset=[col_name]).copy()

    if not platform_df.empty:
        # Create a base dataframe with year, month and total games count
        year_month_df = platform_df[[col_name]].copy()
        year_month_df['Year'] = platform_df[col_name].dt.year
        year_month_df['Month'] = platform_df[col_name].dt.month

        counts = year_month_df.groupby(['Year', 'Month']).size().reset_index(name='Total_Games')

        # Process binary attributes (0-1 values)
        for attr in binary_attributes:
            if attr in platform_df.columns:
                attr_mask = platform_df[attr] == 1
                if attr_mask.any():
                    attr_df = platform_df[attr_mask].copy()
                    attr_df['Year'] = attr_df[col_name].dt.year
                    attr_df['Month'] = attr_df[col_name].dt.month
                    attr_counts = attr_df.groupby(['Year', 'Month']).size().reset_index(name=f'{attr}')
                    counts = pd.merge(counts, attr_counts, on=['Year', 'Month'], how='left')
                else:
                    counts[f'{attr}'] = 0
            else:
                counts[f'{attr}'] = 0

        # Process non-binary attributes (sum values)
        for attr in nonbinary_attributes:
            if attr in platform_df.columns:
                # Add year and month columns to the dataframe
                platform_df['Year'] = platform_df[col_name].dt.year
                platform_df['Month'] = platform_df[col_name].dt.month

                # Group by year and month, and sum the attribute values
                attr_sums = platform_df.groupby(['Year', 'Month'])[attr].sum().reset_index()

                # Merge with the counts dataframe
                counts = pd.merge(counts, attr_sums, on=['Year', 'Month'], how='left')
            else:
                counts[f'{attr}'] = 0

        counts = counts.fillna(0)
        counts['Console'] = platform_abbreviations[platform]

        first_cols = ['Console', 'Year', 'Month', 'Total_Games']
        other_cols = [col for col in counts.columns if col not in first_cols]
        counts = counts[first_cols + other_cols]

        # Lifetime score calculation for games count and binary attributes
        counts['Lifetime_Total'] = counts.groupby(['Console'])['Total_Games'].cumsum()

        for attr in binary_attributes:
            if attr in counts.columns:
                counts[f'Lifetime_{attr}'] = counts.groupby(['Console'])[attr].cumsum()

        # Lifetime calculation for non-binary attributes (accumulation)
        for attr in nonbinary_attributes:
            if attr in counts.columns:
                counts[f'Lifetime_{attr}'] = counts.groupby(['Console'])[attr].cumsum()

        results.append(counts)

if results:
    final_df = pd.concat(results, ignore_index=True).sort_values(['Console', 'Year', 'Month'])
    final_df['Year'] = final_df['Year'].astype(int)
    final_df['Month'] = final_df['Month'].astype(int)

    # Convert appropriate columns to integers
    count_cols = ['Total_Games'] + binary_attributes
    for col in count_cols:
        if col in final_df.columns:
            final_df[col] = final_df[col].astype(int)

    # For binary attribute lifetime columns
    lifetime_binary_cols = [f'Lifetime_{attr}' for attr in binary_attributes]
    for col in lifetime_binary_cols:
        if col in final_df.columns:
            final_df[col] = final_df[col].astype(int)

    # For non-binary attributes, check if they can be converted to int
    # without using float.is_integer() which caused the error
    for attr in nonbinary_attributes:
        for col in [attr, f'Lifetime_{attr}']:
            if col in final_df.columns:
                # Check if the column contains only whole numbers
                if (final_df[col] % 1 == 0).all():
                    final_df[col] = final_df[col].astype(int)

    print(final_df)
    final_df.to_csv('output/8_nonhandheld_by_month_and_lifetime_attributes.csv', index=False)
    print("Results saved to '8_nonhandheld_by_month_and_lifetime_attributes.csv'")
else:
    print("No valid release dates found in the dataset.")