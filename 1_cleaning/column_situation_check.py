import pandas as pd
from difflib import SequenceMatcher


# Function to calculate similarity percentage
def calculate_similarity(a, b):
    if pd.isna(a) and pd.isna(b):
        return 100
    if pd.isna(a) or pd.isna(b):
        return 0
    return int(SequenceMatcher(None, str(a), str(b)).ratio() * 100 // 10 * 10)


# Load the CSV file
input_file = 'data/Integrated_Total_MobyMetaVG_SafeMode_Working_13-Sep.csv'  # Replace with your input file name
df = pd.read_csv(input_file, low_memory=False)

# Update these names to match your CSV file
column_a_name = 'Developer'
column_b_name = 'Publisher'

# Create a list to store results
results = []

# Iterate through the rows of the DataFrame
for index, row in df.iterrows():
    a = row[column_a_name]
    b = row[column_b_name]

    # Determine the situation
    if pd.isna(a) and pd.isna(b):
        situation = 'bothNA'
    elif pd.isna(a):
        situation = 'firstNA'
    elif pd.isna(b):
        situation = 'secondNA'
    elif a == b:
        situation = 'same'
    else:
        situation = 'notsame'

    # Calculate similarity percentage
    similarity_percentage = calculate_similarity(a, b)

    # Append the result to the list
    results.append({
        column_a_name: a,
        column_b_name: b,
        'Situation': situation,
        'Similarity Percentage': similarity_percentage
    })

# Convert the list of results to a DataFrame
results_df = pd.DataFrame(results)

# Save the results to a new CSV file
output_file = 'output/A-B.csv'  # Output file name
results_df.to_csv(output_file, index=False)

print(f"Results saved to {output_file}")
