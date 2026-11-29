import pandas as pd
import sqlite3

season_codes = ["1516", "1617", "1718", "1819", "1920",
                "2021", "2122", "2223", "2324", "2425"]

columns = ["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "HS", "AS"]

all_seasons = []

for code in season_codes:
    df = pd.read_csv("data/raw/E0_" + code + ".csv", usecols=columns)

    if code == "1617":
        df["Date"] = pd.to_datetime(df["Date"], format="%d/%m/%y")
    else:
        df["Date"] = pd.to_datetime(df["Date"], format="%d/%m/%Y")

    df["Season"] = "20" + code[0:2] + "/" + code[2:4]

    all_seasons.append(df)

matches = pd.concat(all_seasons)

print("Total matches loaded:", len(matches))

team_names = sorted(matches["HomeTeam"].unique())
season_labels = sorted(matches["Season"].unique())

team_id = {}
number = 1
for name in team_names:
    team_id[name] = number
    number = number + 1

season_id = {}
number = 1
for label in season_labels:
    season_id[label] = number
    number = number + 1

teams_table = pd.DataFrame({"team_id": list(team_id.values()),
                            "team_name": list(team_id.keys())})

seasons_table = pd.DataFrame({"season_id": list(season_id.values()),
                              "label": list(season_id.keys())})

home_ids = []
away_ids = []
season_ids = []

for i in range(len(matches)):
    home_name = matches["HomeTeam"].iloc[i]
    away_name = matches["AwayTeam"].iloc[i]
    season = matches["Season"].iloc[i]

    home_ids.append(team_id[home_name])
    away_ids.append(team_id[away_name])
    season_ids.append(season_id[season])

matches_table = pd.DataFrame({
    "match_id": range(1, len(matches) + 1),
    "season_id": season_ids,
    "match_date": matches["Date"].dt.strftime("%Y-%m-%d").values,
    "home_team_id": home_ids,
    "away_team_id": away_ids,
    "home_goals": matches["FTHG"].values,
    "away_goals": matches["FTAG"].values,
    "home_shots": matches["HS"].values,
    "away_shots": matches["AS"].values,
})

conn = sqlite3.connect("premier_league.db")

conn.execute("DROP TABLE IF EXISTS matches")
conn.execute("DROP TABLE IF EXISTS teams")
conn.execute("DROP TABLE IF EXISTS seasons")

conn.execute("""
CREATE TABLE seasons (
    season_id INTEGER PRIMARY KEY,
    label     TEXT
)
""")

conn.execute("""
CREATE TABLE teams (
    team_id   INTEGER PRIMARY KEY,
    team_name TEXT
)
""")

conn.execute("""
CREATE TABLE matches (
    match_id     INTEGER PRIMARY KEY,
    season_id    INTEGER,
    match_date   TEXT,
    home_team_id INTEGER,
    away_team_id INTEGER,
    home_goals   INTEGER,
    away_goals   INTEGER,
    home_shots   INTEGER,
    away_shots   INTEGER,
    FOREIGN KEY (season_id)    REFERENCES seasons(season_id),
    FOREIGN KEY (home_team_id) REFERENCES teams(team_id),
    FOREIGN KEY (away_team_id) REFERENCES teams(team_id)
)
""")

seasons_table.to_sql("seasons", conn, if_exists="append", index=False)
teams_table.to_sql("teams", conn, if_exists="append", index=False)
matches_table.to_sql("matches", conn, if_exists="append", index=False)

conn.commit()

print(pd.read_sql("SELECT COUNT(*) FROM matches", conn))
print(pd.read_sql("SELECT * FROM teams", conn))

conn.close()