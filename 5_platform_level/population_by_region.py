import pandas as pd
import numpy as np
import plotly.express as px

# Population data for NA, EU, and JPN (2003 to 2025)
na_population = [
    321812780, 324806660, 327822042, 331013939, 334183103, 337404564,
    340465163, 343396770, 345986435, 348654703, 351204513, 353883924,
    356506956, 359246007, 361730781, 363974650, 366012555, 369619953,
    370353489, 372275216, 375077354, 377274028, 379326211
]

eu_population = [
    330200359, 331997265, 333700554, 335243820, 336965048, 338594025,
    339676755, 340460814, 339719975, 340447763, 341575309, 342713336,
    343698622, 344655545, 345333240, 346105839, 346454019, 346922366,
    347094588, 348627172, 349670802, 349159780, 348284123
]

jpn_population = [
    127718000, 127761000, 127773000, 127854000, 128001000, 128063000,
    128047000, 128070000, 127833000, 127629000, 127445000, 127276000,
    127141000, 127076000, 126972000, 126811000, 126633000, 126261000,
    125681593, 125124989, 124516650, 123772912, 123011848
]


# Function to generate smooth monthly population growth
def get_corrected_monthly_data(yearly_data):
    monthly_data = []
    for i in range(len(yearly_data) - 1):
        start = yearly_data[i]  # Start of the year
        end = yearly_data[i + 1]  # End of the year
        increment = (end - start) / 12  # Monthly increment

        # Generate 11 intermediate values (Jan to Nov)
        for m in range(11):
            monthly_data.append(int(start + (m + 1) * increment))

        # December value should match the yearly population exactly
        monthly_data.append(end)

    return monthly_data


# Generate corrected monthly populations
na_monthly = get_corrected_monthly_data(na_population)
eu_monthly = get_corrected_monthly_data(eu_population)
jpn_monthly = get_corrected_monthly_data(jpn_population)

# Ensure correct length (252 months from Jan 2004 to Dec 2024)
expected_length = 252
na_monthly = na_monthly[:expected_length]
eu_monthly = eu_monthly[:expected_length]
jpn_monthly = jpn_monthly[:expected_length]

# Generate a DateRange from January 2004 to December 2024
dates = pd.date_range("2004-01-01", "2024-12-01", freq="MS")

# Create a DataFrame with the monthly data
df = pd.DataFrame({
    'Date': dates,
    'NA_Population': na_monthly,
    'EU_Population': eu_monthly,
    'JPN_Population': jpn_monthly
})

# Save the DataFrame to an Excel file
df.to_excel("output/monthly_population_data_2.xlsx", index=False)

# Create an interactive plot
fig = px.line(df, x='Date', y=['NA_Population', 'EU_Population', 'JPN_Population'],
              title="Monthly Population of NA, EU, and JPN (2004-2024)",
              labels={"value": "Population", "Date": "Year"})
fig.update_traces(mode='lines', line=dict(width=2))

# Save the interactive plot as an HTML file
fig.write_html("output/population_viz.html")

print("Excel and interactive visualization created successfully!")
