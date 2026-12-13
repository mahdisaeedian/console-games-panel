import pandas as pd

# Load Excel file
file_path = "data/VGMetaErrorsClean_2.xlsx"  # Change this to your file path
df = pd.read_excel(file_path)

# Convert to lowercase
df['Actual Title'] = df['Actual Title'].astype(str).str.lower()

# Save cleaned file
df.to_excel(file_path, index=False)

print("All letters decapitalized and saved!")
