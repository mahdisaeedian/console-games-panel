import pandas as pd

# Load console sales data
console_sales_df = pd.read_excel('data/all_console_sales_2024.xlsx')  # replace with your actual path

# Load population data
population_df = pd.read_excel('data/monthly_population_Total.xlsx')  # replace with your actual path

# Ensure that Month and Year are the same data types in both DataFrames
console_sales_df['Month'] = console_sales_df['Month'].apply(lambda x: pd.to_datetime(x, format='%B').month)
population_df['Month'] = population_df['Month'].astype(int)

# Merge datasets on Year and Month columns
merged_df = pd.merge(console_sales_df, population_df, on=['Year', 'Month'], how='left')

# Renaming the population columns to make them more understandable
merged_df.rename(columns={
    'NA': 'NA_pop',
    'EU': 'EU_pop',
    'JPN': 'JPN_pop',
    'Global': 'Global_pop'
}, inplace=True)

# Save the result to a new Excel file
output_file = 'output/output_file.xlsx'  # replace with the desired output path
merged_df.to_excel(output_file, index=False)

# Print a sample of the merged data
print(merged_df.head())
