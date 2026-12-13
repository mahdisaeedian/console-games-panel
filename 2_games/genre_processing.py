import pandas as pd
from collections import Counter

# Step 1: Read the CSV file with encoding handling and specify dtype to avoid DtypeWarning
file_path = 'data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv'
try:
    df = pd.read_csv(file_path, encoding='utf-8', dtype=str)
except UnicodeDecodeError:
    df = pd.read_csv(file_path, encoding='latin1', dtype=str)

# Check if the required columns exist
required_columns = ['Number', 'Game Title', 'Moby_Genres_Clean', 'Meta_Genres_Clean']
if not all(column in df.columns for column in required_columns):
    print(f"Error: One or more required columns {required_columns} are missing from the CSV.")
    exit(1)

# Step 2: Extract the relevant columns
df = df[required_columns]

# Step 3: Handle NaN values in genre columns by filling them with an empty string
df['Moby_Genres_Clean'] = df['Moby_Genres_Clean'].fillna('')
df['Meta_Genres_Clean'] = df['Meta_Genres_Clean'].fillna('')

# Step 4: Split the genres columns
df['Moby Genres List'] = df['Moby_Genres_Clean'].str.split(',').apply(
    lambda x: [genre.strip() for genre in x if genre.strip()])
df['Meta Genres List'] = df['Meta_Genres_Clean'].str.split(',').apply(
    lambda x: [genre.strip() for genre in x if genre.strip()])

# Step 5: Combine all genres
df['Total Genres'] = df['Moby Genres List'] + df['Meta Genres List']


# Step 6: Identify and remove duplicated genres, keeping only one occurrence
def process_genres(genres_list):
    genre_count = {}
    new_genres = []
    duplicated_genres = []

    for genre in genres_list:
        if genre in genre_count:
            genre_count[genre] += 1
            duplicated_genres.append(genre)
        else:
            genre_count[genre] = 1
            new_genres.append(genre)

    return new_genres, duplicated_genres


df['New Genres'], df['Duplicated Genres'] = zip(*df['Total Genres'].apply(process_genres))

# Step 7: Count the number of genres
df['Number of Moby genres'] = df['Moby Genres List'].apply(len)
df['Number of Meta genres'] = df['Meta Genres List'].apply(len)
df['Number of All genres'] = df['Total Genres'].apply(len)
df['Number of New Genres'] = df['New Genres'].apply(len)

# Step 8: Convert list columns to strings without square brackets
df['Total Genres'] = df['Total Genres'].apply(lambda x: ', '.join(x))
df['New Genres'] = df['New Genres'].apply(lambda x: ', '.join(x))
df['Duplicated Genres'] = df['Duplicated Genres'].apply(lambda x: ', '.join(x))

# Step 9: Create separate columns for each genre in both Moby and Meta lists
max_genres = 10
for i in range(max_genres):
    df[f'Moby Genre No{i + 1}'] = df['Moby Genres List'].apply(lambda x: x[i] if i < len(x) else '')
    df[f'Meta Genre No{i + 1}'] = df['Meta Genres List'].apply(lambda x: x[i] if i < len(x) else '')

# Step 10: Select the required columns and order
output_columns = ["Number", 'Game Title',
                  'Moby_Genres_Clean', 'Number of Moby genres'] + [f'Moby Genre No{i + 1}' for i in range(max_genres)] + \
                 ['Meta_Genres_Clean', 'Number of Meta genres'] + [f'Meta Genre No{i + 1}' for i in range(max_genres)] + \
                 ['Total Genres', 'Number of All genres', 'New Genres', 'Number of New Genres', 'Duplicated Genres']
df_output = df[output_columns]

# Save the processed data to a new CSV file
output_file_path = 'output/Processed_Final_Genres.csv'
df_output.to_csv(output_file_path, index=False)

print(f"Data processed and saved to {output_file_path}")

# Step 11: Count the occurrences of each genre in the New Genres column, ignoring empty cells
all_genres = df['New Genres'].str.split(', ').explode()
all_genres = all_genres[all_genres != '']  # Filter out empty cells

genre_counts = Counter(all_genres)

# Step 12: Create a DataFrame from the genre counts
genre_counts_df = pd.DataFrame(genre_counts.items(), columns=['Genre', 'Occurrences'])

# Save the genre counts to a new CSV file
genre_counts_file_path = 'data/Genre_Occurrences.csv'
genre_counts_df.to_csv(genre_counts_file_path, index=False)

print(f"Genre occurrences saved to {genre_counts_file_path}")
