
import matplotlib.pyplot as plt


class IPLVisualizer:

    def __init__(self, analyzer):
        self.analyzer = analyzer

    # 1. Horizontal Bar Chart: Team Wins
    def team_wins_chart(self):
        team_data = self.analyzer.team_performance()

        # Sort teams by wins
        team_data = team_data.sort_values(
            by="Won",
            ascending=True
        )

        plt.figure(figsize=(12, 8))

        plt.barh(
            team_data["Team"],
            team_data["Won"]
        )

        plt.title("IPL Team Wins")
        plt.xlabel("Matches Won")
        plt.ylabel("Teams")

        plt.tight_layout()
        plt.show()

    # 2. Pie Chart: Toss Winner Match Result
    def toss_result_chart(self):
        toss_data = self.analyzer.toss_analysis()

        toss_won = toss_data["Toss winner also won"]
        toss_lost = toss_data["Toss winner lost"]

        values = [toss_won, toss_lost]

        labels = [
            "Toss Winner Won",
            "Toss Winner Lost"
        ]

        plt.figure(figsize=(9, 7))

        plt.pie(
            values,
            labels=None,
            autopct="%1.1f%%",
            startangle=90
        )

        plt.title("Toss Winner Match Result")

        plt.legend(
            labels,
            loc="center left",
            bbox_to_anchor=(1, 0.5)
        )

        plt.tight_layout()
        plt.show()

    # 3. Line Chart: Matches Per Season
    def matches_per_season_chart(self):
        season_data = (
            self.analyzer.df["season"]
            .value_counts()
            .sort_index()
        )

        plt.figure(figsize=(14, 7))

        plt.plot(
            season_data.index,
            season_data.values,
            marker="o"
        )

        plt.title("Matches Played Per IPL Season")
        plt.xlabel("Season")
        plt.ylabel("Number of Matches")

        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
