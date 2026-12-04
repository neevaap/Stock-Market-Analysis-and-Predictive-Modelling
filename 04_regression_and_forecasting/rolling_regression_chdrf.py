#!/usr/bin/env python
# coding: utf-8

# # for Chdrf

# # Question 1: take W = 5, 6, . . . , 30 and consider your data for year 1.For each W in the specified range, compute your average P/L per trade and plot it: on x-axis you plot the valuesof W and on the y axis you plot profit and loss per trade. What is the optimal value W∗of W?

# In[3]:


import pandas as pd
import numpy as np 
from scipy.stats import f
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score

# Read the CSV file into a Pandas DataFrame
data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assg8/chdrf_year1_weekly_new.csv')

#Calculate W
W_values = range(5, 31)
average_profit_loss = []

for W in W_values:
    profit_loss = 0
    position = 0  # 0: no position, 1: long position, -1: short position

   
    for i in range(len(data)):
        if i + W >= len(data) or data['Year'][i] > 2021:
            break  

        
        X = np.arange(W)  
        y = data['Adj Close'].iloc[i:i+W].values
        model = np.polyfit(X, y, 1)
        P_star = model[0] * W + model[1]

        PW = data['Adj Close'].iloc[i + W - 1]

        if P_star > PW:
            if position == 0:
                
                position = 1
                position_size = 100 / PW
            elif position == -1:
                
                position = 0
                profit_loss += position_size * (PW - data['Adj Close'].iloc[i - 1])
        elif P_star < PW:
            if position == 0:
               
                position = -1
                position_size = 100 / PW
            elif position == 1:
                
                position = 0
                profit_loss += position_size * (data['Adj Close'].iloc[i - 1] - PW)

    average_profit_loss.append(profit_loss / len(data))


optimal_W = W_values[np.argmax(average_profit_loss)]
print(optimal_W)


# In[4]:


#plot
plt.plot(W_values, average_profit_loss)
plt.xlabel('W')
plt.ylabel('Average Profit/Loss per Trade')
plt.title('Average Profit/Loss per Trade for Different W Values')
plt.grid()
plt.show()

print(f"The optimal value of W∗ is: {optimal_W}")


# #  Question 2: use the value of W∗ from year 1 and consider year 2. For every day in year 2, take the previous W∗ days, compute linear regression and compute the value of r2 for that day. Plot the graph of r2 for year 2. What is the average r2. How well does it explain price movements?

# In[6]:


import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score

# Read the CSV file into a Pandas DataFrame
data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assg8/chdrf_year2_weekly_new.csv')

# Filter data for the year 2022
data_2022 = data[data['Year'] == 2022]

# Calculate daily returns
data_2022['Daily_Return'] = data_2022['Adj Close'].pct_change()

W_star = 16
r_squared_values = []

for i in range(W_star, len(data_2022)):
    X = np.arange(W_star).reshape(-1, 1)
    y = data_2022['Adj Close'].iloc[i - W_star:i].values

    model = LinearRegression()
    model.fit(X, y)

    y_pred = model.predict(X)

    r_squared = r2_score(y, y_pred)
    r_squared_values.append(r_squared)

#plot
plt.figure(figsize=(12, 6))
plt.plot(data_2022.index[W_star:], r_squared_values)
plt.xlabel('Week Index')
plt.ylabel('R-squared')
plt.title('R-squared for Year 2022')
plt.grid()
plt.show()

average_r_squared = np.mean(r_squared_values)
print(f"The average R-squared value for year 2022 is: {average_r_squared}")


# # Question 3: take the optimal value of W∗ from year 1 and use it to implement the above trading strategy for year 2. How many ”long position” and ’short position” transactions did you have in year 2?

# In[7]:


W_star = 11


position = 0  # 0: no position, 1: long position, -1: short position
long_transactions = 0
short_transactions = 0


for i in range(W_star, len(data_2022)):
    
    X = np.arange(W_star).reshape(-1, 1)
    y = data_2022['Adj Close'].iloc[i - W_star:i].values


    model = np.polyfit(X.ravel(), y, 1)
    P_star = model[0] * W_star + model[1]
    PW = data_2022['Adj Close'].iloc[i - 1]

    if P_star > PW:
        if position == 0:

            position = 1
            long_transactions += 1
        elif position == -1:

            position = 0
    elif P_star < PW:
        if position == 0:

            position = -1
            short_transactions += 1
        elif position == 1:

            position = 0

print(f"Number of long position transactions in year 2: {long_transactions}")
print(f"Number of short position transactions in year 2: {short_transactions}")


# # Question 4: what is the average profit/loss per ”long position” trade and per ”short position” trades in year 2?

# In[8]:


position = 0  
long_transactions = 0
short_transactions = 0


long_profits = 0
long_trade_count = 0
short_profits = 0
short_trade_count = 0

position_size = 0
entry_price = 0

for i in range(W_star, len(data_2022)):
    
    y = data_2022['Adj Close'].iloc[i - W_star:i].values

    
    X = range(1, W_star + 1)
    model = np.polyfit(X, y, 1)
    P_star = model[0] * W_star + model[1]
    PW = data_2022['Adj Close'].iloc[i - 1]

    if P_star > PW:
        if position == 0:
            
            position_size = 100 / PW
            entry_price = PW
            position = 1
            long_transactions += 1
        elif position == -1:
            
            position = 0
            short_profits += position_size * (entry_price - PW)
    elif P_star < PW:
        if position == 0:
           
            position_size = 100 / PW
            entry_price = PW
            position = -1
            short_transactions += 1
        elif position == 1:
            
            position = 0
            long_profits += position_size * (PW - entry_price)


average_long_profit_loss = long_profits / long_transactions
average_short_profit_loss = short_profits / short_transactions

print(f"Average profit/loss per 'long position' trade in year 2: {average_long_profit_loss:.2f}")
print(f"Average profit/loss per 'short position' trade in year 2: {average_short_profit_loss:.2f}")



# # Question 5: what is the average number of days for long position and short position transactions in year 2?

# In[9]:


long_position_duration = 0
short_position_duration = 0


for i in range(W_star, len(data_2022)):
   
    y = data_2022['Adj Close'].iloc[i - W_star:i].values

    
    X = range(1, W_star + 1)
    model = np.polyfit(X, y, 1)
    P_star = model[0] * W_star + model[1]
    PW = data_2022['Adj Close'].iloc[i - 1]

    if P_star > PW:
        if position == 0:
            
            position_size = 100 / PW
            
            entry_price = PW
            position = 1
            long_transactions += 1
        elif position == -1:
            
            position = 0
            short_profits += position_size * (entry_price - PW)
            short_position_duration += 1
            position_size = 0
    elif P_star < PW:
        if position == 0:
           
            position_size = 100 / PW
            entry_price = PW
            position = -1
            short_transactions += 1
        elif position == 1:
            
            position = 0
            long_profits += position_size * (PW - entry_price)
            long_position_duration += 1
            position_size = 0


average_long_duration = long_position_duration / long_transactions if long_transactions > 0 else 0
average_short_duration = short_position_duration / short_transactions if short_transactions > 0 else 0

print(f"Average number of days for 'long position' transactions in year 2: {average_long_duration:.2f}")
print(f"Average number of days for 'short position' transactions in year 2: {average_short_duration:.2f}")



# In[ ]:




