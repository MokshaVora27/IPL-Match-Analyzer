
import pandas as pd
import numpy as np


class IPLAnalyzer:

    def __init__(self, df):
        self.df = df.copy()

    def team_performance(self):
        all_matches = self.df
        valid_matches = self.df.dropna(subset=["winner"])

        teams = pd.unique(
            all_matches[["team1", "team2"]].values.ravel()
        )

        performance = []

        for team in teams:

            played = all_matches[
                (all_matches["team1"] == team) |
                (all_matches["team2"] == team)
            ].shape[0]

            valid_played = valid_matches[
                (valid_matches["team1"] == team) |
                (valid_matches["team2"] == team)
            ].shape[0]

            won = valid_matches[
                valid_matches["winner"] == team
            ].shape[0]

            win_percentage = (
                (won / valid_played) * 100
                if valid_played > 0 else 0
            )

            performance.append({
                "Team": team,
                "Played": played,
                "Won": won,
                "Win Percentage": round(win_percentage, 2)
            })

        result = pd.DataFrame(performance)

        return result.sort_values(
            by="Win Percentage",
            ascending=False
        )

    def toss_analysis(self):
        valid_matches = self.df.dropna(subset=["winner"])

        total_matches = len(valid_matches)

        toss_winner_won = (
            valid_matches["toss_winner"] == valid_matches["winner"]
        ).sum()

        toss_winner_lost = total_matches - toss_winner_won

        percentage = (
            (toss_winner_won / total_matches) * 100
            if total_matches > 0 else 0
        )

        return {
            "Total decided matches": total_matches,
            "Toss winner also won": toss_winner_won,
            "Toss winner lost": toss_winner_lost,
            "Toss winner win percentage": round(percentage, 2)
        }

    def venue_analysis(self):
        valid_matches = self.df.dropna(subset=["winner"])

        venue_data = valid_matches[
            valid_matches["result"].isin(["runs", "wickets"])
        ]

        result = venue_data.groupby(["venue", "result"]).size().unstack(fill_value=0)

        if "runs" not in result.columns:
            result["runs"] = 0

        if "wickets" not in result.columns:
            result["wickets"] = 0

        result = result.rename(columns={
            "runs": "Batting First Wins",
            "wickets": "Fielding First Wins"
        })

        return result.sort_values(
            by="Batting First Wins",
            ascending=False
        )

    def top_players(self):
        players = self.df[
            self.df["player_of_match"] != "Unknown"
        ]

        return players["player_of_match"].value_counts().head(10)

    def head_to_head(self, team1, team2):
        matches = self.df[
            (
                (self.df["team1"] == team1) &
                (self.df["team2"] == team2)
            ) |
            (
                (self.df["team1"] == team2) &
                (self.df["team2"] == team1)
            )
        ]

        total_matches = len(matches)

        team1_wins = len(
            matches[matches["winner"] == team1]
        )

        team2_wins = len(
            matches[matches["winner"] == team2]
        )

        no_result = len(
            matches[matches["winner"] == "Unknown"]
        )

        return {
            "Total Matches": total_matches,
            team1 + " Wins": team1_wins,
            team2 + " Wins": team2_wins,
            "No Result": no_result
        }
