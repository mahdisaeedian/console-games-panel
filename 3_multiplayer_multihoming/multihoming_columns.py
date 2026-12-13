import pandas as pd


def check_multi_homing_status(df, column):
    """
    Check if the values in the specified column contain a comma, are empty,
    or contain other values and write 'Yes', '(n/a)', or 'No' respectively.
    """

    def determine_status(value):
        if pd.isna(value) or str(value).strip() == '':
            return '(n/a)'
        elif ',' in str(value):
            return 'Yes'
        else:
            return 'No'

    df['Multi-homing status updated'] = df[column].apply(determine_status)
    return df

# Load your dataset from an Excel file
df = pd.read_excel('data/Final10JunClean.xlsx')

# Specify the column to check
column_to_check = 'Platforms_Meta.1'

# Check the column and update the status
result_df = check_multi_homing_status(df, column_to_check)

# Save the result to a new Excel file if needed
result_df.to_excel('output/result_dataset_MultiHoming_Meta.xlsx', index=False)
