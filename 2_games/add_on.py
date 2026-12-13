import pandas as pd
import numpy as np

# Load your CSV file
df = pd.read_csv('data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv')

# Function to check for 'Add-on' and handle empty cases
def check_addon(value):
    if pd.isna(value) or value.strip() == '':
        return np.nan
    return 1 if 'Add-on' in value.split(', ') else 0

# Apply the function to the 'New Genres' column and create 'AddOn_Present' column
df['AddOn_Present'] = df['New Genres'].apply(check_addon)

# Save the updated dataframe to a new CSV file
df.to_csv('output/your_dataset_with_addon_column.csv', index=False)

# Optionally, display the first few rows to verify
print(df.head())
