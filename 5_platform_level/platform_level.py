import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.backends.backend_pdf import PdfPages
import statsmodels.api as sm
from statsmodels.sandbox.regression.gmm import IV2SLS

# Step 1: Load the Dataset
df = pd.read_excel("data/PlatformLevelClean.xlsx")

# Define the independent variables from the dataset
independent_vars = [
    'accumulation of Moby Score', 'accumulation of Moby Score with coefficient', 'average of Moby Score',
    'normal average of Moby Score', 'weighted average of Moby Score', 'accumulation of Number of New Platforms',
    'accumulation of Number of New Platforms with coefficient', 'average of Number of New Platforms',
    'normal average of Number of New Platforms', 'weighted average of Number of New Platforms',
    'accumulation of Number of NewGenresClean', 'accumulation of Number of NewGenresClean with coefficient',
    'average of Number of NewGenresClean', 'normal average of Number of NewGenresClean',
    'weighted average of Number of NewGenresClean',
    'accumulation of Couple_Player', 'accumulation of Couple_Player with coefficient', 'average of Couple_Player',
    'normal average of Couple_Player', 'weighted average of Couple_Player', 'accumulation of Multi_Player',
    'accumulation of Multi_Player with coefficient', 'average of Multi_Player', 'normal average of Multi_Player',
    'weighted average of Multi_Player', 'Blank_Multi_Player', 'accumulation of Single_Player',
    'accumulation of Single_Player with coefficient', 'average of Single_Player', 'normal average of Single_Player',
    'weighted average of Single_Player', 'accumulation of InternetBased',
    'accumulation of InternetBased with coefficient',
    'average of InternetBased', 'normal average of InternetBased', 'weighted average of InternetBased',
    'accumulation of NetworkEffectBased', 'accumulation of NetworkEffectBased with coefficient',
    'average of NetworkEffectBased',
    'normal average of NetworkEffectBased', 'weighted average of NetworkEffectBased', 'Blank_NetworkEffectBased',
    'Total Game', 'Singlehome game', 'Multihome game', 'Multihome (Same)', 'Multihome (NotSame)',
    'Multihome (Same&NotSame)', 'TotalMultihome (Same&NotSame)', 'Multihome (Later)'
]

# Step 2: Data Cleaning
df_cleaned = df.drop(columns=[
    'Blank_Moby Score', 'Blank_InternetBased', 'Blank_Number of NewGenresClean',
    'Blank_Couple_Player', 'Blank_Single_Player', 'Blank_Number of New Platforms'])

# Step 3: Group Data by Platform and Date
platforms = df_cleaned['Platform Name'].unique()

# Step 4: Create PDF for saving plots
with PdfPages('Platform_Analysis_Report_04.pdf') as pdf_pages:
    for platform in platforms:
        # Filter data for the current platform
        df_platform = df_cleaned[df_cleaned['Platform Name'] == platform]

        # Step 5: Descriptive Statistics
        desc_stats = df_platform.describe()

        # Descriptive Statistics Table
        plt.figure(figsize=(10, 6))  # Increase the figure size
        plt.title(f'Descriptive Statistics for {platform}')
        plt.axis('off')  # No axes for a table
        table = plt.table(cellText=desc_stats.values, colLabels=desc_stats.columns, loc='center')
        table.scale(1, 1.5)  # Scale table to fit nicely
        pdf_pages.savefig()  # Save the descriptive statistics as a table
        plt.tight_layout()  # Adjust layout to avoid overlapping
        plt.close()  # Close figure after saving

        # Step 6: Correlation Heatmap
        plt.figure(figsize=(10, 8))  # Set a larger figure size for correlation heatmap
        corr = df_platform[['Monthly Sales'] + independent_vars].corr()
        sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)
        plt.title(f'Correlation Heatmap for {platform}')
        plt.tight_layout()  # Adjust layout to avoid overlaps
        pdf_pages.savefig()  # Save heatmap to PDF
        plt.close()  # Close figure after saving

        # Step 7: Line Charts for Time Series
        plt.figure(figsize=(10, 6))  # Set figure size for line chart
        for var in independent_vars:
            plt.plot(df_platform['Date'], df_platform[var], label=var)
        plt.plot(df_platform['Date'], df_platform['Monthly Sales'], label='Monthly Sales', color='blue', linewidth=2)
        plt.title(f'Time Series of Monthly Sales and Independent Variables for {platform}')
        plt.xlabel('Date')
        plt.ylabel('Value')
        plt.legend(loc='best')
        plt.tight_layout()  # Adjust layout to avoid overlaps
        pdf_pages.savefig()  # Save time series plots
        plt.close()  # Close figure after saving

        # Step 8: Bar Charts of Independent Variables vs Monthly Sales
        for var in independent_vars:
            plt.figure(figsize=(8, 6))
            sns.barplot(x=var, y='Monthly Sales', data=df_platform)
            plt.title(f'Bar Chart: {var} vs Monthly Sales for {platform}')
            plt.tight_layout()  # Adjust layout to avoid overlaps
            pdf_pages.savefig()  # Save bar charts to PDF
            plt.close()  # Close figure after saving

        # Step 9: Histograms of Monthly Sales and Variables
        for var in independent_vars:
            plt.figure(figsize=(8, 6))
            sns.histplot(df_platform[var], kde=True, color='green')
            plt.title(f'Histogram: {var} Distribution for {platform}')
            plt.tight_layout()  # Adjust layout to avoid overlaps
            pdf_pages.savefig()  # Save histograms to PDF
            plt.close()  # Close figure after saving

        # Step 10: OLS Regression
        X = df_platform[independent_vars]
        X = sm.add_constant(X)  # Add constant term for OLS
        y = df_platform['Monthly Sales']
        ols_model = sm.OLS(y, X).fit()

        plt.figure(figsize=(12, 6))
        plt.text(0.01, 0.05, str(ols_model.summary()), {'fontsize': 12}, fontproperties='monospace')
        plt.axis('off')
        plt.title(f'OLS Regression Results for {platform}')
        plt.tight_layout()  # Adjust layout to avoid overlaps
        pdf_pages.savefig()  # Save OLS report
        plt.close()  # Close figure after saving

        # Step 11: GLS Regression (Generalized Least Squares)
        gls_model = sm.GLS(y, X).fit()
        plt.figure(figsize=(12, 6))
        plt.text(0.01, 0.05, str(gls_model.summary()), {'fontsize': 12}, fontproperties='monospace')
        plt.axis('off')
        plt.title(f'GLS Regression Results for {platform}')
        plt.tight_layout()  # Adjust layout to avoid overlaps
        pdf_pages.savefig()  # Save GLS report
        plt.close()  # Close figure after saving

        # Step 12: 2SLS Regression (Two-Stage Least Squares)
        # Assume the first independent variable is endogenous
        endog_var = independent_vars[0]
        instruments = independent_vars[1:]  # Other independent variables act as instruments
        model_2sls = IV2SLS(y, X[endog_var], X[instruments]).fit()

        plt.figure(figsize=(12, 6))
        plt.text(0.01, 0.05, str(model_2sls.summary()), {'fontsize': 12}, fontproperties='monospace')
        plt.axis('off')
        plt.title(f'2SLS Regression Results for {platform}')
        plt.tight_layout()  # Adjust layout to avoid overlaps
        pdf_pages.savefig()  # Save 2SLS report
        plt.close()  # Close figure after saving
