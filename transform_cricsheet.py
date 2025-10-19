import os
import json
import pandas as pd

# Folder containing extracted JSON files
json_folder = r"D:\Cricsheet Match Data Analysis\cricsheet_json"

# List to store match info
matches_data = []

# Loop through all JSON files
for file in os.listdir(json_folder):
    if file.endswith(".json"):
        with open(os.path.join(json_folder, file), 'r', encoding='utf-8') as f:
            match = json.load(f)
            info = match.get('info', {})

            # Extract match-level info
            match_summary = {
                "match_id": file.replace(".json", ""),
                "match_type": info.get("match_type"),
                "season": info.get("season"),
                "competition": info.get("competition", ""),  # <-- added
                "teams": ", ".join(info.get("teams", [])),
                "venue": info.get("venue"),
                "city": info.get("city"),
                "toss_winner": info.get("toss", {}).get("winner"),
                "toss_decision": info.get("toss", {}).get("decision"),
                "winner": info.get("outcome", {}).get("winner"),
                "margin_runs": info.get("outcome", {}).get("by", {}).get("runs"),
                "margin_wickets": info.get("outcome", {}).get("by", {}).get("wickets"),
                "player_of_match": ", ".join(info.get("player_of_match", []))
            }
            matches_data.append(match_summary)

# Convert to a single DataFrame
df_all_matches = pd.DataFrame(matches_data)

# Clean up missing or inconsistent data
df_all_matches['match_type'] = df_all_matches['match_type'].fillna("Unknown")
df_all_matches['competition'] = df_all_matches['competition'].fillna("")

# --- Create separate DataFrames ---
df_test = df_all_matches[df_all_matches['match_type'].str.lower() == 'test'].reset_index(drop=True)
df_odi = df_all_matches[df_all_matches['match_type'].str.lower() == 'odi'].reset_index(drop=True)
df_t20 = df_all_matches[df_all_matches['match_type'].str.lower() == 't20'].reset_index(drop=True)

# --- Detect IPL matches ---
# IPL games are T20 matches under "Indian Premier League" competition or IPL team names
ipl_team_keywords = [
    "Mumbai Indians", "Chennai Super Kings", "Royal Challengers", "Kolkata Knight Riders",
    "Delhi Capitals", "Punjab", "Rajasthan Royals", "Sunrisers", 
    "Lucknow Super Giants", "Gujarat Titans", "Deccan Chargers"
]

df_ipl = df_all_matches[
    (df_all_matches['competition'].str.contains("Indian Premier League", case=False, na=False)) |
    (df_all_matches['teams'].str.contains("|".join(ipl_team_keywords), case=False, na=False))
].reset_index(drop=True)

# --- Save to CSV ---
output_dir = r"D:\Cricsheet Match Data Analysis"
df_test.to_csv(os.path.join(output_dir, "test_matches_summary.csv"), index=False)
df_odi.to_csv(os.path.join(output_dir, "odi_matches_summary.csv"), index=False)
df_t20.to_csv(os.path.join(output_dir, "t20_matches_summary.csv"), index=False)
df_ipl.to_csv(os.path.join(output_dir, "ipl_matches_summary.csv"), index=False)

# --- Print Summary ---
print("✅ DataFrames created successfully!")
print(f"Test matches: {len(df_test)}")
print(f"ODI matches: {len(df_odi)}")
print(f"T20 matches: {len(df_t20)}")
print(f"IPL matches: {len(df_ipl)}")
