import pandas as pd
eplgoals_df =  pd.read_csv('goals_combined.csv')
eplesults_df =  pd.read_csv('result_combined.csv')
df_ref = pd.read_csv('refandstadium_combined.csv')
goals_by_team = eplgoals_df.groupby('TeamScored').size().reset_index(name='TotalGoals')
goals_by_team = goals_by_team.sort_values('TotalGoals', ascending=False)
print(goals_by_team)

eplesults_df['TotalGoals'] = eplesults_df['HomeGoals'] + eplesults_df['AwayGoals']
avg_goals_per_season = eplesults_df.groupby('Season')['TotalGoals'].mean().reset_index()
avg_goals_per_season.columns = ['Season', 'AvgGoalsPerMatch']
avg_goals_per_season = avg_goals_per_season.round(2)

print(avg_goals_per_season)

eplesults_df['Date'] = pd.to_datetime(eplesults_df['Date'])
eplesults_df['Month'] = eplesults_df['Date'].dt.month_name()
eplesults_df['TotalGoals'] = eplesults_df['HomeGoals'] + eplesults_df['AwayGoals']
eplesults_df['MonthNum'] = eplesults_df['Date'].dt.month
eplesults_df['Month'] = eplesults_df['Date'].dt.month_name()
goals_by_month = eplesults_df.groupby(['MonthNum', 'Month'])['TotalGoals'].sum().reset_index()
goals_by_month = goals_by_month.sort_values('MonthNum')

print(goals_by_month)

# Count wins for home teams
home_wins = eplesults_df[eplesults_df['Status'] == 'HomeWin'].groupby('Home team').size().reset_index(name='Wins')
home_wins.columns = ['Team', 'Wins']

# Count wins for away teams
away_wins = eplesults_df[eplesults_df['Status'] == 'AwayWin'].groupby('Away team').size().reset_index(name='Wins')
away_wins.columns = ['Team', 'Wins']

# Combine both
total_wins = pd.concat([home_wins, away_wins])
total_wins = total_wins.groupby('Team')['Wins'].sum().reset_index()
total_wins = total_wins.sort_values('Wins', ascending=False)

print(total_wins.head(10))

# If your referee dataframe is called df_ref
most_matches = df_ref.groupby('Referee').size().reset_index(name='MatchesOverseen')
most_matches = most_matches.sort_values('MatchesOverseen', ascending=False)

print(most_matches.head(10))
# Merge on match_id
df_merged = eplesults_df.merge(df_ref, on='match_id')

# Count matches per referee
ref_counts = df_merged.groupby('Referee').size().reset_index(name='MatchCount')

# Average goals per referee
avg_goals_per_ref = df_merged.groupby('Referee')['TotalGoals'].mean().reset_index()
avg_goals_per_ref.columns = ['Referee', 'AvgGoals']

# Merge both
ref_stats = avg_goals_per_ref.merge(ref_counts, on='Referee')

# Keep only referees with at least 20 matches
ref_stats = ref_stats[ref_stats['MatchCount'] >= 20]
ref_stats = ref_stats.sort_values('AvgGoals', ascending=False).round(2)

print(ref_stats.head(10))