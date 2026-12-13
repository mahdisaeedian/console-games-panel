import pandas as pd


def calculate_average_score(input_file, output_file):
    # Load dataset
    df = pd.read_csv(input_file)

    # Define score columns
    score_columns = ["Moby Score", "User Score", "Meta Score"]

    # Convert columns to numeric (forcing errors to NaN)
    for col in score_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Function to compute the average only on available values
    def compute_average(row):
        available_scores = [row[col] for col in score_columns if pd.notna(row[col])]
        return sum(available_scores) / len(available_scores) if available_scores else None

    # Apply the function to each row
    df["Average Score"] = df.apply(compute_average, axis=1)

    # Save updated dataset
    df.to_csv(output_file, index=False)

    print("Average scores calculated and saved to output file.")


# Run the function with your file names
input_file = "data/MobyMetaMissingRecordsDoneToAdd.csv"
output_file = "output/Score_average_updated_dataset_2.csv"
calculate_average_score(input_file, output_file)
