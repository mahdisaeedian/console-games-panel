# Console games panel builder

The cleaning and merging steps that turn scraped game data (MobyGames, Metacritic and VGChartz) into two datasets for research on video game consoles:

- a **game-level dataset**: one row per game, with genres, platforms and their release dates, developer, publisher, scores, multiplayer and online features, and multihoming (how many consoles a game is on);
- a **platform-by-month panel** for home consoles from 2006 onwards, with games released, cumulative counts, quality, sociability, sales, prices and population by region.

The scripts were written one step at a time during the project, so each one reads the file the previous step produced. They are grouped by stage in the numbered folders.

## What is in this repository

| Script | What it does | Reads | Writes |
|---|---|---|---|
| `1_cleaning/cleaning_final.py` | Marks blank cells as (n/a), detects the language of text fields and writes a column-by-column report. | `data/Final10JunClean.xlsx` | `output/column_analysis_report.csv` |
| `1_cleaning/column_situation_check.py` | Similarity percentage between two text columns, such as titles from two sources. | `data/Integrated_Total_MobyMetaVG_SafeMode_Working_13-Sep.csv` | `output/A-B.csv` |
| `1_cleaning/columns_check.py` | Compares two columns (for example release dates from two sources) and adds a status column. | `data/Final10JunClean.xlsx` | `output/result_dataset_Release_Date_2.xlsx` |
| `1_cleaning/data_description.py` | Summary of every column: type, missing values, unique values. | `data/Final16may.csv` | see script |
| `1_cleaning/data_profile.py` | Correlation tables and charts for platform monthly scores and sales. | `data/platform_monthly_score_sale_17Sep.xlsx` | see script |
| `1_cleaning/date_correction.py` | Rebuilds a yyyy-mm release date from the earliest date in Other Platforms. | `data/Integrated_Total_MobyMetaVG_SafeMode_Working_ForDate.csv` | `output/corrected_dataset_with_yyyy_mm_format_7.csv` |
| `1_cleaning/decap.py` | Lower-cases the text in a sheet. | `data/VGMetaErrorsClean_2.xlsx` | see script |
| `1_cleaning/delete_duplicates.py` | Removes rows that repeat the same Actual Title. | `data/total17may.csv` | `output/total17maywd.csv` |
| `1_cleaning/frequencies.py` | Adds the frequency of each value next to every column. | `data/Final10JunClean.xlsx` | `output/frequencies.xlsx` |
| `1_cleaning/multi_clean.py` | Cleans comma-separated list cells: trims spaces, drops duplicates and blanks. | `data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv`, `data/occurrences_multiclean.csv` | `output/flaggedmulticlean.csv` |
| `1_cleaning/repeated_rows.py` | Finds repeated values in a column and how often they occur. | `data/Final16may.csv` | `output/repeated_values.csv`, `output/repeated_values_occurrences.csv` |
| `1_cleaning/replace_values.py` | Replaces broken characters using a replacement table you can edit. | `data/MobyMetaErrorsClean.xlsx` | see script |
| `1_cleaning/unconventional_values.py` | Flags rows that contain unusual characters. | `data/MobyMetaErrorsClean.xlsx` | see script |
| `1_cleaning/value_check.py` | Values of a chosen column and how often each appears. | `data/Final16may.csv` | see script |
| `2_games/add_on.py` | Flags games whose genres include Add-on. | `data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv` | `output/your_dataset_with_addon_column.csv` |
| `2_games/add_platform_check.py` | Adds one 0/1 column per platform. | `data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv` | `output/Processed_Platforms_With_Flags_5.csv` |
| `2_games/analysis_add_on.py` | Adds the Add-On flag to the records added later. | `data/MobyMetaMissingRecordsDoneToAdd.csv` | `output/MobyMetaMissingRecordsDoneToAdd_addon.csv` |
| `2_games/analysis_columns.py` | Lists every unique value in a comma-separated column. | `data/Game_Data_2025_Total_All.csv` | see script |
| `2_games/clean_13_platforms.py` | Cleans the 13-platform dataset and keeps dates inside each console's lifetime. | `data/13_Platforms_2006_2024_Dated.csv` | `output/cleaned_dataset.csv` |
| `2_games/corrected_date.py` | Same date fix as date_correction.py, for records added later. | `data/MobyMetaMissingRecordsDone.csv` | `output/corrected_dataset_with_yyyy_mm_format_9.csv` |
| `2_games/deduped.py` | Removes repeated platform names in Other Platforms. | `data/MobyMetaMissingRecordsDoneToAdd.csv` | `output/corrected_dataset_with_platforms_deduped_2.csv` |
| `2_games/developer_publisher.py` | Splits and cleans the developer and publisher fields. | `data/Final16may.csv` | `output/Developer_Publisher_Comparison.csv` |
| `2_games/eight_platforms.py` | Keeps games released on the 8 non-handheld consoles in the study. | `data/New_Game_Data_2025_Total_All.csv` | `output/Game_Data_2025_Total_All_EightPlatformVersion.csv` |
| `2_games/eight_platforms_multihoming.py` | Counts how many of the 8 consoles each game is on and flags multihoming. | `data/Game_Data_2025_Total_All_EightPlatformVersion.csv` | `output/game_8_platform_multihoming_analysis_1.csv` |
| `2_games/game_classifier.py` | Adds a column for every combination of platform abbreviations to classify games. | `data/Small_19Oct.xlsx` | `output/Small_19Oct_classified.xlsx` |
| `2_games/games_platforms.py` | Splits each game's platform list and counts the platforms. | `data/Final16may.csv` | `output/Processed_Final16may.xlsx` |
| `2_games/genre_processing.py` | Merges MobyGames and Metacritic genres into one list without duplicates and counts them. | `data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv`, `data/Genre_Occurrences.csv` | `output/Processed_Final_Genres.csv` |
| `2_games/non_handheld.py` | Classifies consoles as home, hybrid or handheld and removes handheld-only games. | `data/13_Platforms_2006_2025_Dated_5.csv` | `output/non_handheld_games_dataset.csv`, `output/removed_handheld_only_games.csv` |
| `2_games/platform_dating.py` | Adds a release date per platform for the 8-platform dataset. | `data/game_8_platform_analysed.csv` | `output/8_Platforms_2006_2025_Dated.csv` |
| `2_games/platform_filter.py` | Keeps only the platforms of interest in Other Platforms. | `data/13_Platforms_2006_2025_Dated_7.csv` | `output/13_Platforms_2006_2025_Dated_8.csv` |
| `2_games/platform_process.py` | Cleans platform names (drops notes in brackets) and counts occurrences. | `data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv`, `data/Platform_Occurrences.csv` | `output/Processed_Platforms.csv` |
| `2_games/quality_control.py` | Quality index from the average score (with a fallback value) and a ranked/not ranked flag. | `data/8_Platforms_2006_2025_Dated_with_Categories_only_8.csv` | `output/8_Platforms_2006_2025_Dated_with_Quality.csv` |
| `2_games/release_date_check.py` | Checks each release date against the console's launch and discontinuation dates. | `data/13_Platforms_2006_2025_Dated_5.csv` | `output/validated_game_dataset.csv` |
| `2_games/thirteen_platforms.py` | Adds a release-date column for each of 13 platforms, read from Other Platforms. | `data/13_Platforms_2006_2024.csv` | `output/13_Platforms_2006_2024_Dated.csv` |
| `3_multiplayer_multihoming/adding_multiplayer.py` | Joins multiplayer details to the main dataset and saves rows that did not match. | `data/Final13JunClean1AugUpdate.csv`, `data/multiplayerwithoutduplicates.csv`, `data/updated_large_dataset.csv` | `output/excluded1.csv`, `output/excluded2.csv` |
| `3_multiplayer_multihoming/connectivity.py` | Classifies each game's play modes (single, local, online) from multiplayer options and player counts. | `data/MobyMetaMissingRecordsDoneToAdd.csv` | `output/game_multiplayer_connectivity_analysis_2.csv` |
| `3_multiplayer_multihoming/multihoming.py` | Counts platforms per game after cleaning Other Platforms and writes multihoming measures. | `data/9_Platforms_2006_2025_Dated_1_with_Sociability.csv` | `output/game_8_platform_multihoming_analysis_5.csv` |
| `3_multiplayer_multihoming/multihoming_columns.py` | Checks the multihoming column and adds a status. | `data/Final10JunClean.xlsx` | `output/result_dataset_MultiHoming_Meta.xlsx` |
| `3_multiplayer_multihoming/multiplayer.py` | Same player-count processing for the records added later. | `data/MobyMetaMissingRecordsDoneToAdd.csv` | `output/MultiPlayerFalgged_2.csv` |
| `3_multiplayer_multihoming/multiplayer_check.py` | Cleans multiplayer option names and adds one flag per option. | `data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv` | `output/Processed_Multiplayer_Options_With_Flags.csv` |
| `3_multiplayer_multihoming/multiplayer_on_multihoming.py` | Puts games into 8 groups by player type, connectivity and multihoming. | `data/Only_8_Platforms_2006_2025_Dated.csv` | `output/8_Platforms_2006_2025_Dated_with_Categories_only_8.csv` |
| `3_multiplayer_multihoming/multiplayer_online.py` | Variant of the 8-group split used for the online-multiplayer measure. | `data/Only_8_Platforms_2006_2025_Dated.csv` | `output/8_Platforms_2006_2025_Dated_with_Categories_only_8.csv` |
| `3_multiplayer_multihoming/multiplayer_process.py` | Turns player counts (offline, online, minimum, maximum) into numeric columns and flags. | `data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv` | `output/Processed_Players_Flags_and_Stats_with_Number.csv` |
| `3_multiplayer_multihoming/sociability_index.py` | Sociability index from the multiplayer, online and multihoming flags, with three weighting versions. | `data/8_Platforms_2006_2025_Dated_with_Categories_only_8.csv` | `output/9_Platforms_2006_2025_Dated_1_with_Sociability_positive_mutlihome_weighted.csv` |
| `4_merging/average_score.py` | Average of the available score columns for each game. | `data/MobyMetaMissingRecordsDoneToAdd.csv` | `output/Score_average_updated_dataset_2.csv` |
| `4_merging/game_platform_sales.py` | Joins game-level data with monthly console sales and prices. | `data/cleaned_dataset.csv`, `data/Simpled Console Sales Database With Prices.csv` | `output/merged_games_sales_data.csv` |
| `4_merging/merge_datasets.py` | Merges two game datasets and saves the rows found in only one of them. | `data/Final13JunClean_1AugUpdate.csv`, `data/Check 1.csv` | `output/merged_dataset.csv`, `output/excluded1.csv`, `output/excluded2.csv` |
| `4_merging/merge_missing_records.py` | Adds the records collected later to the main dataset and logs the changes. | `data/Game_Data_2025_Total_All_addon.csv`, `data/MobyMetaMissingRecordsDoneToAdd.csv` | `output/updated_original.csv` |
| `4_merging/merge_moby_meta.py` | Merges MobyGames and Metacritic records. | `data/Final13JunClean1AugUpdate.csv`, `data/multiplayerwithoutduplicates.csv`, `data/updated_large_dataset2Aug.csv` | see script |
| `4_merging/population_sales_merge.py` | Joins monthly console sales with population by year and month. | `data/all_console_sales_2024.xlsx`, `data/monthly_population_Total.xlsx` | `output/output_file.xlsx` |
| `5_platform_level/data_imputation.py` | Compares imputation methods by simulating missing data at different rates. | see script | see script |
| `5_platform_level/game_counter.py` | Monthly and lifetime counts of games by attribute for the 8 non-handheld consoles. | `data/8_nonhandheld_by_month_and_lifetime_attributes_2006_2025.csv` | `output/8_nonhandheld_by_month_and_lifetime_attributes.csv` |
| `5_platform_level/game_to_platform.py` | Number of games released each month on each platform. | `data/8_Platforms_2006_2025_Dated_with_Categories_only_8.csv` | `output/8_platforms_games_released_by_month.csv` |
| `5_platform_level/integrated_platform_level.py` | Adds console generation, console type and lifetime sales. | `data/Sale_Pop_Integrated_2025.xlsx` | `output/Lifetime_sales.xlsx` |
| `5_platform_level/log_transform.py` | Adds natural-log columns for chosen variables. | `data/Lifetime_sales.xlsx` | `output/game_sales_ln.xlsx` |
| `5_platform_level/monthly_game_counter.py` | Same counts for the 13-platform dataset. | `data/13_Platforms_2006_2025_Dated.csv` | `output/games_by_month_with_attributes.csv` |
| `5_platform_level/platform_adoption.py` | Platform adoption per capita using the population sheets. | `data/13Platforms_Scores_15Oct.xlsx` | see script |
| `5_platform_level/platform_level.py` | Groups games by platform and month and runs first regressions. | `data/PlatformLevelClean.xlsx` | see script |
| `5_platform_level/platform_monthly_score.py` | Monthly score per platform from the games released up to each month. | `data/13PlatformsDated_11Oct.xlsx` | see script |
| `5_platform_level/population_by_region.py` | Monthly population for North America, Europe and Japan (2003 to 2025), interpolated from yearly figures, with a chart. | see script | `output/monthly_population_data_2.xlsx`, `output/population_viz.html` |
| `5_platform_level/sale_score_merge.py` | Joins adoption results with monthly game attributes by console, year and month. | `data/Corrected_Platform_Adoption_Results.xlsx`, `data/8_nonhandheld_by_month_and_lifetime_attributes_2006_2025.xlsx` | `output/merged_dataset_8_nonhandheld_Complete.xlsx` |
| `5_platform_level/yearly_lifetime.py` | Lifetime (cumulative) totals and their logs for chosen columns. | `data/PlatformLevel_Small_19Oct_classified.xlsx` | `output/LifeTime_PlatformLevel_Small_19Oct_classified.xlsx` |

`data/` is where you put input files and `output/` is where results go. Neither folder's contents are uploaded to GitHub.

## Requirements

- Python 3.10 or newer
- Install the packages: `pip install -r requirements.txt`

## Input data and where to get it

The starting point is the scraped data. See the `video-game-market-scrapers` repository for how the raw data was collected. Population figures for North America, Europe and Japan are typed into `5_platform_level/population_by_region.py`; replace them with figures from a source you trust. Monthly console sales come from VGChartz.

Each script names its input file near the top (for example `data/Integrated_Total_MobyMetaVG_SafeMode_Working.csv`). Put the files in `data/`, or change the name to match yours.

## How to run

Run the folders in order, and within each folder the scripts you need:

```bash
python 1_cleaning/cleaning_final.py
python 2_games/genre_processing.py
python 2_games/non_handheld.py
python 3_multiplayer_multihoming/multihoming.py
python 4_merging/merge_missing_records.py
python 5_platform_level/game_counter.py
```
Several outputs are inputs to the next stage. Copy them from `output/` into `data/` (or point the next script at `output/`).

## Sample input and output

The `samples/` folder shows what the files look like:

- `samples/input_integrated_games.csv`: first rows of the integrated game-level input
- `samples/output_8_platforms_with_categories.csv`: game-level output for the 8 home consoles
- `samples/output_platform_month_panel.csv`: first rows of the platform-by-month panel

## Notes

- Some file names inside the scripts carry the dates of the run they came from (for example `_19Oct`). They are only names; rename freely.

## Licence

MIT. See `LICENSE`.
