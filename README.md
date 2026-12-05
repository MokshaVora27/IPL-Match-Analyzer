# IPL Match Analyzer 🏏

A Python project that analyzes IPL match data to understand team performance, toss results, venue statistics, and player achievements.

## About the Project

The IPL Match Analyzer uses Python libraries to explore historical IPL match data and present useful information through a simple menu-driven program.

The project mainly focuses on understanding whether winning the toss has an impact on the match result.

## Dataset Overview

- **Dataset:** IPL Complete Dataset
- **File:** `matches.csv`
- **Total Matches:** 1,095
- **Columns:** 20
- **Seasons:** 2008–2024

The dataset contains information such as teams, toss decisions, match winners, venues, seasons, and Player of the Match awards.

## Data Cleaning

The dataset was cleaned and prepared before analysis.

- Checked for missing values
- Standardized team names
- Standardized venue names
- Handled matches without a winner
- Excluded matches without a winner when calculating win percentages

## Analysis

The project includes the following analysis:

- Team-wise wins and win percentage
- Toss winner match results
- Matches played at different venues
- Top 10 Players of the Match
- Head-to-head comparison between teams
- Matches played in each IPL season

### Toss Analysis

Out of 1,090 matches where a toss winner was available:

- Toss winner also won the match: **554 (50.83%)**
- Toss winner lost the match: **536 (49.17%)**

The results show that winning the toss alone does not guarantee winning the match.

## Visualizations

### 1. Total Wins by Each Team

A bar chart showing the total number of matches won by each team.

It helps compare team performance across the dataset.

### 2. Toss Winner Match Result

A pie chart showing how often the toss-winning team also won the match compared with how often it lost.

The chart shows a nearly equal split between both outcomes.

### 3. Total IPL Matches Played per Season

A line chart showing the number of matches played in each IPL season from 2008 to 2024.

It helps observe how the number of matches changed across seasons.

## Features

- View team performance
- Analyze toss results
- Analyze venue statistics
- Display the top 10 Players of the Match
- Compare two teams head-to-head
- Generate charts
- Save a summary report

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib

## Project Structure

```text
IPL-Match-Analyzer/
│
├── main.py
├── analyzer.py
├── data_utils.py
├── visualizer.py
├── report.py
├── matches.csv
├── team_performance.csv
├── ipl_summary.txt
└── README.md
```

## How to Run

1. Clone or download the repository.
2. Open the project folder in VS Code.
3. Install the required libraries:

```bash
pip install pandas numpy matplotlib
```

4. Run the program:

```bash
python main.py
```

## Summary Report

The program can save the analysis results into:

- `team_performance.csv`
- `ipl_summary.txt`

These files contain the team performance data and summary of the analysis.