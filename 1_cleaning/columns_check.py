import pandas as pd
import difflib


def similarity_label(a, b):
    """
    Determine the similarity label for two values based on predefined thresholds.
    """
    if pd.isna(a) and pd.isna(b):
        return 'NoData'
    if pd.isna(a):
        return 'FNA'
    if pd.isna(b):
        return 'SNA'

    ratio = difflib.SequenceMatcher(None, str(a), str(b)).ratio()

    if ratio >= 0.95:
        return '95Similar'
    elif 0.90 <= ratio < 0.95:
        return '90Similar'
    elif 0.80 <= ratio < 0.90:
        return '80Similar'
    elif 0.70 <= ratio < 0.80:
        return '70Similar'
    elif 0.60 <= ratio < 0.70:
        return '60Similar'
    elif 0.50 <= ratio < 0.60:
        return '50Similar'
    else:
        return 'different'


def compare_columns(df, col1, col2):
    """
    Compare two columns in a DataFrame and append a new column indicating the status.
    """
    if col1 not in df.columns or col2 not in df.columns:
        raise ValueError("One or both columns are not in the DataFrame.")

    if df[col1].dtype != df[col2].dtype:
        df['status'] = 'type issue'
    else:
        status = []
        for a, b in zip(df[col1], df[col2]):
            status.append(similarity_label(a, b))
        df['status'] = status
    return df

# Load your dataset from an Excel file
df = pd.read_excel('data/Final10JunClean.xlsx')

# Specify the columns to compare
column1 = 'Corrected Release Date'
column2 = 'Release Date_VG'

# Compare the columns and append the status column
result_df = compare_columns(df, column1, column2)

# Save the result to a new Excel file if needed
result_df.to_excel('output/result_dataset_Release_Date_2.xlsx', index=False)
