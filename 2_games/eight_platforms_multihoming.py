import pandas as pd

# Step 1: Load the dataset
df = pd.read_csv('data/Game_Data_2025_Total_All_EightPlatformVersion.csv', low_memory=False)

# Helper: Count the number of valid platforms
def count_platforms(platform_str):
    if pd.isna(platform_str) or not platform_str.strip():
        return 0
    return len([p for p in platform_str.split(',') if p.strip()])

# Step 2: Apply platform counting and generate boolean indicators
df['Complete SingleHome'] = df['All Platforms'].apply(lambda x: int(count_platforms(x) == 1))
df['Trend SingleHome'] = df['Interested Platforms'].apply(lambda x: int(count_platforms(x) == 1))
df['List SingleHome'] = df['non-handheld Platforms'].apply(lambda x: int(count_platforms(x) == 1))

df['Complete MultiHome'] = df['All Platforms'].apply(lambda x: int(count_platforms(x) > 1))
df['Trend MultiHome'] = df['Interested Platforms'].apply(lambda x: int(count_platforms(x) > 1))
df['List MultiHome'] = df['non-handheld Platforms'].apply(lambda x: int(count_platforms(x) > 1))

# Step 3: Save the results
df.to_csv('output/game_8_platform_multihoming_analysis_1.csv', index=False)

print("Analysis complete! Saved to 'game_8_platform_multihoming_analysis_1.csv'")
