# IPL Match Analyzer 🏏

A menu-driven Python application that analyzes historical Indian Premier League (IPL) match data using Pandas, NumPy, and Matplotlib.

The project explores team performance, toss results, venue statistics, Player of the Match awards, and head-to-head records. It also uses charts to make the results easier to understand.

## Dataset Overview

- **Total Records:** 1,095 IPL matches
- **Columns:** 20
- **Seasons Covered:** 2008 to 2024
- **Dataset File:** `matches.csv`

The dataset contains information such as teams, venues, toss winners, match winners, Player of the Match, season, match result, and other match details.

### Data Cleaning

Before performing the analysis, the dataset is cleaned to make the results more consistent.

- Standardized team names, including renamed IPL franchises
- Standardized venue names
- Handled missing values
- Excluded matches without a winner from win percentage calculations

## Key Analysis: Does Winning the Toss Help Win the Match?

The project analyzes completed IPL matches to compare the toss winner's match result.

Out of **1,090 matches with a winner**:

- **Toss winner also won:** 554 matches (50.83%)
- **Toss winner lost:** 536 matches (49.17%)

The results are almost evenly divided. In this dataset, winning the toss does not appear to provide a decisive advantage by itself. Other factors, such as team performance, playing conditions, and match strategy, may also affect the result.

## Features

- Team-wise matches played, matches won, and win percentage
- Toss winner analysis
- Venue-wise batting-first and fielding-first wins
- Top 10 Player of the Match award winners
- Head-to-head comparison between two teams
- Interactive charts
- Save team performance and summary reports

## Visualizations and Analysis

### 1. Total Wins by Each Team

**Chart Type:** Bar Chart

This chart displays the total number of matches won by each IPL team in the dataset.

It helps compare team performance and identify franchises with more wins. According to the project results, Mumbai Indians have 144 wins and Chennai Super Kings have 138 wins.

<details>
<summary>What this chart shows</summary>

The bar chart makes it easy to compare the number of wins across teams. A longer bar represents a higher number of matches won.

</details>

### 2. Toss Winner Match Result

**Chart Type:** Pie Chart

This chart compares the number of completed matches won and lost by the team that won the toss.

- Toss winner won: 50.83%
- Toss winner lost: 49.17%

The nearly equal portions of the pie chart show that the toss winner's match results are close to an even split.

### 3. Total IPL Matches Played per Season

**Chart Type:** Line Chart

This chart shows the number of IPL matches played in each season from 2008 to 2024.

It helps observe how the number of matches has changed over the years as the tournament format and number of participating teams changed.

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
├── .gitignore
└── README.md
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/MokshaVora27/IPL-Match-Analyzer.git
```

### 2. Open the project folder

```bash
cd IPL-Match-Analyzer
```

### 3. Install the required libraries

```bash
pip install pandas numpy matplotlib
```

### 4. Run the program

```bash
python main.py
```

## Menu Options

When the program starts, the following menu is displayed:

1. Show Team Performance
2. Show Toss Analysis
3. Show Venue Analysis
4. Show Top 10 Players
5. Head-to-Head Analysis
6. Show IPL Charts
7. Save Summary Report
8. Exit

Enter the corresponding number to view the required analysis.

## Report Generation

The program allows users to save the analysis results.

By selecting option 7, the following files are generated:

- `team_performance.csv`
- `ipl_summary.txt`

## What I Learned

While developing this project, I gained practical experience in working with real-world datasets, data cleaning, data analysis, Python functions and classes, user-defined modules, file handling, and data visualization.

## GitHub Repository

[View IPL Match Analyzer](https://github.com/MokshaVora27/IPL-Match-Analyzer)

## Author

**Moksha Vora**

GitHub: [MokshaVora27](https://github.com/MokshaVora27)
