
import pandas as pd

from data_utils import clean_data
from analyzer import IPLAnalyzer
from visualizer import IPLVisualizer


def load_data():
    try:
        return pd.read_csv("matches.csv")

    except FileNotFoundError:
        print("Error: matches.csv file not found.")
        return None


def get_team_name(team_input):
    team_aliases = {
        "mi": "Mumbai Indians",
        "csk": "Chennai Super Kings",
        "rcb": "Royal Challengers Bangalore",
        "kkr": "Kolkata Knight Riders",
        "srh": "Sunrisers Hyderabad",
        "dc": "Delhi Capitals",
        "pbks": "Punjab Kings",
        "kxip": "Punjab Kings",
        "rr": "Rajasthan Royals",
        "gt": "Gujarat Titans",
        "lsg": "Lucknow Super Giants",
        "dd": "Delhi Capitals",
        "ddc": "Delhi Capitals"
    }

    team_input = team_input.strip().lower()

    if team_input in team_aliases:
        return team_aliases[team_input]

    # Match user input with actual team names
    all_teams = set(
        pd.concat([
            df_global["team1"],
            df_global["team2"]
        ]).dropna().unique()
    )

    for team in all_teams:
        if team.lower() == team_input:
            return team

    return team_input.title()


def show_analysis(analyzer):
    print("\n===== TEAM PERFORMANCE =====")
    team_data = analyzer.team_performance()
    print(team_data.to_string(index=False))

    print("\n===== TOSS ANALYSIS =====")
    toss_data = analyzer.toss_analysis()

    for key, value in toss_data.items():
        print(key, ":", value)

    print("\n===== VENUE ANALYSIS =====")
    venue_data = analyzer.venue_analysis()
    print(venue_data.to_string())

    print("\n===== TOP 10 PLAYERS OF THE MATCH =====")
    top_players = analyzer.top_players()
    print(top_players)


def head_to_head_menu(analyzer):
    print("\n===== HEAD-TO-HEAD ANALYSIS =====")

    team1_input = input(
        "Enter first team name or alias: "
    )

    team2_input = input(
        "Enter second team name or alias: "
    )

    team1 = get_team_name(team1_input)
    team2 = get_team_name(team2_input)

    if team1 == team2:
        print("Please enter two different teams.")
        return

    result = analyzer.head_to_head(team1, team2)

    print("\nResults:")

    for key, value in result.items():
        print(key, ":", value)


def save_report(analyzer):
    team_data = analyzer.team_performance()
    venue_data = analyzer.venue_analysis()
    top_players = analyzer.top_players()
    toss_data = analyzer.toss_analysis()

    # Save team performance as CSV
    team_data.to_csv(
        "team_performance.csv",
        index=False
    )

    # Save complete report as text
    with open("ipl_summary.txt", "w", encoding="utf-8") as file:

        file.write("IPL MATCH ANALYZER SUMMARY\n")
        file.write("=" * 35 + "\n\n")

        file.write("TEAM PERFORMANCE\n")
        file.write(team_data.to_string(index=False))
        file.write("\n\n")

        file.write("TOSS ANALYSIS\n")
        for key, value in toss_data.items():
            file.write(f"{key}: {value}\n")

        file.write("\nVENUE ANALYSIS\n")
        file.write(venue_data.to_string())
        file.write("\n\n")

        file.write("TOP 10 PLAYERS OF THE MATCH\n")
        file.write(top_players.to_string())
        file.write("\n")

    print("\nReport saved successfully!")
    print("Files created:")
    print("- team_performance.csv")
    print("- ipl_summary.txt")


def main():
    global df_global

    df = load_data()

    if df is None:
        return

    print("Original dataset shape:", df.shape)

    df = clean_data(df)
    df_global = df

    print("\nDataset cleaned successfully!")
    print("Cleaned dataset shape:", df.shape)

    print("\nMissing values after cleaning:")
    print(df.isnull().sum())

    print("\nFirst 5 cleaned rows:")
    print(df.head())

    analyzer = IPLAnalyzer(df)
    visualizer = IPLVisualizer(analyzer)

    show_analysis(analyzer)

    while True:
        print("\n========== IPL MATCH ANALYZER ==========")
        print("1. Show Team Performance")
        print("2. Show Toss Analysis")
        print("3. Show Venue Analysis")
        print("4. Show Top 10 Players")
        print("5. Head-to-Head Analysis")
        print("6. Show IPL Charts")
        print("7. Save Summary Report")
        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            print(analyzer.team_performance().to_string(index=False))

        elif choice == "2":
            toss_data = analyzer.toss_analysis()

            for key, value in toss_data.items():
                print(key, ":", value)

        elif choice == "3":
            print(analyzer.venue_analysis().to_string())

        elif choice == "4":
            print(analyzer.top_players())

        elif choice == "5":
            head_to_head_menu(analyzer)

        elif choice == "6":
            visualizer.show_all_charts()

        elif choice == "7":
            save_report(analyzer)

        elif choice == "8":
            print("Thank you for using IPL Match Analyzer!")
            break

        else:
            print("Invalid choice. Please enter 1 to 8.")


if __name__ == "__main__":
    df_global = pd.DataFrame()
    main()
