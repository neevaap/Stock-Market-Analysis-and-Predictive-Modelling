#!/usr/bin/env python
# coding: utf-8

# # Preliminary Task

# In[ ]:


#install yfinance version 0.1.62
get_ipython().system('pip install yfinance==0.1.62')
get_ipython().system('pip install pandas_datareader')
from pandas_datareader import data as web
import os
import pandas as pd
import yfinance as yf

def get_stock(ticker, start_date, end_date, s_window, l_window):
    try:
#       yf.pdr_override()
        df = yf.download(ticker, start=start_date, end=end_date)
# can use this as well        df = web.get_data_yahoo(ticker, start=start_date, end=end_date)
        df['Return'] = df['Adj Close'].pct_change()
        df['Return'].fillna(0, inplace = True)
        df['Date'] = df.index
        df['Date'] = pd.to_datetime(df['Date'])
        df['Month'] = df['Date'].dt.month
        df['Year'] = df['Date'].dt.year 
        df['Day'] = df['Date'].dt.day
        for col in ['Open', 'High', 'Low', 'Close', 'Adj Close']:
            df[col] = df[col].round(2)
        df['Weekday'] = df['Date'].dt.day_name()
        df['Week_Number'] = df['Date'].dt.strftime('%U')
        df['Year_Week'] = df['Date'].dt.strftime('%Y-%U')
        df['Short_MA'] = df['Adj Close'].rolling(window=s_window, min_periods=1).mean()
        df['Long_MA'] = df['Adj Close'].rolling(window=l_window, min_periods=1).mean()        
        col_list = ['Date', 'Year', 'Month', 'Day', 'Weekday', 
                    'Week_Number', 'Year_Week', 'Open', 
                    'High', 'Low', 'Close', 'Volume', 'Adj Close',
                    'Return', 'Short_MA', 'Long_MA']
        num_lines = len(df)
        df = df[col_list]
        print('read ', num_lines, ' lines of data for ticker: ' , ticker)
        return df
    except Exception as error:
        print(error)
        return None

try:
    ticker='CHDRF'
    input_dir = os.getcwd()
    output_file = os.path.join(input_dir, ticker + '.csv')
    df = get_stock(ticker, start_date='2017-01-01', end_date='2021-12-31', 
               s_window=14, l_window=50)
    df.to_csv(output_file, index=False)
    print('wrote ' + str(len(df)) + ' lines to file: ' + output_file)
except Exception as e:
    print(e)
    print('failed to get Yahoo stock data for ticker: ', ticker)



# # For each of the 5 years, computed statistics on trading days and summarized them in the tables.

# In[20]:


import pandas as pd

def calc_statistics(df):
    total_profit_long = 0
    total_profit_short = 0
    count_long = 0
    count_short = 0
    
    #Using Open and Adj Close
    for index, row in df.iterrows():
        open_price = row['Open']
        adj_close = row['Adj Close']

        if open_price > adj_close:
            # Buy - Long position
            profit_per_share = (adj_close - open_price)
            total_profit_long += profit_per_share
            count_long += 1
        elif open_price < adj_close:
            # Sell Short - Short position
            profit_per_share = (open_price - adj_close)
            total_profit_short += profit_per_share
            count_short += 1

#Calculating average profit
    if count_long > 0:
        average_profit_long = total_profit_long / count_long  
    else:
        average_profit_long = 0

    if count_short > 0: 
        average_profit_short = total_profit_short / count_short 
    else:
        average_profit_short = 0

    return count_short, total_profit_short, average_profit_short, count_long, total_profit_long, average_profit_long


data_df = pd.read_csv('/Users/shivaniparab/Downloads/assignment_2/get_stock_data/CHDRF.csv')
data_df['Date'] = pd.to_datetime(data_df['Date'])  # Converting 'Date' to datetime
data_df['Year'] = data_df['Date'].dt.year  # Extracting the year

# Calculating statistics for each year
yearly_stats = data_df.groupby('Year').apply(calc_statistics)

# Creating a summary table
summary_df = pd.DataFrame(yearly_stats.tolist(),
                          columns=['|S|', 'P(S)', 'P(S)/|S|', '|L|', 'P(L)', 'P(L)/|L|'], 
                          index=yearly_stats.index)

# Adding row for the 1-5 total
total_stats = summary_df.sum()
summary_df.loc['1-5'] = total_stats


print(summary_df)


# In[21]:


import pandas as pd

def calc_statistics(df):
    total_profit_long = 0
    total_profit_short = 0
    count_long = 0
    count_short = 0

    #Using Open and Adj Close
    for index, row in df.iterrows():
        open_price = row['Open']
        adj_close = row['Adj Close']

        if open_price > adj_close:
            # Buy - Long position
            profit_per_share = (adj_close - open_price)
            total_profit_long += profit_per_share
            count_long += 1
        elif open_price < adj_close:
            # Sell Short - Short position
            profit_per_share = (open_price - adj_close)
            total_profit_short += profit_per_share
            count_short+=1
            
            
# Calculating average profit
    if count_long > 0:
        average_profit_long = total_profit_long / count_long  
    else:
        average_profit_long = 0

    if count_short > 0: 
        average_profit_short = total_profit_short / count_short 
    else:
        average_profit_short = 0

    return count_short, total_profit_short, average_profit_short, count_long, total_profit_long, average_profit_long


spy_data_df = pd.read_csv('/Users/shivaniparab/Downloads/assignment_2/get_stock_data/SPY.csv')
spy_data_df['Date'] = pd.to_datetime(spy_data_df['Date'])  # Converting 'Date' to datetime
spy_data_df['Year'] = spy_data_df['Date'].dt.year  # Extracting the year

#Calculating statistics for each year
yearly_stats = spy_data_df.groupby('Year').apply(calc_statistics)

#Creating a summary table
summary_df = pd.DataFrame(yearly_stats.tolist(), columns=['|S|', 'P(S)', 'P(S)/|S|', '|L|', 'P(L)', 'P(L)/|L|'], index=yearly_stats.index)

#Adding a row for the 1-5 total
total_stats = summary_df.sum()
summary_df.loc['1-5'] = total_stats


print(summary_df)


# # Average daily profit for CHDRF stock and SPY

# In[16]:


import pandas as pd


chdrf_stock_df = pd.read_csv('/Users/shivaniparab/Downloads/assignment_2/get_stock_data/CHDRF.csv')
spy_stock_df = pd.read_csv('/Users/shivaniparab/Downloads/assignment_2/get_stock_data/SPY.csv')


def calc_daily_profit(open_price, adj_close, position):
    if position == 'long':
        profit_per_share = (adj_close - open_price)
    elif position == 'short':
        profit_per_share = (open_price - adj_close)
    else:
        profit_per_share = 0

    return (profit_per_share/open_price)*100


#Calculating daily profit for CHDRF stock
chdrf_stock_df['Daily Profit'] = chdrf_stock_df.apply(lambda row: calc_daily_profit(row['Open'], row['Adj Close'], 'long' if row['Open'] > row['Adj Close'] else 'short'), axis=1)

#Calculating daily profit for SPY
spy_stock_df['Daily Profit'] = spy_stock_df.apply(lambda row: calc_daily_profit(row['Open'], row['Adj Close'], 'long' if row['Open'] > row['Adj Close'] else 'short'), axis=1)

#Calculating average daily profit for your stock and SPY
average_daily_profit_chdrf_stock = chdrf_stock_df['Daily Profit'].mean()
average_daily_profit_spy_stock = spy_stock_df['Daily Profit'].mean()

print("Average Daily Profit for CHDRF Stock: {:.2f}%".format(average_daily_profit_chdrf_stock))
print("Average Daily Profit for SPY Stock: {:.2f}%".format(average_daily_profit_spy_stock))


# # More profitable: long or short positions
# 

# In[17]:


import pandas as pd


chdrf_stock_df = pd.read_csv('/Users/shivaniparab/Downloads/assignment_2/get_stock_data/CHDRF.csv')
spy_stock_df = pd.read_csv('/Users/shivaniparab/Downloads/assignment_2/get_stock_data/SPY.csv')

# Function to calculate daily profit based on the trading strategy
def calc_daily_profit(open_price, adj_close, position):
    if position=='long':
        profit_per_share=(adj_close - open_price)
    elif position=='short':
        profit_per_share=(open_price - adj_close)
    else:
        profit_per_share=0

    return profit_per_share

#Calculating daily profit for your stock
chdrf_stock_df['Daily Profit'] = chdrf_stock_df.apply(lambda row: calc_daily_profit(row['Open'], row['Adj Close'], 'long' if row['Open'] > row['Adj Close'] else 'short'), axis=1)

#Calculating daily profit for SPY
spy_stock_df['Daily Profit'] = spy_stock_df.apply(lambda row: calc_daily_profit(row['Open'], row['Adj Close'], 'long' if row['Open'] > row['Adj Close'] else 'short'), axis=1)

#Calculating average profit for long positions for your stock and SPY
average_profit_long_chdrf_stock = chdrf_stock_df[chdrf_stock_df['Open'] >chdrf_stock_df['Adj Close']]['Daily Profit'].mean()
average_profit_long_spy_stock = spy_stock_df[spy_stock_df['Open'] > spy_stock_df['Adj Close']]['Daily Profit'].mean()

#Calculating average profit for short positions for your stock and SPY
average_profit_short_chdrf_stock = chdrf_stock_df[chdrf_stock_df['Open'] <chdrf_stock_df['Adj Close']]['Daily Profit'].mean()
average_profit_short_spy_stock = spy_stock_df[spy_stock_df['Open'] < spy_stock_df['Adj Close']]['Daily Profit'].mean()

#Determining which is more profitable
if average_profit_long_chdrf_stock > average_profit_short_chdrf_stock:
    more_profitable_position_chdrf_stock = "long"
elif average_profit_long_chdrf_stock < average_profit_short_chdrf_stock:
    more_profitable_position_chdrf_stock = "short"

if average_profit_long_spy_stock > average_profit_short_spy_stock:
    more_profitable_position_spy_stock = "long"
elif average_profit_long_spy_stock < average_profit_short_spy_stock: 
    more_profitable_position_spy_stock = "short"


print("Average Profit for Long Positions (CHDRF Stock): {:.2f}".format(average_profit_long_chdrf_stock))
print("Average Profit for Short Positions (CHDRF Stock): {:.2f}".format(average_profit_short_chdrf_stock))
print("More Profitable Position (CHDRF Stock):", more_profitable_position_chdrf_stock)

print("\nAverage Profit for Long Positions (SPY Stock): {:.2f}".format(average_profit_long_spy_stock))
print("Average Profit for Short Positions (SPY Stock): {:.2f}".format(average_profit_short_spy_stock))
print("More Profitable Position (SPY Stock):", more_profitable_position_spy_stock)


# # Plot of the average profit per trade P (S + L)/|S + L| (over 5 years).

# In[19]:


import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


chdrf_stock_df = pd.read_csv('/Users/shivaniparab/Downloads/assignment_2/get_stock_data/CHDRF.csv')

#Calculating average profit per trade for a given threshold x
def calc_average_profit_per_trade(df, threshold):
    total_profit = 0
    total_trades = 0

    for index, row in df.iterrows():
        open_price = row['Open']
        adj_close = row['Adj Close']
        overnight_return = (adj_close - open_price) / open_price

        if abs (overnight_return) > threshold:
            if open_price > adj_close:
                # Buy - Long position
                profit_per_share = (adj_close - open_price)
                total_profit += profit_per_share
            elif open_price < adj_close:
                # Sell Short - Short position
                profit_per_share = (open_price - adj_close)
                total_profit += profit_per_share

            total_trades += 1

    return (total_profit / total_trades) if total_trades else 0

# Values of x (threshold) ranging from 0 to 10%
threshold_values = np.linspace(0, 0.10, 100)

# Calculating average profit per trade for each threshold
average_profit_per_trade_values = [calc_average_profit_per_trade(chdrf_stock_df, threshold) for threshold in threshold_values]

# Ploting
plt.figure(figsize=(8, 4))
plt.plot(threshold_values*100, average_profit_per_trade_values, label='Average Profit per Trade')
plt.xlabel('Threshold Percentage')
plt.ylabel('Average Profit Per Trade')
plt.title('Impact of Threshold Value (x) on Average Profit Per Trade')
plt.legend()
plt.grid()
plt.show()


# # for long and short positions for both CHDRF stock and S&P-500 (SPY) stock

# In[6]:


# Function to calculate average profit per trade for a given threshold x and position
def calc_average_profit_per_trade(df, threshold, position):
    total_profit = 0
    total_trades = 0

    for index, row in df.iterrows():
        open_price = row['Open']
        adj_close = row['Adj Close']
        overnight_return = (adj_close - open_price) / open_price

        if position == 'long' and open_price > adj_close and abs(overnight_return) > threshold:
            # Buy - Long position
            profit_per_share = (adj_close - open_price)
            total_profit += profit_per_share
            total_trades += 1
        elif position == 'short' and open_price < adj_close and abs(overnight_return) > threshold:
            # Sell Short - Short position
            profit_per_share = (open_price - adj_close)
            total_profit += profit_per_share
            total_trades += 1

    return (total_profit / total_trades) if total_trades else 0

# Values of x (threshold) ranging from 0 to 10%
threshold_values = np.linspace(0, 0.10, 100)

# Calculating average profit per trade for each threshold for long and short positions
average_profit_per_trade_long_chdrf_stock = [calc_average_profit_per_trade(chdrf_stock_df, threshold, 'long') for threshold in threshold_values]
average_profit_per_trade_short_chdrf_stock = [calc_average_profit_per_trade(chdrf_stock_df, threshold, 'short') for threshold in threshold_values]

average_profit_per_trade_long_spy_stock = [calc_average_profit_per_trade(spy_stock_df, threshold, 'long') for threshold in threshold_values]
average_profit_per_trade_short_spy_stock = [calc_average_profit_per_trade(spy_stock_df, threshold, 'short') for threshold in threshold_values]

# Ploting CHDRF
plt.figure(figsize=(8, 4))
plt.plot(threshold_values*100, average_profit_per_trade_long_chdrf_stock, label='Average Profit per Trade (Long) - CHDRF Stock')
plt.plot(threshold_values*100, average_profit_per_trade_short_chdrf_stock, label='Average Profit per Trade (Short) - CHDRF Stock')
plt.xlabel('Threshold (%)')
plt.ylabel('Average Profit per Trade')
plt.title('Impact of Threshold Value (x) on Average Profit per Trade (CHDRF Stock)')
plt.legend()
plt.grid()
plt.show()

# Ploting SPY
plt.figure(figsize=(8, 4))
plt.plot(threshold_values*100, average_profit_per_trade_long_spy_stock, label='Average Profit per Trade (Long) - S&P 500 (SPY) Stock')
plt.plot(threshold_values*100, average_profit_per_trade_short_spy_stock, label='Average Profit per Trade (Short) - S&P 500 (SPY) Stock')
plt.xlabel('Threshold (%)')
plt.ylabel('Average Profit per Trade')
plt.title('Impact of Threshold Value (x) on Average Profit per Trade (S&P 500 (SPY) Stock)')
plt.legend()
plt.grid()
plt.show()


# # Plot of two histograms on the distribution of last digit (cent position) for the ”Open” prices for CHDRF stock and for S&P- 500(SPY) stock.

# In[40]:


# Function to plot the histogram 
def plot_last_digit_histogram(df, security_name):
    # Extract the last digit (cent position) from the "Open" prices
    last_digits = df['Open'].apply(lambda x: int(str(x)[-1]))

    # Plot the histogram
    plt.hist(last_digits)
    plt.xlabel('Last Digit of "Open" Prices')
    plt.ylabel('Frequency')
    plt.title(f'Distribution of Last Digit for {security_name}')
    plt.xticks(range(12))
    plt.grid()
    plt.show()

# Ploting the histograms for CHDRF stock and S&P 500
plot_last_digit_histogram(your_stock_df, 'CHDRF Stock')
plot_last_digit_histogram(spy_df, 'S&P 500 (SPY) Stock')

