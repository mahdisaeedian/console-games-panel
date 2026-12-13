import pandas as pd
import re

# Load Excel file
file_path = "data/MobyMetaErrorsClean.xlsx"  # Change this to your file path
df = pd.read_excel(file_path)

# Function to find unconventional characters
def find_unconventional_chars(title):
    allowed_pattern = re.compile(r'^[a-zA-Z0-9\-]+$')  # Allowed: letters, numbers, and dash
    return ''.join(set(char for char in title if not allowed_pattern.match(char)))

# Apply function and store unconventional characters
df['unconventional_chars'] = df['Actual Title'].astype(str).apply(find_unconventional_chars)

# Filter only rows where unconventional characters exist
df_unconventional = df[df['unconventional_chars'] != ""]

# Save to a new sheet
with pd.ExcelWriter(file_path, mode='a', engine='openpyxl') as writer:
    df_unconventional.to_excel(writer, sheet_name="Unconventional_Chars", index=False)

print("Unconventional characters saved in a new sheet!")
