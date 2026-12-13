import pandas as pd

# Function to clean and remove duplicates, and handle blank/empty cells
def clean_multi_columns(multi_str):
    if isinstance(multi_str, str):
        # Split by commas, strip spaces, and remove empty strings
        multi_list = [x.strip() for x in multi_str.split(',') if x.strip()]
        # Remove duplicates by converting to a set, then back to a list
        cleaned_list = list(set(multi_list))
        return ', '.join(cleaned_list)
    return ''

# Function to create indicator columns
def create_indicator_columns(row):
    return {
        'Single_Player': 1 if 'Single_Player' in row else 0,
        'Couple_Player': 1 if 'Couple_Player' in row else 0,
        'Multi_Player': 1 if 'Multi_Player' in row else 0
    }

# Read the CSV file
file_path = 'data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv'  # Update with your actual file path
df = pd.read_csv(file_path, encoding='utf-8', dtype=str)

# Clean the OnlineMulti and MultiSupport columns and combine them
df['CleanedMulti'] = df[['OnlineMulti', 'MultiSupport']].apply(lambda x: ', '.join(x.dropna()), axis=1)
df['CleanedMulti'] = df['CleanedMulti'].apply(clean_multi_columns)

# Create the indicator columns based on the CleanedMulti column
indicator_df = df['CleanedMulti'].apply(create_indicator_columns).apply(pd.Series)

# Concatenate the indicator columns back to the original DataFrame
df = pd.concat([df, indicator_df], axis=1)

# Count the occurrence of each value in CleanedMulti, excluding empty cells
multi_occurrences = df['CleanedMulti'].str.split(', ').explode().value_counts()
multi_occurrences = multi_occurrences[multi_occurrences.index != '']

# Save the processed DataFrame to a new CSV file
output_file_path = 'output/flaggedmulticlean.csv'  # Update with your actual file path
df.to_csv(output_file_path, index=False)

# Save the occurrences DataFrame to a new CSV file
occurrences_file_path = 'data/occurrences_multiclean.csv'  # Update with your actual file path
multi_occurrences.to_csv(occurrences_file_path, header=['Occurrences'])

print(f"Data processed and saved to {output_file_path}")
print(f"Occurrences saved to {occurrences_file_path}")
