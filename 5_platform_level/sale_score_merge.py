import pandas as pd

# Load the Excel files
df_sales = pd.read_excel("data/Corrected_Platform_Adoption_Results.xlsx")  # Replace with actual file path
df_scores = pd.read_excel("data/8_nonhandheld_by_month_and_lifetime_attributes_2006_2025.xlsx")  # Replace with actual file path

# Merge datasets on Console, Year, and Month
df_merged = pd.merge(df_sales, df_scores, on=["Console", "Year", "Month"], how="inner")

# Save the merged data back to an Excel file
df_merged.to_excel("output/merged_dataset_8_nonhandheld_Complete.xlsx", index=False)

# Display first few rows to check
print(df_merged.head())
