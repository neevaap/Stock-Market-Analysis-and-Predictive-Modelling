#!/usr/bin/env python
# coding: utf-8

# # Question 1: implement a Student-t Naive Bayesian classifier (df = 0.5, 1, 5) and compute its accuracy for year 2

# # for chdrf

# In[11]:


import pandas as pd
from scipy import stats
from sklearn.metrics import accuracy_score

# Load data from CSV files
year1_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/chdrf_weekly_return_volatility_2021.csv")
year2_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/chdrf_weekly_return_volatilty_2022.csv")

# Split the data into training and testing sets
X_train = year1_data[["mean_return", "volatility"]].values
y_train = year1_data["Labels"].values
X_test = year2_data[["mean_return", "volatility"]].values
y_test = year2_data["Labels"].values

# Define degrees of freedom values
df_values = [0.5, 1, 5]

for df in df_values:
    # Manually estimate the parameters for each feature
    location_mean_return = X_train[:, 0].mean()
    scale_mean_return = X_train[:, 0].std()
    location_volatility = X_train[:, 1].mean()
    scale_volatility = X_train[:, 1].std()

    # Calculate the density function for the test data
    pdf_mean_return = stats.t.pdf(X_test[:, 0], df, loc=location_mean_return, scale=scale_mean_return)
    pdf_volatility = stats.t.pdf(X_test[:, 1], df, loc=location_volatility, scale=scale_volatility)

    # Combine the densities (e.g., by multiplication) as appropriate for your Naive Bayesian classifier
    combined_pdf = pdf_mean_return * pdf_volatility

    # Make predictions based on the density values
    y_pred = (combined_pdf > 0.5).astype(int)

    # Calculate accuracy
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Accuracy for df={df}: {accuracy}")


# # for spy

# In[18]:


import pandas as pd
from scipy import stats
from sklearn.metrics import accuracy_score

# Load data from CSV files
year1_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/spy_weeky_return_volatility_2021.csv")
year2_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/spy_weeky_return_volatility_2022.csv")

# Split the data into training and testing sets
X_train = year1_data[["mean_return", "volatility"]].values
y_train = year1_data["Labels"].values
X_test = year2_data[["mean_return", "volatility"]].values
y_test = year2_data["Labels"].values

# Define degrees of freedom values
df_values = [0.5, 1, 5]

for df in df_values:
    # Manually estimate the parameters for each feature
    location_mean_return = X_train[:, 0].mean()
    scale_mean_return = X_train[:, 0].std()
    location_volatility = X_train[:, 1].mean()
    scale_volatility = X_train[:, 1].std()

    # Calculate the density function for the test data
    pdf_mean_return = stats.t.pdf(X_test[:, 0], df, loc=location_mean_return, scale=scale_mean_return)
    pdf_volatility = stats.t.pdf(X_test[:, 1], df, loc=location_volatility, scale=scale_volatility)

    # Combine the densities (e.g., by multiplication) as appropriate for your Naive Bayesian classifier
    combined_pdf = pdf_mean_return * pdf_volatility

    # Make predictions based on the density values
    y_pred = (combined_pdf > 0.5).astype(int)

    # Calculate accuracy
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Accuracy for df={df}: {accuracy}")


# # Question 2:compute the confusion matrices for year 2

# # for chdrf

# In[12]:


from sklearn.metrics import confusion_matrix
import pandas as pd
from scipy import stats

# Load data from CSV files
year1_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/chdrf_weekly_return_volatility_2021.csv")
year2_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/chdrf_weekly_return_volatilty_2022.csv")

# Split the data into training and testing sets
X_train = year1_data[["mean_return", "volatility"]].values
y_train = year1_data["Labels"].values
X_test = year2_data[["mean_return", "volatility"]].values
y_test = year2_data["Labels"].values

# Define degrees of freedom values
df_values = [0.5, 1, 5]

for df in df_values:
    # Manually estimate the parameters for each feature
    location_mean_return = X_train[:, 0].mean()
    scale_mean_return = X_train[:, 0].std()
    location_volatility = X_train[:, 1].mean()
    scale_volatility = X_train[:, 1].std()

    # Calculate the density function for the test data
    pdf_mean_return = stats.t.pdf(X_test[:, 0], df, loc=location_mean_return, scale=scale_mean_return)
    pdf_volatility = stats.t.pdf(X_test[:, 1], df, loc=location_volatility, scale=scale_volatility)

    # Combine the densities (e.g., by multiplication) as appropriate for your Naive Bayesian classifier
    combined_pdf = pdf_mean_return * pdf_volatility

    # Make predictions based on the density values
    y_pred = (combined_pdf > 0.5).astype(int)

    # Calculate the confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    print(f"Confusion matrix for df={df}:\n{cm}\n")


# # for spy

# In[23]:


from sklearn.metrics import confusion_matrix
import pandas as pd
from scipy import stats

# Load data from CSV files
year1_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/spy_weeky_return_volatility_2021.csv")
year2_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/spy_weeky_return_volatility_2022.csv")

# Split the data into training and testing sets
X_train = year1_data[["mean_return", "volatility"]].values
y_train = year1_data["Labels"].values
X_test = year2_data[["mean_return", "volatility"]].values
y_test = year2_data["Labels"].values

# Define degrees of freedom values
df_values = [0.5, 1, 5]

for df in df_values:
    # Manually estimate the parameters for each feature
    location_mean_return = X_train[:, 0].mean()
    scale_mean_return = X_train[:, 0].std()
    location_volatility = X_train[:, 1].mean()
    scale_volatility = X_train[:, 1].std()

    # Calculate the density function for the test data
    pdf_mean_return = stats.t.pdf(X_test[:, 0], df, loc=location_mean_return, scale=scale_mean_return)
    pdf_volatility = stats.t.pdf(X_test[:, 1], df, loc=location_volatility, scale=scale_volatility)

    # Combine the densities (e.g., by multiplication) as appropriate for your Naive Bayesian classifier
    combined_pdf = pdf_mean_return * pdf_volatility

    # Make predictions based on the density values
    y_pred = (combined_pdf > 0.5).astype(int)

    # Calculate the confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    print(f"Confusion matrix for df={df}:\n{cm}\n")


# # Question 3:what is true positive rate and true negative rate for year 2

# # for chdrf

# In[25]:


from sklearn.metrics import confusion_matrix
import pandas as pd
from scipy import stats

# Load data from CSV files
year1_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/chdrf_weekly_return_volatility_2021.csv")
year2_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/chdrf_weekly_return_volatilty_2022.csv")

# Split the data into training and testing sets
X_train = year1_data[["mean_return", "volatility"]].values
y_train = year1_data["Labels"].values
X_test = year2_data[["mean_return", "volatility"]].values
y_test = year2_data["Labels"].values

# Define degrees of freedom values
df_values = [0.5, 1, 5]

for df in df_values:
    # Manually estimate the parameters for each feature
    location_mean_return = X_train[:, 0].mean()
    scale_mean_return = X_train[:, 0].std()
    location_volatility = X_train[:, 1].mean()
    scale_volatility = X_train[:, 1].std()

    # Calculate the density function for the test data
    pdf_mean_return = stats.t.pdf(X_test[:, 0], df, loc=location_mean_return, scale=scale_mean_return)
    pdf_volatility = stats.t.pdf(X_test[:, 1], df, loc=location_volatility, scale=scale_volatility)

    # Combine the densities (e.g., by multiplication) as appropriate for your Naive Bayesian classifier
    combined_pdf = pdf_mean_return * pdf_volatility

    # Set a threshold for classification
    threshold = 0.5

    # Make predictions based on the density values
    y_pred = (combined_pdf > threshold).astype(int)

    # Calculate the confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    
    # Calculate True Positive Rate (Sensitivity)
    tp = cm[1, 1]
    fn = cm[1, 0]
    sensitivity = tp / (tp + fn)

    # Calculate True Negative Rate (Specificity)
    tn = cm[0, 0]
    fp = cm[0, 1]
    specificity = tn / (tn + fp)

    print(f"Confusion matrix for df={df}:\n{cm}")
    print(f"True Positive Rate (Sensitivity) for df={df}: {sensitivity}")
    print(f"True Negative Rate (Specificity) for df={df}: {specificity}\n")



# # for spy

# In[26]:


from sklearn.metrics import confusion_matrix
import pandas as pd
from scipy import stats

# Load data from CSV files
year1_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/spy_weeky_return_volatility_2021.csv")
year2_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/spy_weeky_return_volatility_2022.csv")

# Split the data into training and testing sets
X_train = year1_data[["mean_return", "volatility"]].values
y_train = year1_data["Labels"].values
X_test = year2_data[["mean_return", "volatility"]].values
y_test = year2_data["Labels"].values

# Define degrees of freedom values
df_values = [0.5, 1, 5]

for df in df_values:
    # Manually estimate the parameters for each feature
    location_mean_return = X_train[:, 0].mean()
    scale_mean_return = X_train[:, 0].std()
    location_volatility = X_train[:, 1].mean()
    scale_volatility = X_train[:, 1].std()

    # Calculate the density function for the test data
    pdf_mean_return = stats.t.pdf(X_test[:, 0], df, loc=location_mean_return, scale=scale_mean_return)
    pdf_volatility = stats.t.pdf(X_test[:, 1], df, loc=location_volatility, scale=scale_volatility)

    # Combine the densities (e.g., by multiplication) as appropriate for your Naive Bayesian classifier
    combined_pdf = pdf_mean_return * pdf_volatility

    # Set a threshold for classification
    threshold = 0.5

    # Make predictions based on the density values
    y_pred = (combined_pdf > threshold).astype(int)

    # Calculate the confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    
    # Calculate True Positive Rate (Sensitivity)
    tp = cm[1, 1]
    fn = cm[1, 0]
    sensitivity = tp / (tp + fn)

    # Calculate True Negative Rate (Specificity)
    tn = cm[0, 0]
    fp = cm[0, 1]
    specificity = tn / (tn + fp)

    print(f"Confusion matrix for df={df}:\n{cm}")
    print(f"True Positive Rate (Sensitivity) for df={df}: {sensitivity}")
    print(f"True Negative Rate (Specificity) for df={df}: {specificity}\n")



# # Question 5: for the best value of df, implement a trading strategy basedon your labels for year 2 and compare the performance with the ”buy-and-hold” strategy. Which strategy results in a larger amount at the end of the year?

# # for chdrf:

# In[22]:


import pandas as pd
import numpy as np

# Load data from CSV files
year2_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/chdrf_weekly_return_volatilty_2022.csv")

# Define the initial cash and the initial asset holdings
initial_cash = 100  
initial_asset_holding = 0  # No assets held initially

# Define the 'df' value for the Student-t distribution
df = 1  

# Extract labels and asset prices from year 2 data
labels = year2_data["Labels"].values
asset_prices = year2_data["mean_return"].values  

# Initialize variables to keep track of the portfolio
cash = initial_cash
asset_holding = initial_asset_holding

# Implement the trading strategy based on labels
for i in range(len(labels)):
    if labels[i] == 1:  # Buy signal
        # Calculate the amount of asset to buy (e.g., you can invest a fixed percentage of your cash)
        buy_amount = 0.2 * cash
        # Update the asset holding and cash accordingly
        asset_holding += buy_amount / asset_prices[i]
        cash -= buy_amount
   
    
# Calculate the portfolio value at the end of the year
portfolio_value = cash + asset_holding * asset_prices[-1]

# Implement the buy-and-hold strategy
# In this strategy, you buy the same amount of assets at the beginning of the year and hold them.
buy_and_hold_asset_holding = initial_cash / asset_prices[0]
buy_and_hold_portfolio_value = buy_and_hold_asset_holding * asset_prices[-1]

# Compare the performance of the two strategies
print(f"Portfolio value with the trading strategy: ${portfolio_value:.2f}")
print(f"Portfolio value with buy-and-hold strategy: ${buy_and_hold_portfolio_value:.2f}")


# # for spy

# In[27]:


import pandas as pd
import numpy as np

# Load data from CSV files
year2_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/spy_weeky_return_volatility_2022.csv")

# Define the initial cash and the initial asset holdings
initial_cash = 100  
initial_asset_holding = 0  # No assets held initially

# Define the 'df' value for the Student-t distribution
df = 1 

# Extract labels and asset prices from year 2 data
labels = year2_data["Labels"].values
asset_prices = year2_data["mean_return"].values  

# Initialize variables to keep track of the portfolio
cash = initial_cash
asset_holding = initial_asset_holding

# Implement the trading strategy based on labels
for i in range(len(labels)):
    if labels[i] == 1:  # Buy signal
        # Calculate the amount of asset to buy (e.g., you can invest a fixed percentage of your cash)
        buy_amount = 0.2 * cash
        # Update the asset holding and cash accordingly
        asset_holding += buy_amount / asset_prices[i]
        cash -= buy_amount
   
    
# Calculate the portfolio value at the end of the year
portfolio_value = cash + asset_holding * asset_prices[-1]

# Implement the buy-and-hold strategy
# In this strategy, you buy the same amount of assets at the beginning of the year and hold them.
buy_and_hold_asset_holding = initial_cash / asset_prices[0]
buy_and_hold_portfolio_value = buy_and_hold_asset_holding * asset_prices[-1]

# Compare the performance of the two strategies
print(f"Portfolio value with the trading strategy: ${portfolio_value:.2f}")
print(f"Portfolio value with buy-and-hold strategy: ${buy_and_hold_portfolio_value:.2f}")

