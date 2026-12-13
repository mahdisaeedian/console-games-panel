import pandas as pd
import numpy as np
from datetime import datetime

# Load the Excel file
file_path = 'data/13Platforms_Scores_15Oct.xlsx'
excel_data = pd.ExcelFile(file_path)

# Load the sheets into DataFrames
population_df = pd.read_excel(excel_data, sheet_name='Population')
sales_df = pd.read_excel(excel_data, sheet_name='Global')

# Make sure the 'Date' column is in datetime format
sales_df['Date'] = pd.to_datetime(sales_df['Date'])
population_df['Date'] = pd.to_datetime(population_df['Date'])

# Merge the 'Total' column from population_df into sales_df based on Date
sales_df = pd.merge(sales_df, population_df[['Date', 'Total']], on='Date', how='left')

# Calculate the 'Total Adopters' column as the total sales of all platforms on each date
sales_df['Total Adopters'] = sales_df.groupby('Date')['Monthly Sales'].transform('sum')

# Get the last 'Lifetime-To-Date' for each platform (needed for the denominator)
last_ltd = sales_df.groupby('Platform Name')['Lifetime-To-Date'].transform('last')

# Calculate Platform Diffusion (t)
# Platform Diffusion (t) = Lifetime-To-Date (each month) / Lifetime-To-Date (last month)
sales_df['Platform Diffusion'] = sales_df['Lifetime-To-Date'] / last_ltd

# Add Ln(Monthly Sales), Ln(Lifetime-To-Date), and Ln(Price) columns
sales_df['Ln(Monthly Sales)'] = np.where(sales_df['Monthly Sales'] > 0, np.log(sales_df['Monthly Sales']), 1)
sales_df['Ln(Lifetime-To-Date)'] = np.where(sales_df['Lifetime-To-Date'] > 0, np.log(sales_df['Lifetime-To-Date']), 1)
sales_df['Ln(Price)'] = np.where(sales_df['Price'] > 0, np.log(sales_df['Price']), 1)

# Define platform generation mapping
generation_map = {
    'Gen 7': ['Nintendo Wii', 'PlayStation 3', 'Xbox 360', 'PSP', 'Nintendo DS'],
    'Gen 8': ['PlayStation 4', 'Xbox One', 'Nintendo WiiU', 'PlayStation Vita', 'Nintendo 3DS'],
    'Gen 9': ['PlayStation 5', 'Xbox Series', 'Nintendo Switch']
}

# Flatten the generation mapping for easier lookup
platform_to_generation = {platform: gen for gen, platforms in generation_map.items() for platform in platforms}

# Add the Generation column
sales_df['Generation'] = sales_df['Platform Name'].map(platform_to_generation)

# Platform release dates as datetime objects
platform_release_dates = {
    'Nintendo Wii': '2006-11-19', 'PlayStation 3': '2006-11-11', 'Xbox 360': '2005-11-22', 'PSP': '2004-12-12',
    'Nintendo DS': '2004-11-21',
    'PlayStation 4': '2013-11-15', 'Xbox One': '2013-11-22', 'Nintendo WiiU': '2012-11-18',
    'PlayStation Vita': '2011-12-17', 'Nintendo 3DS': '2011-02-26',
    'PlayStation 5': '2020-11-12', 'Xbox Series': '2020-11-10', 'Nintendo Switch': '2017-03-03'
}

# Convert release dates to datetime
platform_release_dates = {platform: pd.to_datetime(date) for platform, date in platform_release_dates.items()}


# Function to calculate platform age in months
def calculate_age_in_months(row):
    platform = row['Platform Name']
    release_date = platform_release_dates.get(platform)

    # If the platform exists in our release dates, calculate the difference in months
    if release_date:
        return (row['Date'].year - release_date.year) * 12 + (row['Date'].month - release_date.month)
    else:
        return np.nan  # Return NaN if the release date is not found


# Apply the function to calculate Age (in months) for each row
sales_df['Age'] = sales_df.apply(calculate_age_in_months, axis=1)

# Add platform type (HandHeld or Home)
handheld_platforms = ['PSP', 'Nintendo DS', 'PlayStation Vita', 'Nintendo 3DS']
sales_df['Type'] = np.where(sales_df['Platform Name'].isin(handheld_platforms), 'HandHeld', 'Home')


# Function to calculate Platform Adoption (pt)
def calculate_adoption(row):
    date = row['Date']
    platform_sales = row['Monthly Sales']

    # Get total sales of all platforms on that date (total adopters)
    total_sales_on_date = row['Total Adopters']

    # Get the population for that date
    population_on_date = row['Total']  # Population was merged, so it comes from the 'Total' column

    if population_on_date == 0 or np.isnan(population_on_date) or total_sales_on_date == 0:
        return pd.Series([np.nan] * 3, index=['Potential Market', 'Sales (pt)/Potential Market',
                                              'Ln(Sales (pt)/Potential Market)'])  # Avoiding division by zero or missing values

    # Calculate the Potential Market (t)
    potential_market = population_on_date - total_sales_on_date

    if potential_market <= 0:
        return pd.Series([np.nan] * 3, index=['Potential Market', 'Sales (pt)/Potential Market',
                                              'Ln(Sales (pt)/Potential Market)'])  # Avoiding log of zero or negative values

    # Calculate Platform Adoption (pt)
    sales_to_potential_market_ratio = platform_sales / potential_market
    platform_adoption = np.log(sales_to_potential_market_ratio)

    return pd.Series([potential_market, sales_to_potential_market_ratio, platform_adoption],
                     index=['Potential Market', 'Sales (pt)/Potential Market', 'Ln(Sales (pt)/Potential Market)'])


# Apply the function to calculate Platform Adoption for each row
sales_df[['Potential Market', 'Sales (pt)/Potential Market', 'Ln(Sales (pt)/Potential Market)']] = sales_df.apply(
    calculate_adoption, axis=1)

# Create a new DataFrame for the adoption sheet with the desired columns
adoption_df = sales_df[['Platform Name', 'Date', 'Monthly Sales', 'Year-To-Date', 'Lifetime-To-Date', 'Total',
                        'Potential Market', 'Sales (pt)/Potential Market', 'Ln(Sales (pt)/Potential Market)',
                        'Platform Diffusion', 'Total Adopters', 'Ln(Monthly Sales)', 'Ln(Lifetime-To-Date)',
                        'Ln(Price)', 'Generation', 'Age', 'Type']]

# Save the updated DataFrame to a new sheet named 'AdoptionTotal'
with pd.ExcelWriter('data/13Platforms_Scores_15Oct.xlsx', engine='openpyxl',
                    mode='a') as writer:
    adoption_df.to_excel(writer, sheet_name='AdoptionTotal3', index=False)

print("Columns added and saved to '13Platforms_Scores_15Oct.xlsx'.")
