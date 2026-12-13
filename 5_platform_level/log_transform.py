import pandas as pd
import numpy as np

def add_ln_columns(input_file: str, output_file: str, columns_to_transform: list):
    # Read the Excel file
    df = pd.read_excel(input_file)

    # Ensure specified columns exist
    missing_columns = [col for col in columns_to_transform if col not in df.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    # Compute the natural logarithm of each specified column and append to the dataset
    for col in columns_to_transform:
        df[f"Ln_{col}"] = np.log(df[col].replace(0, np.nan))  # Avoid log(0) by replacing with NaN

    # Save the modified DataFrame
    df.to_excel(output_file, index=False)
    print(f"Updated file saved as {output_file}")

# Example usage
input_excel = "data/Lifetime_sales.xlsx"  # Replace with your actual file
output_excel = "output/game_sales_ln.xlsx"
columns_to_transform = ["Global_sales", "NA_Sales", "EU_sales", "JPN_sales",
                        "Lifetime_Global_sales",	"Lifetime_NA_Sales",
                        "Lifetime_EU_sales",	"Lifetime_JPN_sales"]  # Specify columns

add_ln_columns(input_excel, output_excel, columns_to_transform)
