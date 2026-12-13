import pandas as pd

# Specify the encoding to be used while reading the CSV files
encoding = 'latin1'  # You can change this to 'iso-8859-1' or 'cp1252' if needed

# Load the datasets with low_memory=False to prevent DtypeWarnings
large_dataset_path = 'data/Final13JunClean1AugUpdate.csv'  # Replace with your file path
small_dataset_path = 'data/multiplayerwithoutduplicates.csv'  # Replace with your file path

# Use dtype=None to let pandas infer data types or specify dtype for columns if you know them
large_dataset = pd.read_csv(large_dataset_path, encoding=encoding, low_memory=False)
small_dataset = pd.read_csv(small_dataset_path, encoding=encoding, low_memory=False)

# Print data types of columns to inspect
print("Large dataset columns and their dtypes:")
print(large_dataset.dtypes)

print("\nSmall dataset columns and their dtypes:")
print(small_dataset.dtypes)

# Ensure that both datasets have the required columns
assert 'Actual Title' in large_dataset.columns, "Large dataset must have a column named 'Actual Title'"
assert 'Actual Title Multi' in small_dataset.columns, "Small dataset must have a column named 'Actual Title Multi'"

# Initialize counters
same_titles_count = 0
different_titles_count = 0

# Iterate over each row in the large dataset
for index, row in large_dataset.iterrows():
    # Find matching row in the small dataset
    matching_row = small_dataset[small_dataset['Actual Title Multi'] == row['Actual Title']]

    # If a match is found, append the entire row from the small dataset to the large one
    if not matching_row.empty:
        same_titles_count += 1
        # Copy values from the matching row
        for column in small_dataset.columns:
            # Cast the value to string to handle data type mismatch
            large_dataset.at[index, f"{column}_small"] = str(matching_row.iloc[0][column])
    else:
        different_titles_count += 1

# Log the counts
print(f"Number of titles in small dataset compared to large dataset: {len(small_dataset)}")
print(f"Number of titles in small dataset same as in large dataset: {same_titles_count}")
print(f"Number of titles in small dataset different from large dataset: {different_titles_count}")

# Save the updated large dataset to a new CSV file
updated_large_dataset_path = 'data/updated_large_dataset2Aug.csv'
large_dataset.to_csv(updated_large_dataset_path, index=False)

print(f"Updated large dataset saved to {updated_large_dataset_path}")
