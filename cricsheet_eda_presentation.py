import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from pptx import Presentation
from pptx.util import Inches

# -------------------------------
# Load your cleaned match data
# -------------------------------
data_folder = r"D:\Cricsheet Match Data Analysis"
test_df = pd.read_csv(os.path.join(data_folder, "test_matches_summary.csv"))
odi_df = pd.read_csv(os.path.join(data_folder, "odi_matches_summary.csv"))
t20_df = pd.read_csv(os.path.join(data_folder, "t20_matches_summary.csv"))

# -------------------------------
# Create a folder to save figures
# -------------------------------
fig_folder = os.path.join(data_folder, "eda_figures")
os.makedirs(fig_folder, exist_ok=True)

# -------------------------------
# 1. Total matches per format
# -------------------------------
df_counts = pd.DataFrame({
    "Format": ["Test", "ODI", "T20"],
    "Matches": [len(test_df), len(odi_df), len(t20_df)]
})

plt.figure(figsize=(8,5))
sns.barplot(data=df_counts, x="Format", y="Matches", palette="viridis", dodge=False)
plt.title("Total Matches per Format")
plt.savefig(os.path.join(fig_folder, "1_total_matches_per_format.png"))
plt.close()

# -------------------------------
# 2. Top 10 venues
# -------------------------------
all_matches = pd.concat([test_df, odi_df, t20_df])
top_venues = all_matches['venue'].value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=top_venues.values, y=top_venues.index, palette="magma", dodge=False)
plt.title("Top 10 Venues by Matches")
plt.xlabel("Total Matches")
plt.ylabel("Venue")
plt.savefig(os.path.join(fig_folder, "2_top_venues.png"))
plt.close()

# -------------------------------
# 3. Top 10 players by Player of the Match awards (all formats)
# -------------------------------
players = all_matches['player_of_match'].dropna().str.split(", ")
players = players.explode()
top_players = players.value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=top_players.index, y=top_players.values, palette="cool", dodge=False)
plt.title("Top 10 Players by Player of the Match Awards")
plt.ylabel("Awards")
plt.xlabel("Player")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(fig_folder, "3_top_players.png"))
plt.close()

# -------------------------------
# 4. Top 10 IPL teams by total matches
# -------------------------------
ipl_df = pd.read_csv(os.path.join(data_folder, "ipl_matches_summary.csv"))
top_ipl = ipl_df['teams'].value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=top_ipl.index, y=top_ipl.values, palette="rocket", dodge=False)
plt.title("Top 10 IPL Teams by Total Matches")
plt.ylabel("Matches")
plt.xlabel("Team")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(fig_folder, "4_top_ipl_teams.png"))
plt.close()

# -------------------------------
# 5. Top 10 cities hosting matches
# -------------------------------
top_cities = all_matches['city'].value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=top_cities.values, y=top_cities.index, palette="viridis", dodge=False)
plt.title("Top 10 Cities Hosting Matches")
plt.xlabel("Matches")
plt.ylabel("City")
plt.tight_layout()
plt.savefig(os.path.join(fig_folder, "5_top_cities.png"))
plt.close()

# -------------------------------
# 6. Most frequent toss winner (ODI example)
# -------------------------------
toss_counts = odi_df['toss_winner'].value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=toss_counts.index, y=toss_counts.values, palette="magma", dodge=False)
plt.title("Most Frequent Toss Winners in ODIs")
plt.ylabel("Toss Wins")
plt.xlabel("Team")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(fig_folder, "6_toss_winners_odi.png"))
plt.close()

# -------------------------------
# 7. Average winning margin in ODIs
# -------------------------------
avg_margin = odi_df['margin_runs'].mean()
plt.figure(figsize=(6,4))
plt.bar(["ODI Avg Margin"], [avg_margin], color="skyblue")
plt.title("Average Winning Margin in ODIs")
plt.ylabel("Runs")
plt.savefig(os.path.join(fig_folder, "7_avg_margin_odi.png"))
plt.close()

# -------------------------------
# 8. Closest ODI wins (narrowest margin)
# -------------------------------
closest_odis = odi_df.nsmallest(10, 'margin_runs')
plt.figure(figsize=(10,6))
sns.barplot(x=closest_odis['margin_runs'], y=closest_odis['teams'], palette="viridis", dodge=False)
plt.title("Top 10 Closest ODI Wins")
plt.xlabel("Margin Runs")
plt.ylabel("Teams")
plt.tight_layout()
plt.savefig(os.path.join(fig_folder, "8_closest_odi_wins.png"))
plt.close()

# -------------------------------
# 9. Win percentage for top 10 ODI teams
# -------------------------------
team_wins = odi_df.groupby('winner').size()
team_matches = pd.concat([odi_df['teams'].str.split(", ").explode().value_counts()])
win_percentage = (team_wins / team_matches * 100).sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=win_percentage.index, y=win_percentage.values, palette="cool", dodge=False)
plt.title("Top 10 ODI Teams by Win Percentage")
plt.ylabel("Win %")
plt.xlabel("Team")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(fig_folder, "9_win_percentage_odi.png"))
plt.close()

# -------------------------------
# 10. Plotly interactive example: Total matches per format
# -------------------------------
fig = px.pie(df_counts, names='Format', values='Matches', title="Matches per Format")
fig.write_html(os.path.join(fig_folder, "10_matches_per_format.html"))

# -------------------------------
# Create PowerPoint Presentation
# -------------------------------
prs = Presentation()
for fig_file in sorted(os.listdir(fig_folder)):
    if fig_file.endswith((".png", ".jpg")):
        slide = prs.slides.add_slide(prs.slide_layouts[5])  # Blank slide
        img_path = os.path.join(fig_folder, fig_file)
        slide.shapes.add_picture(img_path, Inches(1), Inches(1), width=Inches(8))
prs.save(os.path.join(data_folder, "Cricsheet_EDA_Presentation.pptx"))

print("✅ All visualizations created and presentation saved!")
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from pptx import Presentation
from pptx.util import Inches

# -------------------------------
# Load your cleaned match data
# -------------------------------
data_folder = r"D:\Cricsheet Match Data Analysis"
test_df = pd.read_csv(os.path.join(data_folder, "test_matches_summary.csv"))
odi_df = pd.read_csv(os.path.join(data_folder, "odi_matches_summary.csv"))
t20_df = pd.read_csv(os.path.join(data_folder, "t20_matches_summary.csv"))

# -------------------------------
# Create a folder to save figures
# -------------------------------
fig_folder = os.path.join(data_folder, "eda_figures")
os.makedirs(fig_folder, exist_ok=True)

# -------------------------------
# 1. Total matches per format
# -------------------------------
df_counts = pd.DataFrame({
    "Format": ["Test", "ODI", "T20"],
    "Matches": [len(test_df), len(odi_df), len(t20_df)]
})

plt.figure(figsize=(8,5))
sns.barplot(data=df_counts, x="Format", y="Matches", palette="viridis", dodge=False)
plt.title("Total Matches per Format")
plt.savefig(os.path.join(fig_folder, "1_total_matches_per_format.png"))
plt.close()

# -------------------------------
# 2. Top 10 venues
# -------------------------------
all_matches = pd.concat([test_df, odi_df, t20_df])
top_venues = all_matches['venue'].value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=top_venues.values, y=top_venues.index, palette="magma", dodge=False)
plt.title("Top 10 Venues by Matches")
plt.xlabel("Total Matches")
plt.ylabel("Venue")
plt.savefig(os.path.join(fig_folder, "2_top_venues.png"))
plt.close()

# -------------------------------
# 3. Top 10 players by Player of the Match awards (all formats)
# -------------------------------
players = all_matches['player_of_match'].dropna().str.split(", ")
players = players.explode()
top_players = players.value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=top_players.index, y=top_players.values, palette="cool", dodge=False)
plt.title("Top 10 Players by Player of the Match Awards")
plt.ylabel("Awards")
plt.xlabel("Player")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(fig_folder, "3_top_players.png"))
plt.close()

# -------------------------------
# 4. Top 10 IPL teams by total matches
# -------------------------------
ipl_df = pd.read_csv(os.path.join(data_folder, "ipl_matches_summary.csv"))
top_ipl = ipl_df['teams'].value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=top_ipl.index, y=top_ipl.values, palette="rocket", dodge=False)
plt.title("Top 10 IPL Teams by Total Matches")
plt.ylabel("Matches")
plt.xlabel("Team")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(fig_folder, "4_top_ipl_teams.png"))
plt.close()

# -------------------------------
# 5. Top 10 cities hosting matches
# -------------------------------
top_cities = all_matches['city'].value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=top_cities.values, y=top_cities.index, palette="viridis", dodge=False)
plt.title("Top 10 Cities Hosting Matches")
plt.xlabel("Matches")
plt.ylabel("City")
plt.tight_layout()
plt.savefig(os.path.join(fig_folder, "5_top_cities.png"))
plt.close()

# -------------------------------
# 6. Most frequent toss winner (ODI example)
# -------------------------------
toss_counts = odi_df['toss_winner'].value_counts().head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=toss_counts.index, y=toss_counts.values, palette="magma", dodge=False)
plt.title("Most Frequent Toss Winners in ODIs")
plt.ylabel("Toss Wins")
plt.xlabel("Team")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(fig_folder, "6_toss_winners_odi.png"))
plt.close()

# -------------------------------
# 7. Average winning margin in ODIs
# -------------------------------
avg_margin = odi_df['margin_runs'].mean()
plt.figure(figsize=(6,4))
plt.bar(["ODI Avg Margin"], [avg_margin], color="skyblue")
plt.title("Average Winning Margin in ODIs")
plt.ylabel("Runs")
plt.savefig(os.path.join(fig_folder, "7_avg_margin_odi.png"))
plt.close()

# -------------------------------
# 8. Closest ODI wins (narrowest margin)
# -------------------------------
closest_odis = odi_df.nsmallest(10, 'margin_runs')
plt.figure(figsize=(10,6))
sns.barplot(x=closest_odis['margin_runs'], y=closest_odis['teams'], palette="viridis", dodge=False)
plt.title("Top 10 Closest ODI Wins")
plt.xlabel("Margin Runs")
plt.ylabel("Teams")
plt.tight_layout()
plt.savefig(os.path.join(fig_folder, "8_closest_odi_wins.png"))
plt.close()

# -------------------------------
# 9. Win percentage for top 10 ODI teams
# -------------------------------
team_wins = odi_df.groupby('winner').size()
team_matches = pd.concat([odi_df['teams'].str.split(", ").explode().value_counts()])
win_percentage = (team_wins / team_matches * 100).sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))
sns.barplot(x=win_percentage.index, y=win_percentage.values, palette="cool", dodge=False)
plt.title("Top 10 ODI Teams by Win Percentage")
plt.ylabel("Win %")
plt.xlabel("Team")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(fig_folder, "9_win_percentage_odi.png"))
plt.close()

# -------------------------------
# 10. Plotly interactive example: Total matches per format
# -------------------------------
fig = px.pie(df_counts, names='Format', values='Matches', title="Matches per Format")
fig.write_html(os.path.join(fig_folder, "10_matches_per_format.html"))

# -------------------------------
# Create PowerPoint Presentation
# -------------------------------
prs = Presentation()
for fig_file in sorted(os.listdir(fig_folder)):
    if fig_file.endswith((".png", ".jpg")):
        slide = prs.slides.add_slide(prs.slide_layouts[5])  # Blank slide
        img_path = os.path.join(fig_folder, fig_file)
        slide.shapes.add_picture(img_path, Inches(1), Inches(1), width=Inches(8))
prs.save(os.path.join(data_folder, "Cricsheet_EDA_Presentation.pptx"))

print("✅ All visualizations created and presentation saved!")
