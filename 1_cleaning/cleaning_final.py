import pandas as pd
import numpy as np
import re
import logging
from langdetect import detect, DetectorFactory

# Ensure consistent results from langdetect
DetectorFactory.seed = 0

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Load the dataset from the Excel file
file_path = 'data/Final10JunClean.xlsx'  # Replace with your file path
df = pd.read_excel(file_path)

# Replace blank and empty cells with "(n/a)"
df.replace("", "(n/a)", inplace=True)
df.replace(np.nan, "(n/a)", inplace=True)
logging.info("Replaced blank and empty cells with '(n/a)'")


# Function to determine the type of column values
def determine_column_type(value):
    if isinstance(value, str):
        try:
            lang = detect(value)
        except:
            lang = "unknown"

        if re.match(r"^\d{4}-\d{2}-\d{2}$", value) or re.match(r"^\d{2}/\d{2}/\d{4}$", value):
            return "date", lang
        elif value.replace(".", "", 1).isdigit() and "." in value:
            return "float", lang
        elif value.isdigit():
            return "integer", lang
        elif re.match(r"^[a-zA-Z]+$", value):
            return "alphabet", lang
        elif re.match(r"[^\x00-\x7F]+", value):
            return "non-english", lang
        elif re.match(r"^[,\-_/\s]+$", value):
            return "common_special_characters", lang
        else:
            return "other_characters", lang
    elif isinstance(value, int):
        return "integer", "n/a"
    elif isinstance(value, float):
        return "float", "n/a"
    else:
        return "unknown", "n/a"


# Analyze each column
report = []
columns = df.columns

for col in columns:
    logging.info(f"Processing column: {col}")
    col_info = {
        "Information": col,
        "Total Values": len(df[col]),
        "Dates": 0,
        "Integers": 0,
        "Floats": 0,
        "Alphabets": 0,
        "Non-English": 0,
        "Common Special Characters": 0,
        "Other Characters": 0,
        "Unknown": 0,
        "Language Detected": {}
    }

    for idx, value in enumerate(df[col]):
        if idx % 100 == 0:  # Log every 100 rows to avoid too much logging
            logging.info(f"Processing row {idx} in column: {col}")
        value_type, lang = determine_column_type(value)
        if value_type in col_info:
            col_info[value_type + "s"] += 1
        else:
            col_info["Other Characters"] += 1

        if lang in col_info["Language Detected"]:
            col_info["Language Detected"][lang] += 1
        else:
            col_info["Language Detected"][lang] = 1

    report.append(col_info)
    logging.info(f"Finished processing column: {col}")

# Convert language detection to a string for better readability in CSV
for col_info in report:
    col_info["Language Detected"] = str(col_info["Language Detected"])

# Create a DataFrame for the report
report_df = pd.DataFrame(report)

# Save the report to a CSV file
report_df.to_csv('output/column_analysis_report.csv', index=False)
logging.info("Report generated and saved to column_analysis_report.csv")
