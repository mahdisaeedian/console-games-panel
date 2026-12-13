import pandas as pd

# Load the dataset
file_path = 'data/Only_8_Platforms_2006_2025_Dated.csv'
df = pd.read_csv(file_path)

# Create the 8 categories based on the three binary features:
# 1. Player Type: SinglePlayer (0) vs MultiPlayer (1)
# 2. Connectivity: Offline (0) vs Online (1)
# 3. Home Type: SingleHome (0) vs MultiHome (1)

# Create category columns (all initialized to 0)
df['SP_Of_SH'] = 0  # SinglePlayer & Offline & SingleHome
df['MP_Of_SH'] = 0  # MultiPlayer & Offline & SingleHome
df['SP_On_SH'] = 0  # SinglePlayer & Online & SingleHome
df['MP_On_SH'] = 0  # MultiPlayer & Online & SingleHome
df['SP_Of_MH'] = 0  # SinglePlayer & Offline & MultiHome
df['MP_Of_MH'] = 0  # MultiPlayer & Offline & MultiHome
df['SP_On_MH'] = 0  # SinglePlayer & Online & MultiHome
df['MP_On_MH'] = 0  # MultiPlayer & Online & MultiHome


# Set the appropriate category for each game
#SP_OF_SH
df.loc[(df['SinglePlayer'] == 1) & (df['Offline'] == 1) & (df['SingleHome'] == 1), 'SP_Of_SH'] = 1

#MP_OF_SH
df.loc[(df['MultiPlayer'] == 1) & (df['Offline'] == 1) & (df['SingleHome'] == 1), 'MP_Of_SH'] = 1

#SP_ON_SH
df.loc[(df['SinglePlayer'] == 1) & (df['Online'] == 1) & (df['SingleHome'] == 1), 'SP_On_SH'] = 1

#MP_ON_SH
df.loc[(df['MultiPlayer'] == 1) & (df['Online'] == 1) & (df['SingleHome'] == 1), 'MP_On_SH'] = 1

#SP_OF_MH
df.loc[(df['SinglePlayer'] == 1) & (df['Offline'] == 1) & (df['MultiHome'] == 1), 'SP_Of_MH'] = 1

#MP_OF_MH
df.loc[(df['MultiPlayer'] == 1) & (df['Offline'] == 1) & (df['MultiHome'] == 1), 'MP_Of_MH'] = 1

#SP_ON_MH
df.loc[(df['SinglePlayer'] == 1) & (df['Online'] == 1) & (df['MultiHome'] == 1), 'SP_On_MH'] = 1

#MP_ON_MH
df.loc[(df['MultiPlayer'] == 1) & (df['Online'] == 1) & (df['MultiHome'] == 1), 'MP_On_MH'] = 1

# Display some sample results to verify categorization
print(f"Dataset shape: {df.shape}")
print("\nSample of categorized games:")
category_columns = ['SP_Of_SH', 'MP_Of_SH', 'SP_On_SH', 'MP_On_SH',
                    'SP_Of_MH', 'MP_Of_MH', 'SP_On_MH', 'MP_On_MH']
display_columns = ['MultiPlayer', 'Online', 'MultiHome'] + category_columns
print(df[display_columns].head(10))

# Count games by category
print("\nDistribution of games by category:")
for category in category_columns:
    count = df[category].sum()
    percentage = (count / len(df)) * 100
    print(f"{category}: {count} games ({percentage:.2f}%)")

# Verify that each game falls into exactly one category
df['total_categories'] = df[category_columns].sum(axis=1)
uncategorized = (df['total_categories'] == 0).sum()
multi_categorized = (df['total_categories'] > 1).sum()

print(f"\nUncategorized games: {uncategorized}")
print(f"Games in multiple categories: {multi_categorized}")

# Save the updated dataset
output_file = 'output/8_Platforms_2006_2025_Dated_with_Categories_only_8.csv'
df.to_csv(output_file, index=False)
print(f"\nUpdated dataset saved to {output_file}")