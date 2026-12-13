import pandas as pd
import itertools
import os

def classify_games(df):
    # Define the abbreviations
    home_abbr = {'SingleHome': 'SH.', 'MultiHome': 'MH.'}
    player_abbr = {'SingleTotal': 'SP.', 'CoupleTotal': 'CP.', 'MultiTotal': 'MP.', 'NotSingleTotal': 'NSP.'}
    online_abbr = {'Offline': 'OF', 'Online': 'ON'}

    # Generate all possible combinations
    combinations = list(itertools.product(home_abbr.items(), player_abbr.items(), online_abbr.items()))

    # Create new columns for each combination
    for combo in combinations:
        column_name = ''.join([item[1] for item in combo])
        df[column_name] = ((df[combo[0][0]] == 1) &
                           (df[combo[1][0]] == 1) &
                           (df[combo[2][0]] == 1)).astype(int)

    return df

# Set the file path
file_path = "data/Small_19Oct.xlsx"

# Load the dataset
df = pd.read_excel(file_path, engine='openpyxl')

# Fill null values with 0
columns_to_fill = ['SingleHome', 'MultiHome', 'SingleTotal', 'CoupleTotal', 'MultiTotal', 'NotSingleTotal', 'Offline', 'Online']
df[columns_to_fill] = df[columns_to_fill].fillna(0)

# Apply the classification
df = classify_games(df)

# Save the updated dataset
output_path = "output/Small_19Oct_classified.xlsx"
df.to_excel(output_path, index=False, engine='openpyxl')

print(f"Classification complete. Updated dataset saved to {output_path}")