import pandas as pd

# Load the dataset
file_path = 'data/8_Platforms_2006_2025_Dated_with_Categories_only_8.csv'
df = pd.read_csv(file_path)

# (v1: multiplayer = 1.5, online = 3, multihome = 2)
# (v2: multiplayer = 1, online = 1, multihome = 1) simple positive
# (v3: multiplayer = 1, online = 1, multihome = -1) simple negative
# (v4: multiplayer = 1.5, online = 3, mutlihome = -1)

# Define weights
w1 = 1.5   # Weight for multiplayer
w2 = 3   # Weight for online
w3 = -1   # Weight for singlehome (note: in dataset 0=singlehome, 1=multihome)

# Calculate Sociability Index
# For platform exclusivity, we need to invert the value since in your data:
# 0 = singlehome (exclusive), which should have higher sociability value
# 1 = multihome, which should have lower sociability value
# 1- ListMultihome, Inverting the multihome value
df['Sociability_Index'] = (
    (df['MultiPlayer'] * w1) +
    (df['Online'] * w2) +
    ((df['MultiHome']) * w3)
)

# Display some sample results
print(f"Dataset shape: {df.shape}")
print("\nSample of calculated Sociability Index:")
print(df[['MultiPlayer', 'Online', 'MultiHome', 'Sociability_Index']].head(10))

# Calculate some statistics
print("\nSociability Index Statistics:")
print(df['Sociability_Index'].describe())

# Count games by sociability levels
print("\nCount of games by Sociability Index value:")
sociability_counts = df['Sociability_Index'].value_counts().sort_index()
print(sociability_counts)

# Save the updated dataset
output_file = 'output/9_Platforms_2006_2025_Dated_1_with_Sociability_positive_mutlihome_weighted.csv'
df.to_csv(output_file, index=False)
print(f"\nUpdated dataset saved to {output_file}")