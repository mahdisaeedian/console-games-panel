import pandas as pd


def update_original_with_missing(original_file, missing_file, output_file, columns_to_update):
    # Load datasets
    original_df = pd.read_csv(original_file)
    missing_df = pd.read_csv(missing_file)
    log = []

    for _, missing_row in missing_df.iterrows():
        number = missing_row["Number"]
        if number in original_df["Number"].values:
            original_index = original_df[original_df["Number"] == number].index[0]

            for col in columns_to_update:
                original_value = original_df.at[original_index, col]
                missing_value = missing_row[col]

                if col == "Status":  # Always update Status column
                    original_df.at[original_index, col] = missing_value
                    log.append(f"Updated record {number}, column '{col}' with new value: {missing_value}")
                elif pd.isna(original_value) or original_value == "":
                    original_df.at[original_index, col] = missing_value
                    log.append(f"Updated record {number}, column '{col}' with new value: {missing_value}")
                else:
                    log.append(f"Record {number}, column '{col}' is not empty. Skipping update.")
        else:
            log.append(f"Record {number} not found in original dataset. Skipping.")

    # Save updated dataset
    original_df.to_csv(output_file, index=False)

    # Save logs
    with open("update_log.txt", "w") as log_file:
        for entry in log:
            log_file.write(entry + "\n")

    print("Update complete. Logs saved to update_log.txt")


# Run the function with your file names
original_file = "data/Game_Data_2025_Total_All_addon.csv"
missing_file = "data/MobyMetaMissingRecordsDoneToAdd.csv"
output_file = "output/updated_original.csv"

columns_to_update = ['Game Title',	'Actual Title',	'Release Date',	'Initial Release Date',	'Initial Platform',	'Other Platforms',	'All Platforms',
                     'Interested Platforms',	'Publisher',	'Developer',	'Genre',	'Business Model',	'Price',	'Multiplayer Options',
                     'Number of Offline Players',	'Number of Online Players',	'Number of Players Supported',	'Rank',	'Moby Score',	'Metascore',
                     'Meta Score',	'User Score','Average Score',	'Perspective',	'Visual',	'Gameplay',	'Interface',	'Setting',	'Narrative',
                     'Misc',	'Media Type',	'Price Threshold',	'Game URL',	'Complete Singlehome',	'List Singlehome', 'Totally Multihome',
                     'List Multihome',	'Online Mode',	'Offline Mode',	'Is Multiplayer',	'Single (Num)',	'Multi (Num)',	'Online (Num)',
                     'Total Online',	'Total Multi',	'Add-on']




update_original_with_missing(original_file, missing_file, output_file, columns_to_update)
