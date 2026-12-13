import pandas as pd
import numpy as np


def filter_non_handheld_games():
    """
    Filters the dataset to include only games that are available on at least one
    non-handheld console (home console or hybrid console).
    """
    try:
        # Load the dataset
        df = pd.read_csv('data/13_Platforms_2006_2025_Dated_5.csv', low_memory=False)

        # Classify consoles as handheld, home, or hybrid
        console_types = {
            # Home consoles
            'PlayStation 5': 'home',
            'PlayStation 4': 'home',
            'PlayStation 3': 'home',
            'Xbox Series': 'home',
            'Xbox One': 'home',
            'Xbox 360': 'home',
            'Nintendo Wii': 'home',
            'Nintendo WiiU': 'home',

            # Hybrid console
            'Nintendo Switch': 'hybrid',

            # Handheld consoles
            'PlayStation Vita': 'handheld',
            'PSP': 'handheld',
            'Nintendo 3DS': 'handheld',
            'Nintendo DS': 'handheld'
        }

        # Get the console release date columns
        release_date_columns = []
        for console in console_types:
            col = f"{console} Release Date"
            if col in df.columns:
                release_date_columns.append((col, console))

        # Get the column name that contains game titles
        potential_title_columns = ['Game Title', 'Title', 'Name', 'Game Name']
        title_column = None
        for col in potential_title_columns:
            if col in df.columns:
                title_column = col
                break

        if not title_column:
            print("Could not find a column with game titles.")
            return

        # Count original number of games
        original_count = len(df)
        print(f"Original dataset: {original_count} games")

        # Create mask for games on non-handheld or hybrid consoles
        non_handheld_mask = pd.Series(False, index=df.index)

        for col, console in release_date_columns:
            if console_types[console] in ['home', 'hybrid']:
                # For each non-handheld console, add games that have a date
                has_date = df[col].notna()
                non_handheld_mask = non_handheld_mask | has_date

        # Apply the filter
        filtered_df = df[non_handheld_mask].copy()

        # Count how many games remain
        filtered_count = len(filtered_df)
        removed_count = original_count - filtered_count

        print(f"Filtered dataset: {filtered_count} games")
        print(f"Removed {removed_count} games ({removed_count / original_count:.2%} of original dataset)")

        # Generate a breakdown by console type
        console_stats = {}
        for col, console in release_date_columns:
            if console_types[console] == 'handheld':
                # Count games that are only on this handheld console
                only_on_this_handheld = (~non_handheld_mask) & df[col].notna()
                console_stats[console] = only_on_this_handheld.sum()

        print("\nBreakdown of removed games by handheld console:")
        for console, count in console_stats.items():
            print(f"{console}: {count} games exclusive to this platform")

        # Save the filtered dataset
        filtered_df.to_csv('output/non_handheld_games_dataset.csv', index=False)
        print("\nFiltered dataset saved to 'non_handheld_games_dataset.csv'")

        # Optional: Save list of removed games for reference
        removed_df = df[~non_handheld_mask]
        removed_df.to_csv('output/removed_handheld_only_games.csv', index=False)
        print("List of removed handheld-only games saved to 'removed_handheld_only_games.csv'")

    except Exception as e:
        print(f"Error: {str(e)}")


if __name__ == "__main__":
    filter_non_handheld_games()