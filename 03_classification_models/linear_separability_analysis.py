#!/usr/bin/env python
# coding: utf-8

# # 1. Take year 1 and examine the plot of your labels. Construct a reduced dataset by removing some green and red points so that you can draw a line separating the points. Compute the equation of such a line (many solutions are possible)

# In[1]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV data for Year 1
year1_data = pd.read_csv('/Users/shivaniparab/Documents/Shivani_Parab_Assginment4/chdrf_weekly_return_volatility_2021.csv')

# Extract data for plotting
year1_µ = year1_data['mean_return']
year1_σ = year1_data['volatility']
year1_labels = year1_data['Labels']
year1_week_ids = year1_data['Week_Number']

# Find the indices for week 41 and 46
index_to_remove = year1_week_ids[year1_week_ids.isin([31, 46, 40, 49, 51])].index

# Remove the selected points
reduced_µ = year1_µ.drop(index_to_remove)
reduced_σ = year1_σ.drop(index_to_remove)
reduced_labels = year1_labels.drop(index_to_remove)
reduced_week_ids = year1_week_ids.drop(index_to_remove)

# Plot the original data points
plt.figure(figsize=(10, 6))
plt.scatter(reduced_µ, reduced_σ, c=['red' if label == 0 else 'green' for label in reduced_labels], s=50, label='Reduced Data')

# Adjust the slope and y-intercept to achieve the desired line position and angle
m = 3.2  # Adjust the slope (larger value for a steeper line)
b = 1.2  # Adjust the y-intercept (positive values move the line up, negative values move it down)

# Plot the separating line with the adjusted parameters
x_line = np.linspace(min(reduced_µ), max(reduced_µ), 100)
y_line_adjusted = m * x_line + b
plt.plot(x_line, y_line_adjusted, color='blue', label='Adjusted Separating Line')

# Annotate each point with its week number
for i, week_id in enumerate(reduced_week_ids):
    plt.annotate(week_id, (reduced_µ.values[i], reduced_σ.values[i]), textcoords="offset points", xytext=(0, 10), ha='center')

plt.xlabel('µ')
plt.ylabel('σ')
plt.title('CHDRF 2021 Data')
plt.legend()
plt.grid(True)
plt.show()

# Print the equation of the adjusted separating line
print("Equation of the adjusted separating line: σ = {:.4f} * µ + {:.4f}".format(m, b))


# In[2]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV data for Year 1
year1_data = pd.read_csv('/Users/shivaniparab/Documents/Shivani_Parab_Assginment4/spy_weeky_return_volatility_2021.csv')

# Extract data for plotting
year1_µ = year1_data['mean_return']
year1_σ = year1_data['volatility']
year1_labels = year1_data['Labels']
year1_week_ids = year1_data['Week_Number']

# Find the indices for week 41 and 46
index_to_remove = year1_week_ids[year1_week_ids.isin([17,3,16,9,52])].index

# Remove the selected points
reduced_µ = year1_µ.drop(index_to_remove)
reduced_σ = year1_σ.drop(index_to_remove)
reduced_labels = year1_labels.drop(index_to_remove)
reduced_week_ids = year1_week_ids.drop(index_to_remove)

# Plot the original data points
plt.figure(figsize=(10, 6))
plt.scatter(reduced_µ, reduced_σ, c=['red' if label == 0 else 'green' for label in reduced_labels], s=50, label='Reduced Data')

# Adjust the slope and y-intercept to achieve the desired line position and angle
m = 16.2  # Adjust the slope (larger value for a steeper line)
b = 1.2  # Adjust the y-intercept (positive values move the line up, negative values move it down)

# Plot the separating line with the adjusted parameters
x_line = np.linspace(min(reduced_µ), max(reduced_µ), 100)
y_line_adjusted = m * x_line + b
plt.plot(x_line, y_line_adjusted, color='blue', label='Adjusted Separating Line')

# Annotate each point with its week number
for i, week_id in enumerate(reduced_week_ids):
    plt.annotate(week_id, (reduced_µ.values[i], reduced_σ.values[i]), textcoords="offset points", xytext=(0, 10), ha='center')

plt.xlabel('µ')
plt.ylabel('σ')
plt.title('SPY 2021 Data')
plt.legend()
plt.grid(True)
plt.show()

# Print the equation of the adjusted separating line
print("Equation of the adjusted separating line: σ = {:.4f} * µ + {:.4f}".format(m, b))


# # 2. Take this line and use it to assign labels for year 2

# In[3]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV data for Year 1
year1_data = pd.read_csv('/Users/shivaniparab/Documents/Shivani_Parab_Assginment4/chdrf_weekly_return_volatilty_2022.csv')

# Extract data for plotting
year1_µ = year1_data['mean_return']
year1_σ = year1_data['volatility']
year1_labels = year1_data['Labels']
year1_week_ids = year1_data['Week_Number']

# Find the indices for week 41 and 46
index_to_remove = year1_week_ids[year1_week_ids.isin([31, 46, 40, 49, 51])].index

# Remove the selected points
reduced_µ = year1_µ.drop(index_to_remove)
reduced_σ = year1_σ.drop(index_to_remove)
reduced_labels = year1_labels.drop(index_to_remove)
reduced_week_ids = year1_week_ids.drop(index_to_remove)

# Plot the original data points
plt.figure(figsize=(10, 6))
plt.scatter(reduced_µ, reduced_σ, c=['red' if label == 0 else 'green' for label in reduced_labels], s=50, label='Reduced Data')

# Adjust the slope and y-intercept to achieve the desired line position and angle
m = 3.2  # Adjust the slope (larger value for a steeper line)
b = 1.2  # Adjust the y-intercept (positive values move the line up, negative values move it down)

# Plot the separating line with the adjusted parameters
x_line = np.linspace(min(reduced_µ), max(reduced_µ), 100)
y_line_adjusted = m * x_line + b
plt.plot(x_line, y_line_adjusted, color='blue', label='Adjusted Separating Line')

# Annotate each point with its week number
for i, week_id in enumerate(reduced_week_ids):
    plt.annotate(week_id, (reduced_µ.values[i], reduced_σ.values[i]), textcoords="offset points", xytext=(0, 10), ha='center')

plt.xlabel('µ')
plt.ylabel('σ')
plt.title('CHDRF 2021 Data')
plt.legend()
plt.grid(True)
plt.show()

# Print the equation of the adjusted separating line
print("Equation of the adjusted separating line: σ = {:.4f} * µ + {:.4f}".format(m, b))


# In[4]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Load the CSV data for Year 1
year1_data = pd.read_csv('/Users/shivaniparab/Documents/Shivani_Parab_Assginment4/spy_weeky_return_volatility_2022.csv')

# Extract data for plotting
year1_µ = year1_data['mean_return']
year1_σ = year1_data['volatility']
year1_labels = year1_data['Labels']
year1_week_ids = year1_data['Week_Number']

# Find the indices for week 41 and 46
index_to_remove = year1_week_ids[year1_week_ids.isin([17,3,16,9,52])].index

# Remove the selected points
reduced_µ = year1_µ.drop(index_to_remove)
reduced_σ = year1_σ.drop(index_to_remove)
reduced_labels = year1_labels.drop(index_to_remove)
reduced_week_ids = year1_week_ids.drop(index_to_remove)

# Plot the original data points
plt.figure(figsize=(10, 6))
plt.scatter(reduced_µ, reduced_σ, c=['red' if label == 0 else 'green' for label in reduced_labels], s=50, label='Reduced Data')

# Adjust the slope and y-intercept to achieve the desired line position and angle
m = 16.2  # Adjust the slope (larger value for a steeper line)
b = 1.2  # Adjust the y-intercept (positive values move the line up, negative values move it down)

# Plot the separating line with the adjusted parameters
x_line = np.linspace(min(reduced_µ), max(reduced_µ), 100)
y_line_adjusted = m * x_line + b
plt.plot(x_line, y_line_adjusted, color='blue', label='Adjusted Separating Line')

# Annotate each point with its week number
for i, week_id in enumerate(reduced_week_ids):
    plt.annotate(week_id, (reduced_µ.values[i], reduced_σ.values[i]), textcoords="offset points", xytext=(0, 10), ha='center')

plt.xlabel('µ')
plt.ylabel('σ')
plt.title('SPY 2021 Data')
plt.legend()
plt.grid(True)
plt.show()

# Print the equation of the adjusted separating line
print("Equation of the adjusted separating line: σ = {:.4f} * µ + {:.4f}".format(m, b))


# # 3. Implement a trading strategy based on your labels for year 2.

# In[8]:


year2_data = pd.read_csv('/Users/shivaniparab/Documents/Shivani_Parab_Assginment4/chdrf_weekly_return_volatilty_2022.csv')

# Extract data for plotting
year2_µ = year1_data['mean_return']
year2_σ = year1_data['volatility']
year2_labels = year1_data['Labels']
year2_week_ids = year1_data['Week_Number']

# Assuming you have the data for Year 2 loaded in 'year2_data'
# Assuming you have 'year2_µ' and 'year2_σ' for Year 2

# Use the separating line equation to assign labels for Year 2
year2_labels = (year2_σ > m * year2_µ + b).astype(int)


# Implement a simple trading strategy
capital = 100  # Starting capital in dollars
shares = 0     # Number of shares bought

# Print mean returns and trading decisions for each week
for i in range(len(year2_labels)):
    print(f"Week {year2_week_ids[i]}: Mean Return = {year2_µ[i]:.2f}, Label = {year2_labels[i]}")
    if year2_labels[i] == 1 and year2_µ[i] > 0:
        print(f"    Bought {shares} shares at week {year2_week_ids[i]}")
        shares = capital / year2_µ[i]
        capital -= shares * year2_µ[i]  # Update capital after buying
    elif year2_labels[i] == 0 and shares > 0:
        print(f"    Sold {shares} shares at week {year2_week_ids[i]}")
        capital += shares * year2_µ[i]  # Update capital after selling
        shares = 0

# Print final capital
print("Final capital after trading strategy for Year 2:", capital)


# In[6]:


year2_data = pd.read_csv('/Users/shivaniparab/Documents/Shivani_Parab_Assginment4/spy_weeky_return_volatility_2021.csv')

# Extract data for plotting
year2_µ = year1_data['mean_return']
year2_σ = year1_data['volatility']
year2_labels = year1_data['Labels']
year2_week_ids = year1_data['Week_Number']

# Assuming you have the data for Year 2 loaded in 'year2_data'
# Assuming you have 'year2_µ' and 'year2_σ' for Year 2

# Use the separating line equation to assign labels for Year 2
year2_labels = (year2_σ > m * year2_µ + b).astype(int)


# Implement a simple trading strategy
capital = 100  # Starting capital in dollars
shares = 0     # Number of shares bought

# Print mean returns and trading decisions for each week
for i in range(len(year2_labels)):
    print(f"Week {year2_week_ids[i]}: Mean Return = {year2_µ[i]:.2f}, Label = {year2_labels[i]}")
    if year2_labels[i] == 1 and year2_µ[i] > 0:
        print(f"    Bought {shares} shares at week {year2_week_ids[i]}")
        shares = capital / year2_µ[i]
        capital -= shares * year2_µ[i]  # Update capital after buying
    elif year2_labels[i] == 0 and shares > 0:
        print(f"    Sold {shares} shares at week {year2_week_ids[i]}")
        capital += shares * year2_µ[i]  # Update capital after selling
        shares = 0

# Print final capital
print("Final capital after trading strategy for Year 2:", capital)


# In[10]:


import numpy as np
import matplotlib.pyplot as plt

year2_data = pd.read_csv('/Users/shivaniparab/Documents/Shivani_Parab_Assginment4/chdrf_weekly_return_volatilty_2022.csv')

# Extract data for plotting
year2_µ = year1_data['mean_return']
year2_σ = year1_data['volatility']
year2_labels = year1_data['Labels']
year2_week_ids = year1_data['Week_Number']

slope = 16.2000  # Adjust this based on your line
intercept = 1.2000  # Adjust this based on your line

# Sample data for Year 2 (µ and σ)
year2_µ = np.random.random(50) * 0.8  # Example: Generate random µ values
year2_σ = slope * year2_µ + intercept + np.random.normal(scale=0.1, size=50)  # Generate σ using the line equation

# Assign labels for Year 2 based on the separating line
year2_labels = [1 if σ_val > (slope * µ_val + intercept) else 0 for µ_val, σ_val in zip(year2_µ, year2_σ)]

# Implement a basic trading strategy
cash = 100  # Starting cash
shares = 0  # Initial shares
portfolio_value = []  # Track portfolio value over time

for i in range(len(year2_labels)):
    if year2_labels[i] == 1:  # Buy
        shares = cash / year2_µ[i]
        cash = 0
    elif year2_labels[i] == 0:  # Sell
        cash = shares * year2_µ[i]
        shares = 0

    portfolio_value.append(cash + shares * year2_µ[i])

# Plot the portfolio value over time
plt.figure(figsize=(10, 6))
plt.plot(portfolio_value, label='Portfolio Value')
plt.xlabel('Week')
plt.ylabel('Portfolio Value ($)')
plt.title('Portfolio Value Over Time with Trading Strategy')
plt.legend()
plt.grid(True)
plt.show()


# In[9]:


import numpy as np
import matplotlib.pyplot as plt

year2_data = pd.read_csv('/Users/shivaniparab/Documents/Shivani_Parab_Assginment4/spy_weeky_return_volatility_2021.csv')

# Extract data for plotting
year2_µ = year1_data['mean_return']
year2_σ = year1_data['volatility']
year2_labels = year1_data['Labels']
year2_week_ids = year1_data['Week_Number']

slope = 16.2000  # Adjust this based on your line
intercept = 1.2000  # Adjust this based on your line

# Sample data for Year 2 (µ and σ)
year2_µ = np.random.random(50) * 0.8  # Example: Generate random µ values
year2_σ = slope * year2_µ + intercept + np.random.normal(scale=0.1, size=50)  # Generate σ using the line equation

# Assign labels for Year 2 based on the separating line
year2_labels = [1 if σ_val > (slope * µ_val + intercept) else 0 for µ_val, σ_val in zip(year2_µ, year2_σ)]

# Implement a basic trading strategy
cash = 100  # Starting cash
shares = 0  # Initial shares
portfolio_value = []  # Track portfolio value over time

for i in range(len(year2_labels)):
    if year2_labels[i] == 1:  # Buy
        shares = cash / year2_µ[i]
        cash = 0
    elif year2_labels[i] == 0:  # Sell
        cash = shares * year2_µ[i]
        shares = 0

    portfolio_value.append(cash + shares * year2_µ[i])

# Plot the portfolio value over time
plt.figure(figsize=(10, 6))
plt.plot(portfolio_value, label='Portfolio Value')
plt.xlabel('Week')
plt.ylabel('Portfolio Value ($)')
plt.title('Portfolio Value Over Time with Trading Strategy')
plt.legend()
plt.grid(True)
plt.show()

