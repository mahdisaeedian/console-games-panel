import pandas as pd
import re

# Function to clean individual multiplayer options names
def clean_options(option_str):
    if isinstance(option_str, str):  # Check if the value is a string
        # Remove all parentheses and their contents using regex
        cleaned_options = re.sub(r'\s*\([^)]*\)', '', option_str)
        return cleaned_options.strip()  # Remove any leading or trailing whitespace
    return option_str  # Return the original value if it's not a string

# Function to check if any values in a list are present in the options string
def check_options(options_str, options_list):
    if isinstance(options_str, str):
        return int(any(option in options_str for option in options_list))
    return 0

# Read the CSV file with encoding handling and specify dtype to avoid DtypeWarning
file_path = 'data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv'
try:
    df = pd.read_csv(file_path, encoding='utf-8', dtype=str)
except UnicodeDecodeError:
    df = pd.read_csv(file_path, encoding='latin1', dtype=str)

# Clean the Multiplayer Options column
df['Cleaned Multiplayer Options'] = df['Multiplayer Options'].apply(clean_options)

# Lists of values to check for InternetBased and NetworkBased
internet_based_options = [
    'Internet', 'PBeM', 'Monthly Subscription', 'PLATO', 'Infrastructure', 'Online Option'
]

network_based_options = [
    'Internet', 'LAN', 'Modem', 'IPX', 'PBeM', 'Monthly Subscription',
    'PLATO', 'Infrastructure', 'Online Option'
]

# Create the InternetBased and NetworkBased columns
df['InternetBased'] = df['Cleaned Multiplayer Options'].apply(lambda x: check_options(x, internet_based_options))
df['NetworkBased'] = df['Cleaned Multiplayer Options'].apply(lambda x: check_options(x, network_based_options))

# Select only the required columns
df_output = df[['Cleaned Multiplayer Options', 'InternetBased', 'NetworkBased']]

# Save the updated DataFrame to a new CSV file
output_file_path = 'output/Processed_Multiplayer_Options_With_Flags.csv'
df_output.to_csv(output_file_path, index=False)

print(f"Data processed and saved to {output_file_path}")
