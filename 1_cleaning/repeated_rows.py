
import pandas as pd

# Load your panel data into a DataFrame
# Replace 'panel_data.csv' with your actual file name
df = pd.read_csv('data/Final16may.csv')


# Function to find repeated values in a specific column and save them to a new file
def find_and_save_repeated_values(column_name):
    if column_name not in df.columns:
        print("Column '{}' not found.".format(column_name))
        return

    repeated_values = df[df.duplicated(subset=[column_name], keep=False)]
    if repeated_values.empty:
        print("No repeated values found in column '{}'.".format(column_name))
        return

    # Group by the specified column and count occurrences
    occurrences = repeated_values.groupby(column_name).size().reset_index(name='Occurrence')

    # Save the repeated values and their occurrences to a new file
    repeated_values.to_csv('output/repeated_values.csv', index=False)
    occurrences.to_csv('output/repeated_values_occurrences.csv', index=False)

    print("Repeated values data saved to 'repeated_values.csv'.")
    print("Occurrences data saved to 'repeated_values_occurrences.csv'.")


# Ask user for column name
column_name = input("Enter the name of the column you want to check for repeated values: ")

# Find and save repeated values in the specified column
find_and_save_repeated_values(column_name)
