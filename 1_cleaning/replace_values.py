import pandas as pd

# Load Excel file
file_path = "data/MobyMetaErrorsClean.xlsx"  # Change this to your file path
df = pd.read_excel(file_path)

# Define replacements (modify this dictionary as needed)
replacements = {
    "é": "e",
    "&": "and",
    "@": "",
    "™": "",
    "©": "",
    " ": "-",  # Replace spaces with dashes
    "*":"",
    "ä":"a",
    "√ü":"ss",
    "_":"-",
    "Œ¥":"a",
    "√∏":"o",
    "œÄ":'pi',
    '-Å':"c",
    'Œª':'',
    "√¶":"ae",
    "≈Ç":"l",
    "[":"",
    "]":"",
    ";":"-",
    "?":"",
    '√¨':"i",
    "+":"-",
    '√§':'a',
    '-‚Äì':"",
    '√∂':'o',
    '¬≤':"-2",
    '√†':'a',
    'âœ':'o',
    '+':"-",
    "œà":'psi-',
    'œá':'x',
    '- ª ª ª-œâ- ª ª ª':'',
    '–æ':'o',
    '~':'',
    '‚Äò':'',
    '√º':'u',
    '‚Äô':'',
    '‚Ñ¢':'',
    '%':'',
    '¬Æ':'',
    '=':'',
    '--':'-',
    '¬°':'',
    'π':'pi',
    ':':'-',
    'Œ≤':'??',
    '$':'s',
    '#':'',
    '‚aì':'',

}

# Replace characters safely (without regex issues)
for key, value in replacements.items():
    df['Actual Title'] = df['Actual Title'].astype(str).str.replace(key, value, regex=False)

# Save cleaned file
df.to_excel(file_path, index=False)

print("Replacements applied and saved!")
