#!/usr/bin/env python
# coding: utf-8

# # The best and worst week to be invested in your stock and in S&P-500

# In[76]:


import pandas as pd

# Load the CSV file into a DataFrame
data = pd.read_csv('/Users/shivaniparab/Documents/Shivani_Parab_Assginment4/spy-weekly_return_volatility.csv')

# Create a new column 'week_number' based on the week within the month
data['week_number'] = (data.index // 4) + 1

# Group by month and week_number, then calculate the mean return for each week in each month
monthly_means = data.groupby([(data.index // 4) + 1, (data.index // 4) // 4 + 1])['mean_return'].mean()

# Find the best and worst weeks for each month
best_weeks = monthly_means.groupby(level=1).idxmax()
worst_weeks = monthly_means.groupby(level=1).idxmin()

# Print the results
for month in range(1, 13):
    best_week = best_weeks[month]
    worst_week = worst_weeks[month]
    print('The best and worst week to be invested in S&P-500')
    print(f'Month {month}:')
    print(f'Best week: {best_week[0]}, Mean Return: {monthly_means[best_week]:.2%}')
    print(f'Worst week: {worst_week[0]}, Mean Return: {monthly_means[worst_week]:.2%}')
    print()


# In[77]:


import pandas as pd

# Load the CSV file into a DataFrame
data = pd.read_csv('/Users/shivaniparab/Documents/Shivani_Parab_Assginment4/chdrf_weekly_return_volatility.csv')

# Create a new column 'week_number' based on the week within the month
data['week_number'] = (data.index // 4) + 1

# Group by month and week_number, then calculate the mean return for each week in each month
monthly_means = data.groupby([(data.index // 4) + 1, (data.index // 4) // 4 + 1])['mean_return'].mean()

# Find the best and worst weeks for each month
best_weeks = monthly_means.groupby(level=1).idxmax()
worst_weeks = monthly_means.groupby(level=1).idxmin()

# Print the results
for month in range(1, 13):
    best_week = best_weeks[month]
    worst_week = worst_weeks[month]
    print('The best and worst week to be invested in CHDRF')
    print(f'Month {month}:')
    print(f'Best week: {best_week[0]}, Mean Return: {monthly_means[best_week]:.2%}')
    print(f'Worst week: {worst_week[0]}, Mean Return: {monthly_means[worst_week]:.2%}')
    print()


# # Question 1:

# In[9]:


## import pandas as pd
import numpy as np

# Load the CSV files into DataFrames
dataset1 = pd.read_csv('/Users/shivaniparab/Documents/Shivani_Parab_Assginment4/spy-weekly_return_volatility.csv')
dataset2 = pd.read_csv('/Users/shivaniparab/Documents/Shivani_Parab_Assginment4/chdrf_weekly_return_volatility.csv')

# Add a 'month_number' column based on 'Week_Number'
dataset1['month_number'] = (dataset1['Week_Number'] - 1) // 4 + 1
dataset2['month_number'] = (dataset2['Week_Number'] - 1) // 4 + 1

# Initialize a DataFrame to store the summarized results for each dataset
summary_results_dataset1 = pd.DataFrame(columns=[
    'Year', 'Week', 'mean_R', 'std_R', 'abs_mean_R_minus', 'mean_R_minus', 'std_R_minus',
    'abs_mean_R_plus', 'mean_R_plus', 'std_R_plus'
])

summary_results_dataset2 = pd.DataFrame(columns=[
    'Year', 'Week', 'mean_R', 'std_R', 'abs_mean_R_minus', 'mean_R_minus', 'std_R_minus',
    'abs_mean_R_plus', 'mean_R_plus', 'std_R_plus'
])

# Iterate through each year for dataset1(spy)
for year in dataset1['Year'].unique():
    # Filter data for the current year
    dataset1_year = dataset1[dataset1['Year'] == year]

    # Iterate through each week of the month
    for week in range(1, 5):
        # Filter data for the current week
        dataset1_week = dataset1_year[dataset1_year['month_number'] == week]

        # Calculate the required values
        mean_R = dataset1_week['mean_return'].mean()
        std_R = dataset1_week['volatility'].std()
        abs_mean_R_minus = np.abs(mean_R - std_R)  
        mean_R_minus = dataset1_week['mean_return'].mean()
        std_R_minus = dataset1_week['volatility'].std()
        abs_mean_R_plus = np.abs(mean_R + std_R)  
        mean_R_plus = dataset1_week['mean_return'].mean()
        std_R_plus = dataset1_week['volatility'].std()

        # Append the results to the summary DataFrame for dataset1(spy)
        summary_results_dataset1 = summary_results_dataset1.append({
            'Year': year,
            'Week': week,
            'mean_R': mean_R,
            'std_R': std_R,
            'abs_mean_R_minus': abs_mean_R_minus,
            'mean_R_minus': mean_R_minus,
            'std_R_minus': std_R_minus,
            'abs_mean_R_plus': abs_mean_R_plus,
            'mean_R_plus': mean_R_plus,
            'std_R_plus': std_R_plus
        }, ignore_index=True)

# Iterate through each year for dataset2(chdrf)
for year in dataset2['Year'].unique():
    # Filter data for the current year
    dataset2_year = dataset2[dataset2['Year'] == year]

    # Iterate through each week of the month
    for week in range(1, 5):
        # Filter data for the current week
        dataset2_week = dataset2_year[dataset2_year['month_number'] == week]

        # Calculate the required values
        mean_R = dataset2_week['mean_return'].mean()
        std_R = dataset2_week['volatility'].std()
        abs_mean_R_minus = np.abs(mean_R - std_R)  # Use np.abs() instead of .abs()
        mean_R_minus = dataset2_week['mean_return'].mean()
        std_R_minus = dataset2_week['volatility'].std()
        abs_mean_R_plus = np.abs(mean_R + std_R)  # Use np.abs() instead of .abs()
        mean_R_plus = dataset2_week['mean_return'].mean()
        std_R_plus = dataset2_week['volatility'].std()

        # Append the results to the summary DataFrame for dataset2(chdrf)
        summary_results_dataset2 = summary_results_dataset2.append({
            'Year': year,
            'Week': week,
            'mean_R': mean_R,
            'std_R': std_R,
            'abs_mean_R_minus': abs_mean_R_minus,
            'mean_R_minus': mean_R_minus,
            'std_R_minus': std_R_minus,
            'abs_mean_R_plus': abs_mean_R_plus,
            'mean_R_plus': mean_R_plus,
            'std_R_plus': std_R_plus
        }, ignore_index=True)

# Display results for dataset1(spy)
print("Summary results for Dataset 1 SPY:")
print(summary_results_dataset1)

# Display results for dataset2(chdrf)
print("\nSummary results for Dataset 2 CHDRF:")
print(summary_results_dataset2)


# # Final portfolio value

# In[83]:


import numpy as np

# Initial portfolio value for each stock
initial_portfolio = 100  
years = 5
weeks_per_year = 52
total_weeks = years * weeks_per_year
p = 0.7  # Probability for the oracle to predict the "True" label(Assumed)

# Simulate the oracle predictions for each week
oracle_predictions = np.random.random(total_weeks) <= p

# Initialize portfolios for CHDRF and SPY
portfolio_chdrf = np.zeros(total_weeks)
portfolio_spy = np.zeros(total_weeks)

# Simulate trading and portfolio value over time
for week in range(total_weeks):
    # Calculate the portfolio value for CHDRF and SPY based on the oracle prediction
    if oracle_predictions[week]:
        # IF Oracle predicts True label so we buy the CHDRF and SPY
        portfolio_chdrf[week] = initial_portfolio
        portfolio_spy[week] = initial_portfolio
    else:
        # IF Oracle predicts opposite of True label so we sell the CHDRF and SPY
        portfolio_chdrf[week] = -initial_portfolio
        portfolio_spy[week] = -initial_portfolio

# Calculate the cumulative portfolio value over time
cumulative_portfolio_chdrf = np.cumsum(portfolio_chdrf)
cumulative_portfolio_spy = np.cumsum(portfolio_spy)

# Print the final portfolio values
print("Final portfolio value for your stock: $", cumulative_portfolio_chdrf[-1])
print("Final portfolio value for SPY: $", cumulative_portfolio_spy[-1])


# # Question 4: How much money will you have on the last trading week of year 5:

# In[84]:


import numpy as np

 # Initial amount of money for each stock
initial_money = 100 
p = 1.0 # Probability that the oracle predicts the true label correctly(given)

# Total number of weeks over 5 years
total_weeks = 5 * 4  # 5 years with 4 weeks per month

# Weekly returns for CHDRF and S&P-500 (spy)
chdrf_returns = dataset1['mean_return'].values
spy_returns = dataset2['mean_return'].values

# Initialize money for CHDRF and S&P-500
money_chdrf = initial_money
money_spy = initial_money

# Simulate trading for each week
for week in range(total_weeks):
    # Use the oracle's advice based on the probability p
    r = np.random.random()  # Generate a random number between 0 and 1
    oracle_label_chdrf = 1 if r <= p else 0  # Oracle's advice for CHDRF
    oracle_label_spy = 1 if r <= p else 0  # Oracle's advice for S&P-500

    # Update money based on the oracle's advice and weekly returns
    money_chdrf *= (1 + your_stock_returns[week] * oracle_label_your_stock)
    money_spy *= (1 + sp500_returns[week] * oracle_label_sp500)

# Print final money for CHDRF and S&P-500
print("Final money for your stock on the last trading week of year 5:", money_chdrf)
print("Final money for S&P-500 on the last trading week of year 5:", money_spy)


# # Question 4: take the last two digits of your BU id and add this number to 100 dollars:

# In[86]:


import numpy as np

# Initial amount of money for each stock
initial_money = 100  
desired_amount = initial_money + int("94")  #amount based on BU ID

# Initialize money for CHDRF and S&P-500
money_chdrf = initial_money
money_spy = initial_money

# Initialize week counters
weeks_chdrf = 0
weeks_spy = 0

# Determine the length of the returns array
total_weeks = min(len(chdrf_returns), len(spy_returns))

# Simulate trading until reaching the desired amount or end of returns
while weeks_chdrf < total_weeks and weeks_spy < total_weeks:
    # Increment week counters
    weeks_chdrf += 1
    weeks_spy += 1

    # Use the oracle's advice based on the probability p
    oracle_label_chdrf = 1  # Oracle's advice for CHDRF (always correct)
    oracle_label_spy = 1  # Oracle's advice for S&P-500 (always correct)

    # Update money based on the oracle's advice and weekly returns
    money_chdrf *= (1 + chdrf_returns[weeks_chdrf - 1] * oracle_label_chdrf)
    money_spy *= (1 + spy_returns[weeks_spy - 1] * oracle_label_spy)

    # Check if the desired amount is reached
    if money_chdrf >= desired_amount and money_spy >= desired_amount:
        break

# Print the number of weeks needed to reach the desired amount for CHDRF and S&P-500 
weeks_chdrf, weeks_spy

# Print the final money for both CHDRF and S&P-500
print("Final money for CHDRF on the last trading week of year 5:", money_chdrf)
print("Final money for S&P-500 on the last trading week of year 5:", money_spy)


# # Question 5: How much money will you have on the last trading day of year 5?

# In[88]:


# Initial amount of money for each stock
initial_money = 100  

# Weekly returns for CHDRF and S&P-500 in the 5th year
chdrf_returns_5th_year = dataset1['mean_return'][4*48:].values
spy_returns_5th_year = dataset2['mean_return'][4*48:].values

# Initialize money for CHDRF and S&P-500 using"buy-and-hold" strategy
money_chdrf_buy_and_hold = initial_money
money_spy_buy_and_hold = initial_money

# Simulate modified "buy-and-hold" strategy for the 5th year
weeks_in_5th_year = len(chdrf_returns_5th_year)
for week in range(weeks_in_5th_year):
    # Update money based on the modified "buy-and-hold" strategy
    money_chdrf_buy_and_hold += (chdrf_returns_5th_year[week] * 2 - 1)  # +1 becomes 1, 0 becomes -1
    money_spy_buy_and_hold += (spy_returns_5th_year[week] * 2 - 1)  # +1 becomes 1, 0 becomes -1

# Print the final money for both CHDRF and S&P-500 on the last trading day of year 5
print("Final money for CHDRF on the last trading day of year 5 using modified 'buy-and-hold' strategy:", money_chdrf_buy_and_hold)
print("Final money for S&P-500 on the last trading day of year 5 using modified 'buy-and-hold' strategy:", money_spy_buy_and_hold)


# # Question 5: Summarize your findings in the table

# In[10]:


import numpy as np


initial_money = 1000  # Increased initial amount of money for each stock

# Weekly returns for CHDRF and S&P-500
chdrf_returns = dataset1['mean_return'].values
spy_returns = dataset2['mean_return'].values

# Function to calculate final money for a given strategy
def calculate_final_money(returns):
    money = initial_money
    buy_stock = False

    for i in range(len(returns)):
        if returns[i] > 0:
            buy_stock = True
            money += (1 + returns[i])

    # Account for the final stock if still holding
    if buy_stock:
        money += (1 + returns[-1])

    return money

# Function to determine the best and worst months for a given strategy
def determine_best_and_worst_month(strategy_final_moneys):
    best_month = np.argmax(strategy_final_moneys)
    worst_month = np.argmin(strategy_final_moneys)
    return best_month, worst_month

# Calculate the final money for the buy-and-hold strategy
money_chdrf_bnh = calculate_final_money(chdrf_returns)
money_spy_bnh = calculate_final_money(spy_returns)

# Buy-and-hold without each month as a monthly vacation
monthly_vacation_final_moneys_chdrf = []
monthly_vacation_final_moneys_spy = []
for month_index in range(12):
    monthly_vacation_indices = [i for i in range(month_index, len(chdrf_returns), 12)]
    money_chdrf_monthly_vacation = calculate_final_money([chdrf_returns[i] for i in range(len(chdrf_returns)) if i not in monthly_vacation_indices])
    money_spy_monthly_vacation = calculate_final_money([spy_returns[i] for i in range(len(spy_returns)) if i not in monthly_vacation_indices])
    monthly_vacation_final_moneys_chdrf.append(money_chdrf_monthly_vacation)
    monthly_vacation_final_moneys_spy.append(money_spy_monthly_vacation)

# Determine the best and worst months for monthly vacation
best_month_chdrf_monthly_vacation, worst_month_chdrf_monthly_vacation = determine_best_and_worst_month(monthly_vacation_final_moneys_chdrf)
best_month_spy_monthly_vacation, worst_month_spy_monthly_vacation = determine_best_and_worst_month(monthly_vacation_final_moneys_spy)

# Print the results
print("Strategy\tCHDRF\tS&P-500")
print("Buy-and-hold\t{:.2f}\t\t{:.2f}".format(money_chdrf_bnh, money_spy_bnh))
for month_index in range(12):
    print(f"B&H without {month_index+1}")
    print(f"CHDRF: {monthly_vacation_final_moneys_chdrf[month_index]:.2f}")
    print(f"S&P-500: {monthly_vacation_final_moneys_spy[month_index]:.2f}")

# Print the best and worst months for monthly vacation
print("\nBest Month for Monthly Vacation:")
print("CHDRF: Month", best_month_chdrf_monthly_vacation + 1)
print("S&P-500: Month", best_month_spy_monthly_vacation + 1)

print("\nWorst Month for Monthly Vacation:")
print("CHDRF: Month", worst_month_chdrf_monthly_vacation + 1)
print("S&P-500: Month", worst_month_spy_monthly_vacation + 1)

# This was added later
# Function to calculate final money for the summer vacation strategy
def calculate_final_money_summer_vacation(returns):
    money = initial_money
    buy_stock = False
    sell_in_may = True

    for i in range(len(returns)):
        if i % 12 == 4 and sell_in_may:  # May (sell)
            money += money * returns[i]
            buy_stock = False
            sell_in_may = False
        elif i % 12 == 7 and not sell_in_may:  # August (buy)
            buy_stock = True
            sell_in_may = True
        elif buy_stock:
            money += money * returns[i]

    # Account for the final stock if still holding
    if buy_stock:
        money += money * returns[-1]

    return money

# Calculate the final money for the summer vacation strategy
money_chdrf_summer_vacation = calculate_final_money_summer_vacation(chdrf_returns)
money_spy_summer_vacation = calculate_final_money_summer_vacation(spy_returns)

# Print the results for summer vacation strategy
print("\nSummer Vacation Strategy (Sell in May, Buy in August):")
print("CHDRF: {:.2f}".format(money_chdrf_summer_vacation))
print("S&P-500: {:.2f}".format(money_spy_summer_vacation))

# Determine the best and worst months for summer vacation strategy
best_month_chdrf_summer_vacation, worst_month_chdrf_summer_vacation = determine_best_and_worst_month([money_chdrf_summer_vacation])
best_month_spy_summer_vacation, worst_month_spy_summer_vacation = determine_best_and_worst_month([money_spy_summer_vacation])

# Print the best and worst months for summer vacation strategy
print("\nBest Month for Summer Vacation Strategy:")
print("CHDRF: Month", best_month_chdrf_summer_vacation + 1)
print("S&P-500: Month", best_month_spy_summer_vacation + 1)

print("\nWorst Month for Summer Vacation Strategy:")
print("CHDRF: Month", worst_month_chdrf_summer_vacation + 1)
print("S&P-500: Month", worst_month_spy_summer_vacation + 1)



# # Question 6:

# In[5]:


import numpy as np

# Initial amount of money for each stock
initial_money = 100  

# Weekly returns for CHDRF and S&P-500
chdrf_returns = dataset1['mean_return'].values
sp500_returns = dataset2['mean_return'].values

# Function to calculate final money for a given strategy
def calculate_final_money(returns, p):
    money = initial_money
    buy_stock = False

    for i in range(len(returns)):
        if returns[i] > 0:
            buy_stock = True
            # Using oracle advice based on probability p
            r = np.random.random()
            oracle_label = 1 if r <= p else 0
            money += (1 + returns[i] * oracle_label)

    # Account for the final stock if still holding
    if buy_stock:
        money += (1 + returns[-1])

    return money

# Generate values of p from 0 to 1 with a step of 0.1
p_values = np.arange(0, 1.1, 0.1)

# Calculate final portfolio value for each p
final_values_chdrf = []
final_values_spy = []

for p in p_values:
    final_value_chdrf = calculate_final_money(chdrf_returns, p)
    final_value_spy = calculate_final_money(spy_returns, p)
    final_values_chdrf.append(final_value_chdrf)
    final_values_spy.append(final_value_spy)

# Print the results in a table
print("Strategy\tCHDRF\tS&P-500")
print("Buy-and-hold\t{:.2f}\t\t{:.2f}".format(final_values_chdrf[0], final_values_spy[0]))
for i in range(1, len(p_values)):
    print("p = {:.1f}\t\t{:.2f}\t\t{:.2f}".format(p_values[i], final_values_chdrf[i], final_values_spy[i]))


# # Question 7:

# In[8]:


import numpy as np

# Initial amount for each stock
initial_amount = 100  
total_weeks = 260  # Total trading weeks

# Simulated weekly returns for CHDRF and S&P-500
chdrf_returns = chdrf_returns
spy_returns = spy_returns


# Function to calculate final amount based on the given returns and strategy
def calculate_final_amount(returns, strategy_indices):
    amount = initial_amount
    for i in range(len(returns)):
        if i not in strategy_indices:
            amount += (1 + returns[i])
    return amount

# Scenario (a): Missed 10 best weeks
# Let's assume IF we miss the 10 best weeks (highest returns)
sorted_indices = np.argsort(chdrf_returns)
missed_best_indices = sorted_indices[-10:]
final_chdrf_missed_best_10 = calculate_final_amount(chdrf_returns, missed_best_indices)
final_spy_missed_best_10 = calculate_final_amount(spy_returns, missed_best_indices)

# Scenario (b): Invested during 10 worst weeks
# Let's assume IF we are invested during the 10 worst weeks (lowest returns)
worst_indices = sorted_indices[:10]
final_chdrf_worst_10 = calculate_final_amount(chdrf_returns, worst_indices)
final_spy_worst_10 = calculate_final_amount(spy_returns, worst_indices)

# Scenario (c): IF Missed 5 best weeks and invested during 5 worst weeks
# Let's combine the indices from scenarios (a) and (b)
combined_indices = np.concatenate((missed_best_indices[:5], worst_indices[:5]))
final_chdrf_combined_5 = calculate_final_amount(chdrf_returns, combined_indices)
final_spy_combined_5 = calculate_final_amount(spy_returns, combined_indices)

# Print the final amounts for each scenario
print("Scenario (a): Missed 10 best weeks")
print("CHDRF:", final_chdrf_missed_best_10)
print("S&P-500:", final_spy_missed_best_10)
print()

print("Scenario (b): Invested during 10 worst weeks")
print("CHDRF:", final_chdrf_worst_10)
print("S&P-500:", final_spy_worst_10)
print()

print("Scenario (c): Missed 5 best weeks and invested during 5 worst weeks")
print("CHDRF:", final_chdrf_combined_5)
print("S&P-500:", final_spy_combined_5)
print()

# Calculate the probabilities for scenarios (a), (b), and (c)
total_weeks = len(chdrf_returns)
prob_missed_best_10 = len(missed_best_indices) / total_weeks
prob_invested_worst_10 = len(worst_indices) / total_weeks
prob_missed_best_invested_worst_5 = len(combined_indices) / total_weeks

# Print the estimated probabilities
print("Estimated probabilities:")
print("Probability of missing 10 best weeks:", prob_missed_best_10)
print("Probability of being invested during 10 worst weeks:", prob_invested_worst_10)
print("Probability of missing 5 best weeks and being invested during 5 worst weeks:", prob_missed_best_invested_worst_5)


# In[ ]:




