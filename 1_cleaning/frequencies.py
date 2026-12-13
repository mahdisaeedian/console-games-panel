import pandas as pd

# Load the dataset
file_path = 'data/Final10JunClean.xlsx'  # Update this with the correct path to your file
df = pd.read_excel(file_path)

# Process each column to calculate frequencies
for column in df.columns:
    # Calculate the frequency of each value in the column
    value_counts = df[column].value_counts().reset_index()
    value_counts.columns = [column, f'{column}_frequency']

    # Merge the frequency data back into the original dataframe
    df = df.merge(value_counts, on=column, how='left')

# Save the modified dataframe to a new Excel file
output_file_path = 'output/frequencies.xlsx'  # Update this with the desired output path
df.to_excel(output_file_path, index=False)
