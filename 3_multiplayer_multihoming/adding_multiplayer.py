import pandas as pd
import logging
import os

# Set up logging
logging.basicConfig(filename='merge_datasets.log', level=logging.INFO, format='%(asctime)s:%(levelname)s:%(message)s')

# Specify the encoding to be used while reading the CSV files
encoding = 'latin1'

# File paths
large_dataset_path = 'data/Final13JunClean1AugUpdate.csv'
small_dataset_path = 'data/multiplayerwithoutduplicates.csv'

# Function to check if file exists
def check_file_exists(file_path):
    if not os.path.exists(file_path):
        logging.error(f"File not found: {file_path}")
        raise FileNotFoundError(f"File not found: {file_path}")

# Check if files exist
check_file_exists(large_dataset_path)
check_file_exists(small_dataset_path)

logging.info('Loading datasets')
large_dataset = pd.read_csv(large_dataset_path, encoding=encoding, low_memory=False)
small_dataset = pd.read_csv(small_dataset_path, encoding=encoding, low_memory=False)

# Strip any leading or trailing spaces from the column names
large_dataset.columns = large_dataset.columns.str.strip()
small_dataset.columns = small_dataset.columns.str.strip()

# Print column names for debugging
print("Large dataset columns:", large_dataset.columns)
print("Small dataset columns:", small_dataset.columns)

# Ensure that both datasets have the required columns
assert 'Number' in large_dataset.columns, "Large dataset must have a column named 'Number'"
assert 'Number' in small_dataset.columns, "Small dataset must have a column named 'Number'"

# Initialize counters
same_titles_count = 0
different_titles_count = 0

# Iterate over each row in the large dataset
for index, row in large_dataset.iterrows():
    # Find matching row in the small dataset
    matching_row = small_dataset[small_dataset['Number'] == row['Number']]

    # If a match is found, append the entire row from the small dataset to the large one
    if not matching_row.empty:
        same_titles_count += 1
        # Copy values from the matching row
        for column in small_dataset.columns:
            large_dataset.at[index, f"{column}_small"] = str(matching_row.iloc[0][column])
    else:
        different_titles_count += 1

# Log the counts
logging.info(f"Number of titles in small dataset compared to large dataset: {len(small_dataset)}")
logging.info(f"Number of titles in small dataset same as in large dataset: {same_titles_count}")
logging.info(f"Number of titles in small dataset different from large dataset: {different_titles_count}")

# Save the updated large dataset to a new CSV file
updated_large_dataset_path = 'data/updated_large_dataset.csv'
large_dataset.to_csv(updated_large_dataset_path, index=False)
logging.info(f"Updated large dataset saved to {updated_large_dataset_path}")

# Save excluded rows
logging.info('Saving excluded rows')
excluded_large = large_dataset[~large_dataset['Number'].isin(small_dataset['Number'])]
excluded_large.to_csv('output/excluded1.csv', index=False)
logging.info('Excluded rows from large dataset saved to excluded1.csv')

excluded_small = small_dataset[~small_dataset['Number'].isin(large_dataset['Number'])]
excluded_small.to_csv('output/excluded2.csv', index=False)
logging.info('Excluded rows from small dataset saved to excluded2.csv')

print(f"Updated large dataset saved to {updated_large_dataset_path}")
print(f"Excluded rows from large dataset saved to excluded1.csv")
print(f"Excluded rows from small dataset saved to excluded2.csv")
