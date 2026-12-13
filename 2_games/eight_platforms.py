import pandas as pd

# Step 1: Define the 8 non-handheld platforms
non_handheld_platforms = {
    "PlayStation 5", "Xbox Series", "PlayStation 4", "Xbox One",
    "Nintendo WiiU", "Nintendo Wii", "PlayStation 3", "Xbox 360"
}

# Step 2: Define a filter function
def filter_non_handheld(platforms_str):
    if pd.isna(platforms_str):
        return ''
    platforms = [p.strip() for p in platforms_str.split(',')]
    filtered = [p for p in platforms if p in non_handheld_platforms]
    return ', '.join(filtered)

# Step 3: Read the dataset
df = pd.read_csv("data/New_Game_Data_2025_Total_All.csv")

# Step 4: Apply the filtering
df["non-handheld Platforms"] = df["All Platforms"].apply(filter_non_handheld)

# Step 5: Save the result to a new file
df.to_csv("output/Game_Data_2025_Total_All_EightPlatformVersion.csv", index=False)
