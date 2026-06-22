# ==========================================================
# INTRODUCTION TO APIs LAB
# COMPLETE REVISION + RUNNABLE VERSION
# ==========================================================
#
# Topics Covered:
# 1. Pandas as an API
# 2. REST APIs
# 3. NBA API
# 4. DataFrame Operations
# 5. Data Analysis
# 6. Data Visualization
#
# ==========================================================

# ----------------------------------------------------------
# IMPORT REQUIRED LIBRARIES
# ----------------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import requests

print("=" * 60)
print("INTRODUCTION TO APIs LAB")
print("=" * 60)

# ==========================================================
# PART 1 : PANDAS AS AN API
# ==========================================================

print("\nPART 1 : PANDAS API\n")

# Simple dictionary
data = {
    'a': [11, 21, 31],
    'b': [12, 22, 32]
}

# Create DataFrame object
# DataFrame acts as an instance of Pandas API

df = pd.DataFrame(data)

print("DataFrame:")
print(df)

# Display first rows
print("\nUsing head() method:")
print(df.head())

# Calculate average values
print("\nUsing mean() method:")
print(df.mean())

# ----------------------------------------------------------
# IMPORTANT:
#
# Pandas internally performs calculations.
# We only call methods.
#
# This is why Pandas is considered an API.
# ----------------------------------------------------------


# ==========================================================
# PART 2 : REST API CONCEPT
# ==========================================================

print("\n" + "=" * 60)
print("PART 2 : REST API CONCEPT")
print("=" * 60)

print("""
REST API FLOW

Client
   |
HTTP Request
   |
Server/API
   |
HTTP Response
   |
Client

Usually data is exchanged using JSON.
""")


# ==========================================================
# PART 3 : NBA API
# ==========================================================

print("\n" + "=" * 60)
print("PART 3 : NBA API")
print("=" * 60)

from nba_api.stats.static import teams

# ----------------------------------------------------------
# Function provided in lab
# Converts list of dictionaries into one dictionary
# ----------------------------------------------------------

def one_dict(list_dict):

    keys = list_dict[0].keys()

    output = {key: [] for key in keys}

    for dictionary in list_dict:
        for key, value in dictionary.items():
            output[key].append(value)

    return output


# ==========================================================
# GET ALL NBA TEAMS
# ==========================================================

nba_teams = teams.get_teams()

print("\nFirst NBA Team:")
print(nba_teams[0])

print("\nTotal Teams:", len(nba_teams))

# ----------------------------------------------------------
# Convert list of dictionaries into DataFrame
# ----------------------------------------------------------

teams_dictionary = one_dict(nba_teams)

df_teams = pd.DataFrame(teams_dictionary)

print("\nFirst 5 Teams:")
print(df_teams.head())


# ==========================================================
# FIND GOLDEN STATE WARRIORS
# ==========================================================

warriors = df_teams[
    df_teams["nickname"] == "Warriors"
]

print("\nGolden State Warriors Record:")
print(warriors)

# ----------------------------------------------------------
# Extract Warriors Team ID
# ----------------------------------------------------------

id_warriors = warriors[['id']].values[0][0]

print("\nWarriors Team ID:")
print(id_warriors)

# Expected Output:
# 1610612744


# ==========================================================
# PART 4 : DOWNLOAD GAME DATA
# ==========================================================

print("\n" + "=" * 60)
print("PART 4 : DOWNLOADING GAME DATA")
print("=" * 60)

url = "https://s3-api.us-geo.objectstorage.softlayer.net/cf-courses-data/CognitiveClass/PY0101EN/Chapter%205/Labs/Golden_State.pkl"

print("Downloading file...")

response = requests.get(url)

with open("Golden_State.pkl", "wb") as file:
    file.write(response.content)

print("Download Complete!")

# ----------------------------------------------------------
# Load pickle file into DataFrame
# ----------------------------------------------------------

games = pd.read_pickle("Golden_State.pkl")

print("\nFirst 5 Game Records:")
print(games.head())


# ==========================================================
# PART 5 : FILTER WARRIORS VS RAPTORS GAMES
# ==========================================================

print("\n" + "=" * 60)
print("PART 5 : FILTERING DATA")
print("=" * 60)

# ----------------------------------------------------------
# Home Games
#
# GSW vs TOR
#
# "vs" means Warriors played at home
# ----------------------------------------------------------

games_home = games[
    games['MATCHUP'] == 'GSW vs. TOR'
]

# ----------------------------------------------------------
# Away Games
#
# GSW @ TOR
#
# @ means Warriors played away
# ----------------------------------------------------------

games_away = games[
    games['MATCHUP'] == 'GSW @ TOR'
]

print("\nNumber of Home Games:")
print(len(games_home))

print("\nNumber of Away Games:")
print(len(games_away))


# ==========================================================
# PART 6 : ANALYSIS
# ==========================================================

print("\n" + "=" * 60)
print("PART 6 : PERFORMANCE ANALYSIS")
print("=" * 60)

# ----------------------------------------------------------
# PLUS_MINUS
#
# Positive = Warriors won
# Negative = Warriors lost
#
# Example:
# +5  -> Won by 5 points
# -3  -> Lost by 3 points
# ----------------------------------------------------------

home_average = games_home['PLUS_MINUS'].mean()

away_average = games_away['PLUS_MINUS'].mean()

print("\nAverage PLUS_MINUS (Home):")
print(home_average)

print("\nAverage PLUS_MINUS (Away):")
print(away_average)

# ----------------------------------------------------------
# Compare performances
# ----------------------------------------------------------

if home_average > away_average:
    print("\nCONCLUSION:")
    print("Warriors performed better at HOME.")
else:
    print("\nCONCLUSION:")
    print("Warriors performed better AWAY.")


# ==========================================================
# EXTRA ANALYSIS
# ==========================================================

print("\n" + "=" * 60)
print("EXTRA ANALYSIS")
print("=" * 60)

print("\nBest Home Game Margin:")
print(games_home['PLUS_MINUS'].max())

print("\nWorst Home Game Margin:")
print(games_home['PLUS_MINUS'].min())

print("\nBest Away Game Margin:")
print(games_away['PLUS_MINUS'].max())

print("\nWorst Away Game Margin:")
print(games_away['PLUS_MINUS'].min())


# ==========================================================
# PART 7 : VISUALIZATION
# ==========================================================

print("\n" + "=" * 60)
print("PART 7 : PLOTTING GRAPH")
print("=" * 60)

fig, ax = plt.subplots(figsize=(10, 5))

# Away Games Plot
games_away.plot(
    x='GAME_DATE',
    y='PLUS_MINUS',
    ax=ax
)

# Home Games Plot
games_home.plot(
    x='GAME_DATE',
    y='PLUS_MINUS',
    ax=ax
)

ax.set_title(
    "Golden State Warriors vs Toronto Raptors"
)

ax.set_xlabel("Game Date")

ax.set_ylabel("PLUS_MINUS")

ax.legend([
    "Away Games",
    "Home Games"
])

plt.show()

print("\nGraph Displayed Successfully!")

# ==========================================================
# END OF PROGRAM
# ==========================================================

print("\nLAB COMPLETED SUCCESSFULLY!")