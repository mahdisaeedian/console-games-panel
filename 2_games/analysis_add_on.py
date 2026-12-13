import pandas as pd


def add_addon_column(input_file, output_file):
    # Load dataset
    df = pd.read_csv(input_file)

    # Create the 'Add-On' column based on whether 'Add-on' is in the 'Genres' column
    df['Add-on'] = df['Genre'].astype(str).apply(lambda x: '1' if 'Add-on' in x else '0')

    # Save updated dataset
    df.to_csv(output_file, index=False)

    print("Add-On column added and saved to output file.")


# Run the function with your file names
input_file = "data/MobyMetaMissingRecordsDoneToAdd.csv"
output_file = "output/MobyMetaMissingRecordsDoneToAdd_addon.csv"
add_addon_column(input_file, output_file)
