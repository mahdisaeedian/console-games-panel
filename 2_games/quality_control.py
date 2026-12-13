import pandas as pd

# Load the dataset
file_path = 'data/8_Platforms_2006_2025_Dated_with_Categories_only_8.csv'
df = pd.read_csv(file_path)

# Create the Quality_Index: from AverageScore, fallback to 6.86
df['Quality_Index'] = df['Average Score'].fillna(6.86)

# Create the rank_Index: 1 if Rank is not null, else 0
df['rank_Index'] = df['Rank'].notna().astype(int)

# Create Quality_Rank_Boosted:
# if rank_Index == 1 -> Quality_Index * 10
# else -> Quality_Index * 1
df['Quality_Rank_Boosted'] = df['Quality_Index'] * df['rank_Index'].apply(lambda x: 10 if x == 1 else 1)

# Output data preview
print(f"Dataset shape: {df.shape}")
print("\nSample of calculated Quality Index:")
print(df[['rank_Index', 'Quality_Index', 'Quality_Rank_Boosted']].head(50))

# Count games by Quality_Index values
print("\nCount of games by Quality Index value:")
Quality_counts = df['Quality_Index'].value_counts().sort_index()
print(Quality_counts)

# Save the updated dataset
output_file = 'output/8_Platforms_2006_2025_Dated_with_Quality.csv'
df.to_csv(output_file, index=False)
print(f"\nUpdated dataset saved to {output_file}")
