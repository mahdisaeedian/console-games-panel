import pandas as pd
import re

# Load dataset
df = pd.read_csv('data/MobyMetaMissingRecordsDoneToAdd.csv', low_memory=False)

# Fill missing values
df['Multiplayer Options'] = df['Multiplayer Options'].fillna('')
df['Number of Offline Players'] = df['Number of Offline Players'].fillna('')
df['Number of Online Players'] = df['Number of Online Players'].fillna('')
df['Number of Players Supported'] = df['Number of Players Supported'].fillna('')

# Define mode classifications
online_keywords = {
    'ARPANET', 'Internet', 'LAN', 'Infrastructure', 'NetBIOS',
    'Telnet', 'BBS', 'Minitel', 'Modem', 'Null-modem cable',
    'Online Option', 'Amazon Users', 'Monthly Subscription', 'Prestel'
}

offline_keywords = {
    'Hot Seat', 'Same', 'Split-Screen', 'Bluetooth', 'Ad Hoc',
    'PBM (Play-by-mail)', 'PBeM (Play-by-E-mail)', 'PLATO',
    'Multi-screen', 'Parallel Cable', 'Real-Time Multiplayer (Game Link Cable)',
    'Turn-Based Multiplayer (Game Link Cable)', 'MIDI'
}

# Analyze Multiplayer Options
def analyze_multiplayer_modes(options_str):
    options = [opt.strip() for opt in re.split(r',|/|;', str(options_str)) if opt.strip()]
    online = any(opt in online_keywords for opt in options)
    offline = any(opt in offline_keywords for opt in options)
    is_multiplayer = 1 if options else 0
    return int(online), int(offline), is_multiplayer

analysis = df['Multiplayer Options'].apply(analyze_multiplayer_modes)
df[['Online Mode', 'Offline Mode', 'Is Multiplayer']] = pd.DataFrame(analysis.tolist(), index=df.index)

# Analyze Player Count Columns
def parse_player_range(value):
    value = str(value).strip()
    if value == '' or value.lower() == 'nan':
        return 0
    # Match: "1 Player"
    if re.match(r'^1\s+Player$', value):
        return 1
    # Match ranges like "1-4 Players"
    match = re.match(r'(\d+)\s*[-+]*\s*(\d+)?', value)
    if match:
        min_players = int(match.group(1))
        max_players = int(match.group(2)) if match.group(2) else min_players
        return max(max_players, min_players)
    return 1  # fallback

# Single: 1 player only
df['Single (Num)'] = df['Number of Players Supported'].apply(lambda val: 1 if '1 Player' in str(val) else 0)

# Multi: more than 1 supported
df['Multi (Num)'] = df['Number of Players Supported'].apply(lambda val: 1 if parse_player_range(val) > 1 else 0)

# Online: if there’s a value in Number of Online Players
df['Online (Num)'] = df['Number of Online Players'].apply(lambda val: 1 if str(val).strip() else 0)

# Optional: drop helper columns if you want
# df.drop(columns=['Single (Num)'], inplace=True)

# Save final result
df.to_csv('output/game_multiplayer_connectivity_analysis_2.csv', index=False)

print("Multiplayer & connectivity analysis saved to 'game_multiplayer_connectivity_analysis.csv'")
