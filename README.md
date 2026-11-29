# Premier League Home Advantage, 2015/16 – 2024/25

A learning project to practise SQL and pandas. The question: does playing at home help, and what happened in 2020/21 when matches were played without fans?

## Findings

- Across 3,800 matches, home teams won 44.5% and away teams won 32.2%.
- In 2020/21 (no fans), the home win rate fell to 37.9%, down from an average of 45.2% in the other seasons.
- 2020/21 was the only season where away teams won more matches than home teams (153 vs 144).

![Home vs away win % by season](home_vs_away.png)

## Data

Match results from [football-data.co.uk](https://www.football-data.co.uk/englandm.php), 10 seasons, 380 matches each.

## What I did

- Downloaded the raw data with Python.
- Cleaned it with pandas (e.g. one season used a different date format).
- Built a SQLite database with three linked tables: `seasons`, `teams` and `matches`.
- Wrote SQL queries to count home wins, away wins and draws by season.
- Plotted the results with Matplotlib.

## What I learned

- How to design a database with primary and foreign keys.
- SQL basics: `SELECT`, `WHERE`, `GROUP BY`, `CASE` and `JOIN`.
- Cleaning messy real-world data before analysing it.

## Limitations

- 2019/20 was only partly played without fans, so its effect is diluted.
- Other things also changed in 2020/21 (e.g. a packed fixture list), so not all of the change is down to fans.
- Attendance data could test whether fuller stadiums give a bigger advantage.
