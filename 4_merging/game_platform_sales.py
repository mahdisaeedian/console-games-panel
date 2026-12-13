import pandas as pd


def load_and_preprocess_data(games_file, sales_file):
    # Load datasets
    games_df = pd.read_csv('data/cleaned_dataset.csv')
    sales_df = pd.read_csv('data/Simpled Console Sales Database With Prices.csv')

    # Print column names for debugging
    print("Columns in games_df:", games_df.columns)
    print("Columns in sales_df:", sales_df.columns)

    return games_df, sales_df


def reshape_sales_data(sales_df):
    # Extract platform and metric columns
    platforms = [
        'PlayStation 5', 'Xbox Series', 'Nintendo Switch',
        'PlayStation 4', 'Xbox One', 'Nintendo WiiU',
        'PlayStation Vita', 'Nintendo 3DS', 'Nintendo Wii',
        'PlayStation 3', 'Xbox 360', 'PSP', 'Nintendo DS'
    ]

    sales_pivot_list = []

    for platform in platforms:
        # Monthly sales and prices columns for each platform
        sales_col = f'{platform} Monthly Sales'
        price_col = f'{platform} Price'

        if sales_col in sales_df.columns and price_col in sales_df.columns:
            platform_sales_df = sales_df[['Year_Month', sales_col, price_col]].copy()
            platform_sales_df.rename(columns={sales_col: 'Monthly_Sales', price_col: 'Price'}, inplace=True)
            platform_sales_df['Platform'] = platform
            sales_pivot_list.append(platform_sales_df)

    # Concatenate all platform data into a single DataFrame
    sales_pivot_df = pd.concat(sales_pivot_list, ignore_index=True)

    return sales_pivot_df


def merge_data(games_df, sales_pivot_df):
    # Merge game data with reshaped sales data
    merged_df = pd.merge(games_df, sales_pivot_df, on=['Platform', 'Year_Month'], how='left')
    return merged_df


# Main execution
if __name__ == "__main__":
    games_file = "data/cleaned_dataset.csv"
    sales_file = "data/Simpled Console Sales Database With Prices.csv"

    games_df, sales_df = load_and_preprocess_data(games_file, sales_file)
    sales_pivot_df = reshape_sales_data(sales_df)
    merged_df = merge_data(games_df, sales_pivot_df)

    # Save the merged dataset to a new CSV file
    merged_df.to_csv('output/merged_games_sales_data.csv', index=False)
    print("Merged dataset saved to 'merged_games_sales_data.csv'")
