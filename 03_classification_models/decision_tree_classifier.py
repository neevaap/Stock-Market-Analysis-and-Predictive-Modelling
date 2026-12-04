#!/usr/bin/env python
# coding: utf-8

# # Questions:
# 1. implement a decision tree and compute its accuracy for year2
# 2. compute the confusion matrix for year 2
# 3. what is true positive rate and true negative rate for year 2?

# # for CHDRF

# In[7]:


import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Load the data for year 1 and year 2
year1_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/chdrf_weekly_return_volatility_2021.csv')
year2_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/chdrf_weekly_return_volatilty_2022.csv')

# Extract features and labels for year 1
X_year1 = year1_data[['mean_return', 'volatility']]
y_year1 = year1_data['Labels']

# Extract features and labels for year 2
X_year2 = year2_data[['mean_return', 'volatility']]
y_year2 = year2_data['Labels']

# Create a Decision Tree Classifier
clf = DecisionTreeClassifier(criterion='entropy')

# Train the classifier on year 1 data
clf.fit(X_year1, y_year1)

# Predict labels for year 2 data
predicted_labels_year2 = clf.predict(X_year2)

# Compute accuracy for year 2
accuracy_year2 = accuracy_score(y_year2, predicted_labels_year2)
print(f'Accuracy on year 2: {accuracy_year2}')

# Compute confusion matrix for year 2
conf_matrix_year2 = confusion_matrix(y_year2, predicted_labels_year2)
print('Confusion Matrix for Year 2:')
print(conf_matrix_year2)

# Calculate true positive rate (sensitivity)
true_positive_rate = conf_matrix_year2[1, 1] / (conf_matrix_year2[1, 1] + conf_matrix_year2[1, 0])

# Calculate true negative rate (specificity)
true_negative_rate = conf_matrix_year2[0, 0] / (conf_matrix_year2[0, 0] + conf_matrix_year2[0, 1])

print(f'True Positive Rate (Sensitivity): {true_positive_rate}')
print(f'True Negative Rate (Specificity): {true_negative_rate}')


# # for SPY

# In[10]:


import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Load the data for year 1 and year 2
year1_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/spy_weeky_return_volatility_2021.csv')
year2_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/spy_weeky_return_volatility_2022.csv')

# Extract features and labels for year 1
X_year1 = year1_data[['mean_return', 'volatility']]
y_year1 = year1_data['Labels']

# Extract features and labels for year 2
X_year2 = year2_data[['mean_return', 'volatility']]
y_year2 = year2_data['Labels']

# Create a Decision Tree Classifier
clf = DecisionTreeClassifier(criterion='entropy')

# Train the classifier on year 1 data
clf.fit(X_year1, y_year1)

# Predict labels for year 2 data
predicted_labels_year2 = clf.predict(X_year2)

# Compute accuracy for year 2
accuracy_year2 = accuracy_score(y_year2, predicted_labels_year2)
print(f'Accuracy on year 2: {accuracy_year2}')

# Compute confusion matrix for year 2
conf_matrix_year2 = confusion_matrix(y_year2, predicted_labels_year2)
print('Confusion Matrix for Year 2:')
print(conf_matrix_year2)

# Calculate true positive rate (sensitivity)
true_positive_rate = conf_matrix_year2[1, 1] / (conf_matrix_year2[1, 1] + conf_matrix_year2[1, 0])

# Calculate true negative rate (specificity)
true_negative_rate = conf_matrix_year2[0, 0] / (conf_matrix_year2[0, 0] + conf_matrix_year2[0, 1])

print(f'True Positive Rate (Sensitivity): {true_positive_rate}')
print(f'True Negative Rate (Specificity): {true_negative_rate}')


# # 
# 4. implement a trading strategy based on your labels for year 2 and compare the performance with the ”buy-and-hold” strategy. Which strategy results in a larger amount at the end of the year?

# #  for CHDRF

# In[8]:


import pandas as pd

# Load the data for year 2
year2_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/chdrf_weekly_return_volatilty_2022.csv')


labels_year2 = year2_data['Labels']

# Initialize variables for tracking portfolio value
initial_balance = 100 
balance = initial_balance
stock_quantity = 0  

# Implement the trading strategy
for i in range(len(labels_year2)):
    label = labels_year2[i]

    if label == 1:  # Buy
        stock_quantity += 1
        balance -= year2_data['mean_return'][i]

    elif label == 0:  # Sell
        stock_quantity -= 1
        balance += year2_data['mean_return'][i]

# Calculate the final portfolio value for the trading strategy
final_balance_strategy = balance + stock_quantity * year2_data['mean_return'].iloc[-1]

# Implement the "buy-and-hold" strategy
buy_and_hold_balance = initial_balance + stock_quantity * year2_data['mean_return'].iloc[-1]

# Compare the final balances
print(f'Final balance for the trading strategy: ${final_balance_strategy:.2f}')
print(f'Final balance for the buy-and-hold strategy: ${buy_and_hold_balance:.2f}')


# # for SPY

# In[9]:


import pandas as pd

# Load the data for year 2
year2_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/spy_weeky_return_volatility_2022.csv')


labels_year2 = year2_data['Labels']

# Initialize variables for tracking portfolio value
initial_balance = 100 
balance = initial_balance
stock_quantity = 0  

# Implement the trading strategy
for i in range(len(labels_year2)):
    label = labels_year2[i]

    if label == 1:  # Buy
        stock_quantity += 1
        balance -= year2_data['mean_return'][i]

    elif label == 0:  # Sell
        stock_quantity -= 1
        balance += year2_data['mean_return'][i]

# Calculate the final portfolio value for the trading strategy
final_balance_strategy = balance + stock_quantity * year2_data['mean_return'].iloc[-1]

# Implement the "buy-and-hold" strategy
buy_and_hold_balance = initial_balance + stock_quantity * year2_data['mean_return'].iloc[-1]

# Compare the final balances
print(f'Final balance for the trading strategy: ${final_balance_strategy:.2f}')
print(f'Final balance for the buy-and-hold strategy: ${buy_and_hold_balance:.2f}')


# In[ ]:




