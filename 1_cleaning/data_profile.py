import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from openpyxl import load_workbook
import logging
from matplotlib.backends.backend_pdf import PdfPages

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')


def load_excel_file(file_path):
    """
    Loads the Excel file and returns the sheet names.
    """
    logging.info("Loading Excel file.")
    xls = pd.ExcelFile(file_path)
    sheet_names = xls.sheet_names
    logging.info("Excel file loaded successfully.")
    return sheet_names


def display_sheet_options(sheet_names):
    """
    Displays the sheet names with numeric options for selection.
    """
    print("Available Sheets:")
    for i, name in enumerate(sheet_names, 1):
        print(f"{i}: {name}")
    sheet_choice = int(input("Which sheet would you like to analyze? (Enter the number): "))
    return sheet_names[sheet_choice - 1]


def display_column_options(df):
    """
    Displays the column names with numeric options for selection.
    """
    print("Available Columns:")
    for i, col in enumerate(df.columns, 1):
        print(f"{i}: {col}")
    column_choices = input("Which columns would you like to analyze? (Enter the numbers separated by commas): ")
    selected_columns = [int(x) - 1 for x in column_choices.split(",")]
    return df.columns[selected_columns]


def descriptive_statistics(df, columns):
    """
    Prints the descriptive statistics for the selected columns.
    """
    logging.info("Generating descriptive statistics.")
    stats = df[columns].describe()
    print("\nDescriptive Statistics:")
    print(stats)
    return stats


def plot_line_chart(df, columns, title=""):
    """
    Plots a line chart for the selected columns.
    """
    logging.info(f"Plotting line chart for {title}")
    plt.figure(figsize=(10, 6))
    for column in columns:
        plt.plot(df['Date'], df[column], label=column)
    plt.xlabel('Date')
    plt.ylabel('Values')
    plt.title(f'Line Chart of Selected Attributes Over Time - {title}')
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    return plt.gcf()


def plot_correlation_matrix(df, columns, title=""):
    """
    Plots the correlation matrix for the selected columns with specific layout and font size.
    """
    logging.info(f"Plotting correlation matrix for {title}")
    corr = df[columns].corr()

    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(corr, annot=True, cmap='coolwarm', linewidths=0.5, ax=ax, annot_kws={"size": 8},
                cbar_kws={'shrink': .75})
    plt.title(f'Correlation Matrix - {title}')
    fig.subplots_adjust(left=0.17, bottom=0.288, right=1, top=0.944, wspace=0.2, hspace=0.206)
    return fig


def save_to_pdf(figures, stats, file_name='analysis.pdf'):
    """
    Save the figures and stats into a PDF file with adjusted font sizes.
    """
    logging.info("Saving results to PDF.")

    with PdfPages(file_name) as pdf:
        for fig in figures:
            pdf.savefig(fig)

        fig, ax = plt.subplots(figsize=(10, 8))  # Increased figure size
        ax.axis('tight')
        ax.axis('off')

        table_data = stats.reset_index().values.tolist()
        col_labels = stats.columns.insert(0, "Statistic")

        # Increased font size for the table
        ax.table(cellText=table_data, colLabels=col_labels, cellLoc='center', loc='center', fontsize=14)
        plt.title("Descriptive Statistics", fontsize=18)  # Increased title font size

        pdf.savefig(fig)
        logging.info(f"PDF saved as {file_name}.")


def print_pair_correlations(df, columns):
    """
    Prints and returns all pair correlations between interested columns.
    """
    corr = df[columns].corr()
    pair_corr = []
    for i in range(len(columns)):
        for j in range(i + 1, len(columns)):
            pair_corr.append((columns[i], columns[j], corr.iloc[i, j]))

    print("\nPair Correlations:")
    for pair in pair_corr:
        print(f"{pair[0]} - {pair[1]}: {pair[2]:.4f}")

    return pair_corr


def save_pair_correlations_to_pdf(pair_corr, file_name='pair_correlations.pdf'):
    """
    Saves the pair correlations to a PDF file.
    """
    with PdfPages(file_name) as pdf:
        fig, ax = plt.subplots(figsize=(10, 8))
        ax.axis('tight')
        ax.axis('off')

        table_data = [[p[0], p[1], f"{p[2]:.4f}"] for p in pair_corr]
        col_labels = ["Variable 1", "Variable 2", "Correlation"]

        ax.table(cellText=table_data, colLabels=col_labels, cellLoc='center', loc='center', fontsize=12)
        plt.title("Pair Correlations", fontsize=16)

        pdf.savefig(fig)
        logging.info(f"Pair correlations saved as {file_name}")


def create_correlation_matrix_excel(df, selected_columns, file_name='correlation_matrix.xlsx'):
    """
    Creates and saves an Excel file with correlation matrices for all platforms and each individual platform.
    """
    logging.info("Creating correlation matrix Excel file.")

    # Calculate correlations for all platforms
    all_corr = df[selected_columns].corr()

    # Create a list to store all correlation pairs
    corr_data = []

    # Generate correlation pairs for all platforms
    for i in range(len(selected_columns)):
        for j in range(i + 1, len(selected_columns)):
            corr_data.append({
                'Num': len(corr_data) + 1,
                'Metric': f"{selected_columns[i]} vs {selected_columns[j]}",
                'All platforms': all_corr.iloc[i, j]
            })

    # Calculate correlations for each platform
    for platform in df['Platform Name'].unique():
        platform_df = df[df['Platform Name'] == platform]
        platform_corr = platform_df[selected_columns].corr()

        # Add platform-specific correlations to the data
        for i, row in enumerate(corr_data):
            metric = row['Metric'].split(' vs ')
            row[platform] = platform_corr.loc[metric[0], metric[1]]

    # Create DataFrame from correlation data
    corr_df = pd.DataFrame(corr_data)

    # Save to Excel
    corr_df.to_excel(file_name, index=False)
    logging.info(f"Correlation matrix saved as {file_name}")


def analyze_sheet(file_path):
    sheet_names = load_excel_file(file_path)
    selected_sheet = display_sheet_options(sheet_names)

    logging.info(f"Sheet selected: {selected_sheet}")
    df = pd.read_excel(file_path, sheet_name=selected_sheet)

    # Ensure 'Platform Name' and 'Date' columns are present
    if 'Platform Name' not in df.columns or 'Date' not in df.columns:
        raise ValueError("The Excel sheet must contain 'Platform Name' and 'Date' columns.")

    # Select columns for analysis (excluding 'Platform Name' and 'Date')
    analysis_columns = [col for col in df.columns if col not in ['Platform Name', 'Date']]
    print("\nColumns available for analysis:")
    for i, col in enumerate(analysis_columns, 1):
        print(f"{i}: {col}")

    column_choices = input("Which columns would you like to analyze? (Enter the numbers separated by commas): ")
    selected_indices = [int(x) - 1 for x in column_choices.split(",")]
    selected_columns = [analysis_columns[i] for i in selected_indices]

    stats = descriptive_statistics(df, selected_columns)

    figures = []
    figures.append(plot_line_chart(df, selected_columns, "All Platforms"))
    figures.append(plot_correlation_matrix(df, selected_columns, "All Platforms"))

    # Ask if user wants results for each platform separately
    separate_platforms = input("Do you want results for each platform separately? (y/n): ").lower() == 'y'

    if separate_platforms:
        for platform in df['Platform Name'].unique():
            platform_df = df[df['Platform Name'] == platform]
            figures.append(plot_line_chart(platform_df, selected_columns, platform))
            figures.append(plot_correlation_matrix(platform_df, selected_columns, platform))

    # Print and save pair correlations
    pair_corr = print_pair_correlations(df, selected_columns)
    save_pair_correlations_to_pdf(pair_corr, 'pair_correlations.pdf')

    # Create and save correlation matrix Excel file
    create_correlation_matrix_excel(df, selected_columns, 'correlation_matrix.xlsx')

    # Ask if the user wants to save the result as PDF
    save_choice = input("Do you want to save the results as a PDF? (y/n): ").lower()
    if save_choice == 'y':
        save_to_pdf(figures, stats, 'analysis_results.pdf')
        print("PDF saved.")


# Example usage
file_path = 'data/platform_monthly_score_sale_17Sep.xlsx'
analyze_sheet(file_path)