import sqlite3
import pandas as pd

# Connect to SQLite database
conn = sqlite3.connect("cricsheet.db")

# Dictionary of 20 SQLite-compatible queries
queries = {
    "1_Total matches per format": """
        SELECT 'Test' AS format, COUNT(*) AS total_matches FROM test_matches
        UNION ALL
        SELECT 'ODI', COUNT(*) FROM odi_matches
        UNION ALL
        SELECT 'T20', COUNT(*) FROM t20_matches
        UNION ALL
        SELECT 'IPL', COUNT(*) FROM ipl_matches;
    """,

    "2_Top 10 venues": """
        SELECT venue, COUNT(*) AS total_matches
        FROM (
            SELECT venue FROM test_matches
            UNION ALL SELECT venue FROM odi_matches
            UNION ALL SELECT venue FROM t20_matches
            UNION ALL SELECT venue FROM ipl_matches
        )
        GROUP BY venue
        ORDER BY total_matches DESC
        LIMIT 10;
    """,

    "3_Top 10 teams by total wins": """
        SELECT winner AS team, COUNT(*) AS wins
        FROM (
            SELECT winner FROM test_matches
            UNION ALL SELECT winner FROM odi_matches
            UNION ALL SELECT winner FROM t20_matches
            UNION ALL SELECT winner FROM ipl_matches
        )
        WHERE winner IS NOT NULL
        GROUP BY winner
        ORDER BY wins DESC
        LIMIT 10;
    """,

    "4_Top team per format": """
        SELECT format, winner, wins
        FROM (
            SELECT 'Test' AS format, winner, COUNT(*) AS wins
            FROM test_matches
            WHERE winner IS NOT NULL
            GROUP BY winner
            UNION ALL
            SELECT 'ODI', winner, COUNT(*)
            FROM odi_matches
            WHERE winner IS NOT NULL
            GROUP BY winner
            UNION ALL
            SELECT 'T20', winner, COUNT(*)
            FROM t20_matches
            WHERE winner IS NOT NULL
            GROUP BY winner
            UNION ALL
            SELECT 'IPL', winner, COUNT(*)
            FROM ipl_matches
            WHERE winner IS NOT NULL
            GROUP BY winner
        ) AS all_formats
        WHERE wins = (
            SELECT MAX(wins) FROM (
                SELECT COUNT(*) AS wins FROM test_matches GROUP BY winner
                UNION ALL
                SELECT COUNT(*) FROM odi_matches GROUP BY winner
                UNION ALL
                SELECT COUNT(*) FROM t20_matches GROUP BY winner
                UNION ALL
                SELECT COUNT(*) FROM ipl_matches GROUP BY winner
            )
        )
    """,

    "5_Average winning margin in ODIs": """
        SELECT AVG(margin_runs) AS avg_run_margin
        FROM odi_matches
        WHERE margin_runs IS NOT NULL;
    """,

    "6_Closest ODI wins (narrowest margin)": """
        SELECT match_id, teams, winner, margin_runs
        FROM odi_matches
        WHERE margin_runs IS NOT NULL
        ORDER BY margin_runs ASC
        LIMIT 10;
    """,

    "7_Most frequent Player of the Match in T20": """
        SELECT player_of_match, COUNT(*) AS awards
        FROM t20_matches
        WHERE player_of_match IS NOT NULL
        GROUP BY player_of_match
        ORDER BY awards DESC
        LIMIT 10;
    """,

    "8_Most common toss winner in Tests": """
        SELECT toss_winner, COUNT(*) AS toss_wins
        FROM test_matches
        WHERE toss_winner IS NOT NULL
        GROUP BY toss_winner
        ORDER BY toss_wins DESC
        LIMIT 10;
    """,

    "9_Toss decision stats in ODIs": """
        SELECT toss_decision, COUNT(*) AS count
        FROM odi_matches
        GROUP BY toss_decision;
    """,

    "10_Most popular cities hosting T20": """
        SELECT city, COUNT(*) AS matches
        FROM t20_matches
        WHERE city IS NOT NULL
        GROUP BY city
        ORDER BY matches DESC
        LIMIT 10;
    """,

    "11_Team with most toss wins in IPL": """
        SELECT toss_winner, COUNT(*) AS toss_wins
        FROM ipl_matches
        WHERE toss_winner IS NOT NULL
        GROUP BY toss_winner
        ORDER BY toss_wins DESC
        LIMIT 10;
    """,

    "12_Number of matches per season (ODI)": """
        SELECT season, COUNT(*) AS total_matches
        FROM odi_matches
        GROUP BY season
        ORDER BY season;
    """,

    "13_Total matches per team in IPL": """
        SELECT team, COUNT(*) AS matches
        FROM (
            SELECT winner AS team FROM ipl_matches
            UNION ALL
            SELECT toss_winner FROM ipl_matches
        )
        WHERE team IS NOT NULL
        GROUP BY team
        ORDER BY matches DESC;
    """,

    "14_Teams with most wins by wickets (ODIs)": """
        SELECT winner, COUNT(*) AS wins_by_wickets
        FROM odi_matches
        WHERE margin_wickets IS NOT NULL
        GROUP BY winner
        ORDER BY wins_by_wickets DESC
        LIMIT 10;
    """,

    "15_Highest margin wins in Tests": """
        SELECT match_id, teams, winner, margin_runs
        FROM test_matches
        WHERE margin_runs IS NOT NULL
        ORDER BY margin_runs DESC
        LIMIT 10;
    """,

    "16_Player with most Player of the Match awards in IPL": """
        SELECT player_of_match, COUNT(*) AS awards
        FROM ipl_matches
        WHERE player_of_match IS NOT NULL
        GROUP BY player_of_match
        ORDER BY awards DESC
        LIMIT 10;
    """,

    "17_Team winning after toss in T20": """
        SELECT toss_winner, COUNT(*) AS total_toss_wins,
               SUM(CASE WHEN toss_winner = winner THEN 1 ELSE 0 END) AS matches_won_after_toss
        FROM t20_matches
        GROUP BY toss_winner
        ORDER BY matches_won_after_toss DESC;
    """,

    "18_Win percentage for each team (ODI)": """
        SELECT winner AS team,
               COUNT(*) * 100.0 / (SELECT COUNT(*) FROM odi_matches) AS win_percentage
        FROM odi_matches
        WHERE winner IS NOT NULL
        GROUP BY winner
        ORDER BY win_percentage DESC
        LIMIT 10;
    """,

    "19_Top 10 neutral venues (all formats)": """
        SELECT venue, COUNT(*) AS matches
        FROM (
            SELECT venue FROM test_matches
            UNION ALL SELECT venue FROM odi_matches
            UNION ALL SELECT venue FROM t20_matches
        )
        GROUP BY venue
        ORDER BY matches DESC
        LIMIT 10;
    """,

    "20_Most active teams (all formats)": """
        SELECT team, COUNT(*) AS total_appearances
        FROM (
            SELECT winner AS team FROM test_matches
            UNION ALL SELECT winner FROM odi_matches
            UNION ALL SELECT winner FROM t20_matches
            UNION ALL SELECT winner FROM ipl_matches
            UNION ALL SELECT toss_winner FROM test_matches
            UNION ALL SELECT toss_winner FROM odi_matches
            UNION ALL SELECT toss_winner FROM t20_matches
            UNION ALL SELECT toss_winner FROM ipl_matches
        )
        WHERE team IS NOT NULL
        GROUP BY team
        ORDER BY total_appearances DESC
        LIMIT 10;
    """
}

# Execute each query and print results
for title, query in queries.items():
    print(f"\n🔹 {title}")
    df = pd.read_sql_query(query, conn)
    print(df, "\n")

# Optional: Export all results to Excel
with pd.ExcelWriter("cricsheet_analysis_report.xlsx") as writer:
    for title, query in queries.items():
        df = pd.read_sql_query(query, conn)
        # Excel sheet names max 31 chars
        df.to_excel(writer, sheet_name=title[:31], index=False)

print("✅ All SQL queries executed successfully!")
print("📊 Report saved as 'cricsheet_analysis_report.xlsx'")

# Close the connection
conn.close()
