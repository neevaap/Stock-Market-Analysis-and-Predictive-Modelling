#!/usr/bin/env python
# coding: utf-8

# In[2]:


#Scatter plot for year 2021
import pandas as pd
import matplotlib.pyplot as plt

chdrf1_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/chdrf_weekly_return_volatility_2021.csv')
spy1_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/spy_weekly_return_volatility_2021.csv')

chdrf1_µ = chdrf1_data['mean_return']
chdrf1_σ = chdrf1_data['volatility']
chdrf1_labels = chdrf1_data['Labels']
chdrf1_week_ids = chdrf1_data['Week_Number']

spy1_µ = spy1_data['mean_return']
spy1_σ = spy1_data['volatility']
spy1_labels = spy1_data['Labels']
spy1_week_ids = spy1_data['Week_Number']

# Plot for chdrf
plt.figure(figsize=(10, 6))
plt.scatter(chdrf1_µ, chdrf1_σ, c=['red' if label == 0 else 'green' for label in chdrf1_labels], s=50, label='chdrf')

for i, txt in enumerate(chdrf1_week_ids):
    plt.annotate(txt, (chdrf1_µ[i], chdrf1_σ[i]), fontsize=10, ha='center', va='bottom')

plt.xlabel('µ')
plt.ylabel('σ')
plt.title('CHDRF 2021 Data')
plt.legend()
plt.grid(True)
plt.show()

# Plot for spy
plt.figure(figsize=(10, 6))
plt.scatter(spy1_µ, spy1_σ, c=['red' if label == 0 else 'green' for label in spy1_labels], s=50, label='spy')

for i, txt in enumerate(spy1_week_ids):
    plt.annotate(txt, (spy1_µ[i], spy1_σ[i]), fontsize=10, ha='center', va='bottom')

plt.xlabel('µ')
plt.ylabel('σ')
plt.title('SPY 2021 Data')
plt.legend()
plt.grid(True)
plt.show()



# In[17]:


#Sctter plot for year 2022
import matplotlib.pyplot as plt

chdrf2_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/chdrf_weekly_return_volatility_2022.csv')
spy2_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/spy_weekly_return_volatility_2022.csv')

chdrf2_µ = chdrf2_data['mean_return']
chdrf2_σ = chdrf2_data['volatility']
chdrf2_labels = chdrf2_data['Labels']
chdrf2_week_ids = chdrf2_data['Week_Number']

spy2_µ = spy2_data['mean_return']
spy2_σ = spy2_data['volatility']
spy2_labels = spy2_data['Labels']
spy2_week_ids = spy2_data['Week_Number']

# Plot for chdrf
plt.figure(figsize=(10, 6))
plt.scatter(chdrf2_µ, chdrf2_σ, c=['red' if label == 0 else 'green' for label in chdrf2_labels], s=50, label='chdrf')

for i, txt in enumerate(chdrf2_week_ids):
    plt.annotate(txt, (chdrf2_µ[i], chdrf2_σ[i]), fontsize=10, ha='center', va='bottom')

plt.xlabel('µ')
plt.ylabel('σ')
plt.title('CHDRF 2022 Data')
plt.legend()
plt.grid(True)
plt.show()

# Plot for spy
plt.figure(figsize=(10, 6))
plt.scatter(spy2_µ, spy2_σ, c=['red' if label == 0 else 'green' for label in spy2_labels], s=50, label='spy')

for i, txt in enumerate(spy2_week_ids):
    plt.annotate(txt, (spy2_µ[i], spy2_σ[i]), fontsize=10, ha='center', va='bottom')

plt.xlabel('µ')
plt.ylabel('σ')
plt.title('SPY 2022 Data')
plt.legend()
plt.grid(True)
plt.show()



# In[3]:


#Saving weekly data of chdrf with adj close and open values
import pandas as pd


daily_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/chdrf_weekly_return_detailed.csv')

# Convert 'Date' to datetime and extract week information
daily_data['Date'] = pd.to_datetime(daily_data['Date'])
daily_data['Week'] = daily_data['Date'].dt.strftime('%U')

# Calculate opening price as the first price of the week
weekly_data = daily_data.groupby(['Week'], as_index=False).agg({
    'Open': 'first',  
    'Adj Close': 'last'  
})

# Count the occurrences of each week
weekly_counts = daily_data['Week'].value_counts().sort_index()

# Create a DataFrame with weeks from 1 to 52 and merge with the counts
all_weeks = pd.DataFrame({'Week': [str(i) for i in range(0, 52)]})
merged_weeks = pd.merge(all_weeks, weekly_counts, left_on='Week', right_index=True, how='left')

# Fill missing weeks with 0 occurrences and NaN for opening and adjusted closing prices
merged_weeks['Occurrences'] = merged_weeks['Week_y'].fillna(0)
merged_weeks.drop(['Week_y'], axis=1, inplace=True)
merged_weeks.rename(columns={'Week_x': 'Week'}, inplace=True)
merged_weeks = pd.merge(merged_weeks, weekly_data, on='Week', how='left')

# Fill NaN values with 0 for opening and adjusted closing prices
merged_weeks[['Open', 'Adj Close']] = merged_weeks[['Open', 'Adj Close']].fillna(0)

# Save the weekly data to a new CSV file
merged_weeks.to_csv('chdrf_weekly_stock_data.csv', index=False)

# Print the resulting weekly data
print("Weekly data saved to 'chdrf_weekly_stock_data.csv'.")


# In[11]:


#Saving weekly data of spy with adj close and open values
import pandas as pd


daily_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/spy_weekly_return_detailed.csv')

# Convert 'Date' to datetime and extract week information
daily_data['Date'] = pd.to_datetime(daily_data['Date'])
daily_data['Week'] = daily_data['Date'].dt.strftime('%U')

# Calculate opening price as the first price of the week
weekly_data = daily_data.groupby(['Week'], as_index=False).agg({
    'Open': 'first',  
    'Adj Close': 'last'  
})

# Count the occurrences of each week
weekly_counts = daily_data['Week'].value_counts().sort_index()

# Create a DataFrame with weeks from 1 to 52 and merge with the counts
all_weeks = pd.DataFrame({'Week': [str(i) for i in range(0, 52)]})
merged_weeks = pd.merge(all_weeks, weekly_counts, left_on='Week', right_index=True, how='left')

# Fill missing weeks with 0 occurrences and NaN for opening and adjusted closing prices
merged_weeks['Occurrences'] = merged_weeks['Week_y'].fillna(0)
merged_weeks.drop(['Week_y'], axis=1, inplace=True)
merged_weeks.rename(columns={'Week_x': 'Week'}, inplace=True)
merged_weeks = pd.merge(merged_weeks, weekly_data, on='Week', how='left')

# Fill NaN values with 0 for opening and adjusted closing prices
merged_weeks[['Open', 'Adj Close']] = merged_weeks[['Open', 'Adj Close']].fillna(0)

# Save the weekly data to a new CSV file
merged_weeks.to_csv('spy_weekly_stock_data.csv', index=False)

# Print the resulting weekly data
print("Weekly data saved to 'spy_weekly_stock_data.csv'.")


# In[6]:


#Buy-and-Hold Strategy and Trading strategy
import pandas as pd

# Load the historical stock price data from CSV files
chdrf_stock = '/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/chdrf_weekly_stock_data.csv'
spy_stock = '/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/spy_weekly_stock_data.csv'

data1 = pd.read_csv(chdrf_stock)
data2 = pd.read_csv(spy_stock)

# Handle zero opening prices by replacing them with a small value (e.g., 0.01)
data1['Open'] = data1['Open'].replace(0, 0.01)
data2['Open'] = data2['Open'].replace(0, 0.01)

# Calculate shares bought on the first day with $100 for data1
initial_investment = 100
initial_shares_data1 = initial_investment / data1['Open'].iloc[0]
initial_shares_data2 = initial_investment / data2['Open'].iloc[0]

# Sell the shares at the last trading day's adjusted closing price for data1
end_of_year_amount_data1 = initial_shares_data1 * data1['Adj Close'].iloc[-1]
end_of_year_amount_data2 = initial_shares_data2 * data2['Adj Close'].iloc[-1]

print("Buy-and-Hold Strategy for chdrf: $", round(end_of_year_amount_data1, 2))
print("Buy-and-Hold Strategy for spy: $", round(end_of_year_amount_data2, 2))

# Trading strategy based on labels for data1
cash_data1 = initial_investment
shares_data1 = 0

for index, row in data1.iterrows():
    week_type = row['Labels']
    opening_price = row['Open']
    closing_price = row['Adj Close']

    if week_type == 1:
        # Buy shares
        shares_data1 += cash_data1 / opening_price
        cash_data1 = 0
    elif week_type == 0 and shares_data1 > 0:
        # Sell shares
        cash_data1 += shares_data1 * closing_price
        shares_data1 = 0

# Calculate the final amount at the end of the year for data1
strategy_end_of_year_amount_data1 = cash_data1 if cash_data1 > 0 else shares_data1 * data1['Adj Close'].iloc[-1]

print("Trading Strategy based on Labels for chdrf: $", round(strategy_end_of_year_amount_data1, 2))

# Trading strategy based on labels for data2
cash_data2 = initial_investment
shares_data2 = 0

for index, row in data2.iterrows():
    week_type = row['Labels']
    opening_price = row['Open']
    closing_price = row['Adj Close']

    if week_type == 1:
        # Buy shares
        shares_data2 += cash_data2 / opening_price
        cash_data2 = 0
    elif week_type == 0 and shares_data2 > 0:
        # Sell shares
        cash_data2 += shares_data2 * closing_price
        shares_data2 = 0

# Calculate the final amount at the end of the year for data2
strategy_end_of_year_amount_data2 = cash_data2 if cash_data2 > 0 else shares_data2 * data2['Adj Close'].iloc[-1]

print("Trading Strategy based on Labels for spy: $", round(strategy_end_of_year_amount_data2, 2))


# In[18]:


#Buy-and-Hold Strategy
import matplotlib.pyplot as plt



# Plot for data1 ie chdrf
plt.figure(figsize=(12, 6))
plt.plot(data1['Adj Close'], label='Adjusted Closing Price (CHDRF)')
plt.title('Buy-and-Hold Strategy for CHDRF')
plt.xlabel('Week')
plt.ylabel('Adjacent Closing Price')
plt.legend()
plt.grid(True)
plt.show()

# Plot for data2 ie spy
plt.figure(figsize=(12, 6))
plt.plot(data2['Adj Close'], label='Adjusted Closing Price (SPY)')
plt.title('Buy-and-Hold Strategy for SPY')
plt.xlabel('Week')
plt.ylabel('Adjacent Closing Price')
plt.legend()
plt.grid(True)
plt.show()


# In[16]:


import matplotlib.pyplot as plt


# Buy-and-hold strategy 
def buy_and_hold_52_weeks(data, initial_investment):
    # Buy shares on the first trading day
    shares = initial_investment / data['Open'].iloc[0]

    # Calculate the value of the investment on each week's last trading day
    investment_value = shares * data['Adj Close']

    return investment_value

# Buy-and-hold strategy for chdrf
chdrf_investment_value = buy_and_hold_52_weeks(data1, 100)

# Buy-and-hold strategy for spy
spy_investment_value = buy_and_hold_52_weeks(data2, 100)

# Plot the investment value 
weeks = range(1, len(data1) + 1) 
plt.figure(figsize=(10, 6))
plt.plot(weeks, chdrf_investment_value, label='CHDRF Buy-and-Hold')
plt.plot(weeks, spy_investment_value, label='SPY Buy-and-Hold')
plt.xlabel('Week')
plt.ylabel('Investment Value ($)')
plt.title('Buy-and-Hold Strategy ')
plt.legend()
plt.grid(True)
plt.show()


# In[ ]:




