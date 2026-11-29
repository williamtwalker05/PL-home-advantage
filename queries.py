import pandas as pd
import sqlite3

conn = sqlite3.connect("premier_league.db")

query = """
SELECT COUNT(*) AS matches
FROM matches
WHERE home_goals > away_goals;
"""

print(pd.read_sql(query, conn))

query = """
SELECT COUNT(*) AS matches
FROM matches
WHERE home_goals < away_goals;
"""

print(pd.read_sql(query, conn))

query = """
SELECT COUNT(*) AS matches
FROM matches
WHERE home_goals = away_goals;
"""

print(pd.read_sql(query, conn))

query = """
SELECT season_id,
COUNT(*) AS matches,
SUM(CASE WHEN home_goals > away_goals THEN 1 ELSE 0 END) AS home_wins,
SUM(CASE WHEN home_goals = away_goals THEN 1 ELSE 0 END) AS draws,
SUM(CASE WHEN home_goals < away_goals THEN 1 ELSE 0 END) AS away_wins
FROM matches
GROUP BY season_id;
"""
print(pd.read_sql(query, conn))




    
