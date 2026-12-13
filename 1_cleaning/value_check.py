import pandas as pd

# Load your panel data into a DataFrame
# Replace 'panel_data.csv' with your actual file name
df = pd.read_csv('data/Final16may.csv')

# Function to get values of a specific column and their occurrences and write to CSV
def get_column_values_and_occurrences(column_name, output_file):
    if column_name not in df.columns:
        print("Column '{}' not found.".format(column_name))
        return

    values = df[column_name].unique()
    occurrences = df[column_name].value_counts()

    output_data = []
    for value in values:
        output_data.append({"Value": value, "Occurrences": occurrences.get(value, 0)})

    output_df = pd.DataFrame(output_data)
    output_df.to_csv(output_file, index=False)
    print("Output saved to '{}'.".format(output_file))


# Ask user for column name
column_name = input("Enter the name of the column you want to analyze: ")

# Ask user for output file name
output_file = input("Enter the name of the output CSV file (e.g., output.csv): ")

# Get values and occurrences and save to CSV
get_column_values_and_occurrences(column_name, output_file)


# Function to get values of a specific column and their occurrences
def get_column_values_and_occurrences(column_name):
    if column_name not in df.columns:
        print("Column '{}' not found.".format(column_name))
        return

    values = df[column_name].unique()
    occurrences = df[column_name].value_counts()

    print("Values of column '{}' and their occurrences:".format(column_name))
    for value in values:
        print("Value: {}, Occurrences: {}".format(value, occurrences.get(value, 0)))


# Ask user for column name
column_name = input("Enter the name of the column you want to analyze: ")

# Get values and occurrences
get_column_values_and_occurrences(column_name)
