📌 Problem Statement & Objectives

Before every IPL match, the toss-winning captain chooses whether to bat or field first. This application explores historical IPL results to determine if winning the toss provides a statistically significant advantage, while fulfilling the following objectives:
Load, inspect, and clean a real-world dataset (matches.csv).
Analyze match outcomes, toss impact, venue trends, head-to-head records, and top performers using Pandas and NumPy.
Visualize findings with well-labeled Matplotlib charts.
Structure code modularly using object-oriented programming (classes), functions, user-defined modules, lists, tuples, dictionaries, and exception/file handling.
Export a structured text/CSV summary report and draw data-supported conclusions.

📂 Dataset Overview

Source: IPL Complete Dataset (Kaggle)
Primary File Used: matches.csv (Optional deliveries.csv available for extended ball-by-ball player statistics)
Key Columns Analyzed:
id, season, city, date
team1, team2
toss_winner, toss_decision
result, winner, result_margin
venue, player_of_match

🛠️ Project Structure

main.py — menu and user interaction
ipl_analysis.py — IPLMatchAnalyzer class and analysis functions
data/.csv — dataset used for this analysis
how to run/-running file step
charts/ — generate chart images
output ipl anylsis.txt — actual results and dataset overview
team_perform.csv — team performance table
top_10_players.csv — top awarded winning player
require.txt — required to library



