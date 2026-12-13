import pandas as pd

# Load your dataset with low_memory set to False to handle mixed data types
df = pd.read_csv('data/13_Platforms_2006_2024_Dated.csv', low_memory=False)

# List of platforms you are interested in
platforms_of_interest = [
    'PlayStation 5', 'Xbox Series', 'Nintendo Switch', 'PlayStation 4',
    'Xbox One', 'Nintendo WiiU', 'PlayStation Vita', 'Nintendo 3DS',
    'Nintendo Wii', 'PlayStation 3', 'Xbox 360', 'PSP', 'Nintendo DS'
]

# Platform release date columns corresponding to platforms of interest
platform_release_columns = [
    'PlayStation 5 Release Date', 'Xbox Series Release Date', 'Nintendo Switch Release Date',
    'PlayStation 4 Release Date', 'Xbox One Release Date', 'Nintendo WiiU Release Date',
    'PlayStation Vita Release Date', 'Nintendo 3DS Release Date', 'Nintendo Wii Release Date',
    'PlayStation 3 Release Date', 'Xbox 360 Release Date', 'PSP Release Date', 'Nintendo DS Release Date'
]

# Step 1: Check for null values in the platform release date columns
print("Non-null counts for each platform release date column:")
print(df[platform_release_columns].notnull().sum())
print("\n")

# Step 2: Verify the contents of the DATELOC column
print("Unique values in the DATELOC column:")
print(df['DATELOC'].value_counts())
print("\n")

# Step 3: Inspect a few rows where DATELOC is 'Column'
print("Sample rows where DATELOC is 'Column':")
print(df[df['DATELOC'] == 'Column'][platform_release_columns + ['Corrected Release Format']].head(10))
print("\n")

# Step 4: Function to generate rows for each platform with its specific release date
def generate_platform_specific_rows(row):
    platform_rows = []
    if row['DATELOC'] == 'Column':
        for platform, column_name in zip(platforms_of_interest, platform_release_columns):
            release_date = row[column_name]
            if pd.notnull(release_date):  # Only include platforms with a valid release date
                platform_row = row.copy()
                platform_row['Platform'] = platform
                platform_row['ReleaseDate'] = release_date
                platform_rows.append(platform_row)
    else:
        # If DATELOC is 'Initial', use the 'Corrected Release Format' as the release date for the 'Initial Platform'
        initial_platform_row = row.copy()
        initial_platform_row['Platform'] = row['Initial Platform']
        initial_platform_row['ReleaseDate'] = row['Corrected Release Format']
        platform_rows.append(initial_platform_row)
    return platform_rows

# Step 5: Apply the function to generate platform-specific rows
platform_specific_rows = df.apply(generate_platform_specific_rows, axis=1)

# Step 6: Check the results of the first few rows to ensure explosion is happening
for i, row_list in enumerate(platform_specific_rows):
    if len(row_list) > 1:  # Look for cases where explosion should happen
        print(f"Original row index {i} expanded into {len(row_list)} rows.")
        print(row_list)  # Show the expanded rows
        break

# Step 7: Flatten the list of lists into a DataFrame
df_exploded = pd.DataFrame([item for sublist in platform_specific_rows for item in sublist])

# Convert the ReleaseDate to a datetime format
df_exploded['ReleaseDate'] = pd.to_datetime(df_exploded['ReleaseDate'], errors='coerce')

# Create a Year-Month column for easier merging with monthly sales data
df_exploded['Year_Month'] = df_exploded['ReleaseDate'].dt.to_period('M')

# Step 8: Check the shape of the original and exploded dataframes
print(f"Original dataset shape: {df.shape}")
print(f"Exploded dataset shape: {df_exploded.shape}")

# Step 9: Save the cleaned dataset to a new CSV file if needed
df_exploded.to_csv('output/cleaned_dataset.csv', index=False)
