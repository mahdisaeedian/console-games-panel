import pandas as pd
import logging

# Set up logging
logging.basicConfig(filename='merge_datasets.log', level=logging.INFO, format='%(asctime)s:%(levelname)s:%(message)s')

def main():
    # Specify data types for the columns that have mixed types
    dtype_spec = {
        'Number': str,  # Adjust the column name if 'Number' is not correct
        # Add more columns and their expected data types as needed
    }

    # Load the datasets with specified dtypes and low_memory=False
    logging.info('Loading dataset1.csv')
    df1 = pd.read_csv('data/Final13JunClean_1AugUpdate.csv', dtype=dtype_spec, low_memory=False)
    logging.info(f'Dataset1 columns: {df1.columns.tolist()}')

    logging.info('Loading dataset2.csv')
    df2 = pd.read_csv('data/Check 1.csv', dtype=dtype_spec, low_memory=False)
    logging.info(f'Dataset2 columns: {df2.columns.tolist()}')

    # Check if the merge key exists
    merge_key = 'Number'  # Update this if 'Number' is not the correct column name
    if merge_key not in df1.columns or merge_key not in df2.columns:
        logging.error(f'Merge key "{merge_key}" not found in both datasets.')
        raise KeyError(f'Merge key "{merge_key}" not found in both datasets.')

    # Merge the datasets on the specified column
    logging.info(f'Merging datasets on the column {merge_key}')
    merged_df = pd.merge(df1, df2, on=merge_key, how='inner')

    # Save the merged dataset to a new file
    logging.info('Saving merged dataset to merged_dataset.csv')
    merged_df.to_csv('output/merged_dataset.csv', index=False)

    # Find rows in df1 that are not in df2
    logging.info('Finding rows in dataset1.csv that are not in dataset2.csv')
    df1_excluded = df1[~df1[merge_key].isin(df2[merge_key])]
    df1_excluded.to_csv('output/excluded1.csv', index=False)
    logging.info('Saving excluded rows from dataset1.csv to excluded1.csv')

    # Find rows in df2 that are not in df1
    logging.info('Finding rows in dataset2.csv that are not in dataset1.csv')
    df2_excluded = df2[~df2[merge_key].isin(df1[merge_key])]
    df2_excluded.to_csv('output/excluded2.csv', index=False)
    logging.info('Saving excluded rows from dataset2.csv to excluded2.csv')

if __name__ == "__main__":
    main()
