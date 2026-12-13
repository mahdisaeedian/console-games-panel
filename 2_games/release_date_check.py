import pandas as pd
import datetime

# Define console release dates (year, month, day)
console_release_dates = {
    'PlayStation 5': datetime.date(2020, 11, 1),
    'Xbox Series': datetime.date(2020, 11, 1),
    'Nintendo Switch': datetime.date(2017, 3, 1),
    'PlayStation 4': datetime.date(2013, 11, 1),
    'Xbox One': datetime.date(2013, 11, 1),
    'Nintendo WiiU': datetime.date(2012, 11, 1),
    'PlayStation Vita': datetime.date(2011, 12, 1),
    'Nintendo 3DS': datetime.date(2011, 2, 1),
    'Nintendo Wii': datetime.date(2006, 11, 1),
    'PlayStation 3': datetime.date(2006, 11, 1),
    'Xbox 360': datetime.date(2005, 11, 1),
    'PSP': datetime.date(2004, 12, 1),
    'Nintendo DS': datetime.date(2004, 11, 1)
}

# Define console discontinuation dates (year, month, day)
console_discontinuation_dates = {
    'PlayStation 5': datetime.date(2024, 12, 30),
    'Xbox Series': datetime.date(2024, 12, 30),
    'Nintendo Switch': datetime.date(2024, 12, 30),
    'PlayStation 4': datetime.date(2024, 12, 30),
    'Xbox One': datetime.date(2022, 12, 30),
    'Nintendo WiiU': datetime.date(2017, 12, 30),
    'PlayStation Vita': datetime.date(2019, 12, 30),
    'Nintendo 3DS': datetime.date(2021, 12, 30),
    'Nintendo Wii': datetime.date(2015, 12, 30),
    'PlayStation 3': datetime.date(2017, 12, 30),
    'Xbox 360': datetime.date(2017, 12, 30),
    'PSP': datetime.date(2016, 12, 30),
    'Nintendo DS': datetime.date(2013, 12, 30)
}


def validate_release_dates(df):
    """
    Validates game release dates against console release and discontinuation dates

    Args:
        df: Pandas DataFrame containing game data with release date columns

    Returns:
        DataFrame with added validation flag columns
    """
    # Create a copy of the DataFrame to avoid modifying the original
    result_df = df.copy()

    # Iterate through each console
    for console in console_release_dates:
        column_name = f"{console} Release Date"
        flag_column = f"{console} Date Flag"

        if column_name in df.columns:
            # Initialize the flag column with 0 (correct dates)
            result_df[flag_column] = 0

            # Convert release date strings to datetime objects
            # Adjust the pd.to_datetime parameters according to your date format
            result_df[column_name] = pd.to_datetime(df[column_name], errors='coerce')

            # Get console release and discontinuation dates
            console_release = pd.Timestamp(console_release_dates[console])
            console_discontinuation = pd.Timestamp(console_discontinuation_dates[console])

            # Only check non-NA dates
            mask = ~result_df[column_name].isna()

            # Flag games with release dates before the console's release date (flag = 1)
            result_df.loc[mask & (result_df[column_name] < console_release), flag_column] = 1

            # Flag games with release dates after the console's discontinuation date (flag = 2)
            result_df.loc[mask & (result_df[column_name] > console_discontinuation), flag_column] = 2

            # Flag games with missing release dates (flag = -1, optional)
            # result_df.loc[result_df[column_name].isna(), flag_column] = -1

    return result_df


def main():
    # Load your dataset
    # Replace 'your_game_dataset.csv' with your actual file path
    try:
        df = pd.read_csv('data/13_Platforms_2006_2025_Dated_5.csv')

        # Validate release dates
        validated_df = validate_release_dates(df)

        # Save the results to a new CSV file
        validated_df.to_csv('output/validated_game_dataset.csv', index=False)

        # Print summary of validation results
        print("Validation Summary:")
        print("------------------")
        for console in console_release_dates:
            flag_column = f"{console} Date Flag"
            if flag_column in validated_df.columns:
                # Get counts for each type of issue
                before_release_count = (validated_df[flag_column] == 1).sum()
                after_discontinuation_count = (validated_df[flag_column] == 2).sum()
                total_count = (~validated_df[f"{console} Release Date"].isna()).sum()

                if total_count > 0:
                    print(f"\n{console}:")
                    print(f"  - Total games: {total_count}")
                    print(
                        f"  - Games before console release: {before_release_count} ({before_release_count / total_count:.2%})")
                    print(
                        f"  - Games after console discontinuation: {after_discontinuation_count} ({after_discontinuation_count / total_count:.2%})")

        print("\nValidation complete. Results saved to 'validated_game_dataset.csv'")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()