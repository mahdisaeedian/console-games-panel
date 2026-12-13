import pandas as pd

# Define platform generation and type mappings with numerical values
PLATFORM_GENERATION = {
    "PS5": 9, "XS": 9, "PS4": 8, "PS3": 7, "NS": 9, "X360": 7,
    "Wii": 7, "XOne": 8, "WiiU": 8, "PSP": 6, "PSV": 7
}

PLATFORM_TYPE = {
    "PS5": "Home", "XS": "Home", "PS4": "Home", "PS3": "Home", "NS": "Hybrid",
    "X360": "Home", "Wii": "Home", "XOne": "Home", "WiiU": "Home",
    "PSP": "Handheld", "PSV": "Handheld", "DS": "Handheld", "3DS": "Handheld"
}

def add_columns_to_excel(input_file: str, output_file: str):
    # Read the Excel file
    df = pd.read_excel(input_file)

    # Ensure required columns exist
    required_columns = ["Console", "Global_sales", "NA_Sales", "EU_sales", "JPN_sales"]
    for col in required_columns:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")

    # Add generation and console type columns
    df["Generation"] = df["Console"].map(PLATFORM_GENERATION).fillna(0).astype(int)
    df["Console_Type"] = df["Console"].map(PLATFORM_TYPE).fillna("Unknown")

    # Compute cumulative sum for "Lifetime-To-Date" sales per region
    sales_columns = ["Global_sales", "NA_Sales", "EU_sales", "JPN_sales"]
    for col in sales_columns:
        df[f"Lifetime_{col}"] = df.groupby("Console")[col].cumsum()

    # Save the modified DataFrame
    df.to_excel(output_file, index=False)
    print(f"Updated file saved as {output_file}")

# Example usage
input_excel = "data/Sale_Pop_Integrated_2025.xlsx"  # Replace with your actual file
output_excel = "output/Lifetime_sales.xlsx"
add_columns_to_excel(input_excel, output_excel)
