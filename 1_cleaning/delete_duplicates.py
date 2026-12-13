
import pandas as pd

# Load your panel data into a DataFrame
# Replace 'panel_data.csv' with your actual file name
df = pd.read_csv('data/total17may.csv')

# Find duplicated rows based on the 'Actual Title' column
duplicated_rows = df[df.duplicated(subset=['Product Title'], keep=False)]

# Keep the row with the least empty or null or N/A values
cleaned_df = duplicated_rows.sort_values(by=df.columns.tolist()).drop_duplicates(subset=['Product Title'], keep='first')

# Remove duplicated rows from the original DataFrame
df = df.drop_duplicates(subset=['Product Title'], keep=False)

# Concatenate cleaned_df and df to get the final cleaned DataFrame
final_df = pd.concat([df, cleaned_df])

# Save the final cleaned data to a new CSV file
final_df.to_csv('output/total17maywd.csv', index=False)

print("Duplicate rows removed based on 'Actual Title'. Cleaned data saved to 'cleaned_data.csv'.")
