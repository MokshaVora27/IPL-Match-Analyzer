
import pandas as pd


def clean_data(df):
    df = df.copy()

    # Remove extra spaces from text columns
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].str.strip()

    # Standardize team names
    team_aliases = {
        "Delhi Daredevils": "Delhi Capitals",
        "Kings XI Punjab": "Punjab Kings",
        "Rising Pune Supergiant": "Rising Pune Supergiants",
        "Royal Challengers Bengaluru": "Royal Challengers Bangalore"
    }

    team_columns = [
        "team1",
        "team2",
        "toss_winner",
        "winner"
    ]

    for column in team_columns:
        df[column] = df[column].replace(team_aliases)

    # Standardize venue names
    venue_aliases = {
        "Wankhede Stadium, Mumbai": "Wankhede Stadium",
        "Eden Gardens, Kolkata": "Eden Gardens",
        "Feroz Shah Kotla": "Arun Jaitley Stadium",
        "Arun Jaitley Stadium, Delhi": "Arun Jaitley Stadium",
        "M Chinnaswamy Stadium, Bengaluru": "M Chinnaswamy Stadium",
        "M.Chinnaswamy Stadium": "M Chinnaswamy Stadium",
        "MA Chidambaram Stadium": "MA Chidambaram Stadium, Chepauk",
        "MA Chidambaram Stadium, Chepauk, Chennai":
            "MA Chidambaram Stadium, Chepauk",
        "Rajiv Gandhi International Stadium":
            "Rajiv Gandhi International Stadium, Uppal",
        "Rajiv Gandhi International Stadium, Uppal, Hyderabad":
            "Rajiv Gandhi International Stadium, Uppal",
        "Dr DY Patil Sports Academy":
            "Dr DY Patil Sports Academy, Mumbai",
        "Sawai Mansingh Stadium, Jaipur":
            "Sawai Mansingh Stadium",
        "Punjab Cricket Association IS Bindra Stadium":
            "Punjab Cricket Association IS Bindra Stadium, Mohali",
        "Punjab Cricket Association IS Bindra Stadium, Mohali, Chandigarh":
            "Punjab Cricket Association IS Bindra Stadium, Mohali",
        "Himachal Pradesh Cricket Association Stadium":
            "Himachal Pradesh Cricket Association Stadium, Dharamsala",
        "Dr. Y.S. Rajasekhara Reddy ACA-VDCA Cricket Stadium":
            "Dr. Y.S. Rajasekhara Reddy ACA-VDCA Cricket Stadium, Visakhapatnam",
        "Sardar Patel Stadium, Motera":
            "Narendra Modi Stadium, Ahmedabad"
    }

    df["venue"] = df["venue"].replace(venue_aliases)

    # Replace missing text values
    text_columns = [
        "city",
        "player_of_match",
        "method",
        "result"
    ]

    for column in text_columns:
        df[column] = df[column].fillna("Unknown")

    # Keep missing winners as Unknown
    df["winner"] = df["winner"].fillna("Unknown")

    # Replace missing numeric values
    numeric_columns = [
        "result_margin",
        "target_runs",
        "target_overs"
    ]

    for column in numeric_columns:
        df[column] = df[column].fillna(0)

    # Convert date column
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    return df
