import pandas as pd

batting_data = {
    "match_id": [1, 1, 2, 2, 3, 3, 4, 4, 5, 5],
    "player": ["Virat", "Rohit", "Gill", "Ruturaj", "Virat", "Gill", "Rohit", "Surya", "Ruturaj", "Surya"],
    "team": ["RCB", "MI", "GT", "CSK", "RCB", "GT", "MI", "MI", "CSK", "MI"],
    "runs": [72, 45, 68, 30, 54, 41, 82, 58, 63, 25],
    "balls": [48, 31, 44, 28, 35, 34, 46, 29, 42, 20],
    "fours": [7, 5, 6, 3, 5, 4, 8, 6, 6, 2],
    "sixes": [3, 2, 2, 1, 2, 1, 4, 3, 2, 1]
}

match_data = {
    "match_id": [1, 2, 3, 4, 5],
    "toss_winner": ["RCB", "CSK", "GT", "MI", "CSK"],
    "toss_decision": ["chase", "bat", "chase", "chase", "bat"],
    "match_winner": ["RCB", "GT", "RCB", "MI", "CSK"]
}

batting_df = pd.DataFrame(batting_data)
matches_df = pd.DataFrame(match_data)

batting_df["strike_rate"] = ((batting_df["runs"] / batting_df["balls"]) * 100).round(2)
batting_df["boundary_runs"] = (batting_df["fours"] * 4) + (batting_df["sixes"] * 6)
batting_df["boundary_pct"] = ((batting_df["boundary_runs"] / batting_df["runs"]) * 100).round(2)
batting_df["high_impact"] = (batting_df["runs"] >= 50) & (batting_df["strike_rate"] >= 140)

matches_df["toss_win_equals_match_win"] = matches_df["toss_winner"] == matches_df["match_winner"]

toss_summary = matches_df.groupby("toss_decision").agg(
    matches=("match_id", "count"),
    toss_winners_won=("toss_win_equals_match_win", "sum"),
    win_rate_pct=("toss_win_equals_match_win", lambda x: (x.mean() * 100).round(2))
).reset_index()

merged_df = batting_df.merge(matches_df[["match_id", "match_winner"]], on="match_id", how="left")
merged_df["won_match"] = merged_df["team"] == merged_df["match_winner"]

batter_leaderboard = merged_df.groupby(["player", "team"]).agg(
    innings=("match_id", "count"),
    total_runs=("runs", "sum"),
    avg_strike_rate=("strike_rate", "mean"),
    high_impact_knocks=("high_impact", "sum"),
    wins=("won_match", "sum")
).reset_index()

batter_leaderboard["avg_strike_rate"] = batter_leaderboard["avg_strike_rate"].round(2)
batter_leaderboard = batter_leaderboard.sort_values(
    by=["total_runs", "avg_strike_rate"],
    ascending=[False, False]
).reset_index(drop=True)

print("Batting Performance Details:")
print(batting_df[["match_id", "player", "team", "runs", "strike_rate", "boundary_pct", "high_impact"]])

print("\nToss Decision Win Rate:")
print(toss_summary)

print("\nBatter Leaderboard:")
print(batter_leaderboard)
