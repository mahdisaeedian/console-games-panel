import pandas as pd

# Load your panel data into a DataFrame
# Replace 'panel_data.csv' with your actual file name
try:
    df = pd.read_csv('data/Final16may.csv')
except Exception as e:
    print("Error:", e)
    exit()


# Function to calculate the description of each column and save to CSV
def describe_data(data_frame, output_file):
    # List to store column descriptions
    column_descriptions = []

    # Loop through each column
    for column in data_frame.columns:
        try:
            # Calculate number of unique values
            num_unique = len(data_frame[column].unique())

            # Calculate number of repeated values
            num_repeated = len(data_frame) - num_unique

            # Count number of nulls and N/A values
            num_nulls = data_frame[column].isnull().sum()
            num_na = pd.isna(data_frame[column]).sum()

            # Get data type of the column
            data_type = str(data_frame[column].dtype)

            # Append column description to the list
            column_descriptions.append({
                'Column Name': column,
                'Data Type': data_type,
                'Num Unique': num_unique,
                'Num Repeated': num_repeated,
                'Num Nulls': num_nulls,
                'Num N/A': num_na
            })
        except Exception:
            # Skip the column if it cannot be described numerically
            print("Skipping column '{}' as it cannot be described numerically.".format(column))
            continue

    # Create DataFrame from the column descriptions
    column_descriptions_df = pd.DataFrame(column_descriptions)

    # Save the column descriptions to a CSV file
    column_descriptions_df.to_csv(output_file, index=False)
    print("Column descriptions saved to '{}'.".format(output_file))


# Ask user for output file name
output_file = input("Enter the name of the output CSV file (e.g., column_descriptions.csv): ")

# Describe the data and save to CSV
describe_data(df, output_file)
