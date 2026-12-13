import pandas as pd
from datetime import datetime

# Function to parse dates in different formats
def parse_date(date_str):
    if isinstance(date_str, pd.Timestamp):
        return date_str
    if not isinstance(date_str, str):
        return None

    date_formats = ['%m/%d/%Y', '%m/%d/%y', '%d-%b-%y']
    for date_format in date_formats:
        try:
            return datetime.strptime(date_str, date_format)
        except ValueError:
            continue
    return None

# Function to calculate scores
def calculate_multihoming_scores(df_platform, platform_col, other_platforms_cols):
    output_data = []

    # Iterate over each unique date for the current platform
    unique_dates = df_platform[platform_col].dropna().unique()
    for date in unique_dates:
        games_on_date = df_platform[df_platform[platform_col] == date]
        total_games = len(games_on_date)

        # Initialize sets for tracking
        singlehome_games = set()
        multihome_same_set = set()
        multihome_notsame_set = set()
        multihome_both_set = set()
        multihome_later_set = set()

        for _, game_row in games_on_date.iterrows():
            game_id = game_row.name  # Use the index to identify the game
            platform_release_date = parse_date(game_row[platform_col])
            if not platform_release_date:
                continue

            release_dates_other_platforms = []
            for col in other_platforms_cols:
                date_str = game_row[col]
                if pd.notna(date_str):
                    date = parse_date(date_str)
                    if date:
                        release_dates_other_platforms.append(date)

            # Determine if the game is singlehome
            if len(release_dates_other_platforms) == 0:
                singlehome_games.add(game_id)
            else:
                # Flags to track if the game is multihome (Same) or (NotSame)
                is_multihome_same = False
                is_multihome_notsame = False
                is_multihome_both = False
                is_multihome_later = False

                for date_other_platform in release_dates_other_platforms:
                    if date_other_platform == platform_release_date:
                        is_multihome_same = True
                    elif date_other_platform < platform_release_date:
                        is_multihome_notsame = True
                    elif date_other_platform > platform_release_date:
                        is_multihome_later = True

                if is_multihome_same:
                    if not is_multihome_notsame:
                        multihome_same_set.add(game_id)
                if is_multihome_notsame:
                    if not is_multihome_same:
                        multihome_notsame_set.add(game_id)
                if is_multihome_same and is_multihome_notsame:
                    multihome_both_set.add(game_id)
                if is_multihome_later:
                    if not is_multihome_same and not is_multihome_notsame:
                        multihome_later_set.add(game_id)

        # Calculate scores
        total_singlehome = len(singlehome_games)
        total_multihome = len(multihome_same_set.union(multihome_notsame_set).union(multihome_both_set))
        multihome_same = len(multihome_same_set)
        multihome_notsame = len(multihome_notsame_set)
        multihome_same_and_notsame = len(multihome_both_set)
        multihome_later = len(multihome_later_set)
        total_multihome_combined = multihome_same + multihome_notsame + multihome_same_and_notsame

        # Append results to output data
        output_data.append(
            [platform_col, date.strftime('%Y-%m-%d'), total_games, total_singlehome, total_multihome,
             multihome_same, multihome_notsame, multihome_same_and_notsame,
             total_multihome_combined, multihome_later]
        )

    return output_data

# Function to process each platform and generate the desired output
def process_platforms(file_path, platforms_list):
    df = pd.read_excel(file_path, engine='openpyxl')

    all_output_data = []

    for platform in platforms_list:
        platform_col = f'{platform} Month-Year'

        if platform_col not in df.columns:
            print(f"Column {platform_col} not found in the dataset.")
            continue

        df_platform = df[[platform_col] + [f'{other_platform} Month-Year' for other_platform in platforms_list if other_platform != platform]].dropna(subset=[platform_col])
        output_data = calculate_multihoming_scores(df_platform, platform_col, [col for col in df_platform.columns if col != platform_col])
        all_output_data.extend(output_data)

    output_df = pd.DataFrame(all_output_data, columns=[
        'Platform', 'Date', 'Total Game', 'Singlehome game', 'Multihome game',
        'Multihome (Same)', 'Multihome (NotSame)', 'Multihome (Same&NotSame)',
        'TotalMultihome (Same&NotSame)', 'Multihome (Later)'
    ])

    output_file_path = file_path.replace('.xlsx', '_analysis_11Oct.csv')
    output_df.to_csv(output_file_path, index=False)
    print(f"Processed dataset saved to: {output_file_path}")

# Example usage:
platforms_list = [
    'PlayStation 5', 'Xbox Series', 'Nintendo Switch', 'PlayStation 4', 'Xbox One',
    'Nintendo WiiU', 'PlayStation Vita', 'Nintendo 3DS', 'Nintendo Wii',
    'PlayStation 3', 'Xbox 360', 'PSP', 'Nintendo DS'
]
file_path = 'data/13PlatformsDated_11Oct.xlsx'  # Update with your dataset path
process_platforms(file_path, platforms_list)
