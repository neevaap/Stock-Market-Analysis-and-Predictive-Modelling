#!/usr/bin/env python
# coding: utf-8

# # Questions:
# 1. take N = 1, . . . , 10 and d = 1, 2, . . . , 5. For each value of N and d construct a random tree classifier (use ”entropy”as splitting criteria - this is the default) use your year 1 labels as training set and compute the error rate for year 2.Plot your error rates and find the best combination of N and d.

# # for CHDRF

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load the data for year 1 and year 2
year1_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/chdrf_weekly_return_volatility_2021.csv')
year2_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/chdrf_weekly_return_volatilty_2022.csv')


features_columns = ['mean_return', 'volatility']
label_column = 'Labels'

# Prepare the data for training and testing
X_train = year1_data[features_columns]
y_train = year1_data[label_column]
X_test = year2_data[features_columns]
y_test = year2_data[label_column]

# Values for N and d
N_values = range(1, 11)
d_values = range(1, 6)

# Initialize a dictionary to store error rates for different N and d values
error_rates = {}

# Iterate over different values of N and d
for N in N_values:
    for d in d_values:
        # Create the Random Forest Classifier
        rf_classifier = RandomForestClassifier(n_estimators=N, max_depth=d, random_state=42, criterion='entropy')

        # Train the classifier
        rf_classifier.fit(X_train, y_train)

        # Predict labels for year 2
        y_pred = rf_classifier.predict(X_test)

        # Compute error rate and store it in the dictionary
        error_rate = 1 - accuracy_score(y_test, y_pred)
        error_rates[(N, d)] = error_rate

# Extract N, d, and error rates for plotting
N_list, d_list = zip(*error_rates.keys())
error_rate_list = list(error_rates.values())

# Plotting
fig = plt.figure(figsize=(10, 6))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(N_list, d_list, error_rate_list, c='r', marker='o')
ax.set_xlabel('N (Number of Trees)')
ax.set_ylabel('d (Max Depth)')
ax.set_zlabel('Error Rate')
ax.set_title('Error Rate for Different N and d Values')
plt.show()

# Find the best combination of N and d with the minimum error rate
best_N, best_d = min(error_rates, key=error_rates.get)
print(f'Best combination of N and d: N={best_N}, d={best_d}, Error Rate={error_rates[(best_N, best_d)]:.4f}')


# #  for SPY

# In[7]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load the data for year 1 and year 2
year1_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/spy_weeky_return_volatility_2021.csv')
year2_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/spy_weeky_return_volatility_2022.csv')


features_columns = ['mean_return', 'volatility']
label_column = 'Labels'

# Prepare the data for training and testing
X_train = year1_data[features_columns]
y_train = year1_data[label_column]
X_test = year2_data[features_columns]
y_test = year2_data[label_column]

# Values for N and d
N_values = range(1, 11)
d_values = range(1, 6)

# Initialize a dictionary to store error rates for different N and d values
error_rates = {}

# Iterate over different values of N and d
for N in N_values:
    for d in d_values:
        # Create the Random Forest Classifier
        rf_classifier = RandomForestClassifier(n_estimators=N, max_depth=d, random_state=42, criterion='entropy')

        # Train the classifier
        rf_classifier.fit(X_train, y_train)

        # Predict labels for year 2
        y_pred = rf_classifier.predict(X_test)

        # Compute error rate and store it in the dictionary
        error_rate = 1 - accuracy_score(y_test, y_pred)
        error_rates[(N, d)] = error_rate

# Extract N, d, and error rates for plotting
N_list, d_list = zip(*error_rates.keys())
error_rate_list = list(error_rates.values())

# Plotting
fig = plt.figure(figsize=(10, 6))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(N_list, d_list, error_rate_list, c='r', marker='o')
ax.set_xlabel('N (Number of Trees)')
ax.set_ylabel('d (Max Depth)')
ax.set_zlabel('Error Rate')
ax.set_title('Error Rate for Different N and d Values')
plt.show()

# Find the best combination of N and d with the minimum error rate
best_N, best_d = min(error_rates, key=error_rates.get)
print(f'Best combination of N and d: N={best_N}, d={best_d}, Error Rate={error_rates[(best_N, best_d)]:.4f}')


# # 
# 2. using the optimal values from year 1, compute the confusion matrix for year 2
# 3. what is true positive rate and true negative rate for year 2?

# # for CHDRF

# In[5]:


import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

# Load the data for year 1 and year 2
year1_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/chdrf_weekly_return_volatility_2021.csv')
year2_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/chdrf_weekly_return_volatilty_2022.csv')

features_columns = ['mean_return', 'volatility']
label_column = 'Labels'

# Prepare the data for training and testing
X_train = year1_data[features_columns]
y_train = year1_data[label_column]
X_test = year2_data[features_columns]
y_test = year2_data[label_column]

# Best combination of N and d from your results
best_N = 6
best_d = 5

# Create the Random Forest Classifier with the best combination
rf_classifier = RandomForestClassifier(n_estimators=best_N, max_depth=best_d, random_state=42, criterion='entropy')

# Train the classifier
rf_classifier.fit(X_train, y_train)

# Predict labels for year 2
y_pred = rf_classifier.predict(X_test)

# Compute the confusion matrix
conf_matrix = confusion_matrix(y_test, y_pred)
print('Confusion Matrix for Year 2:')
print(conf_matrix)

# Plot the confusion matrix
plt.figure(figsize=(8, 6))
sns.heatmap(conf_matrix, annot=True, fmt='d', cmap='Blues', xticklabels=['Class 0', 'Class 1'])
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title(f'Confusion Matrix for Year 2\n(N={best_N}, d={best_d}, Error Rate=0.1154)')
plt.show()

conf_matrix = confusion_matrix(y_test, y_pred)

# Extract values from the confusion matrix
true_positive = conf_matrix[1, 1]
true_negative = conf_matrix[0, 0]
false_positive = conf_matrix[0, 1]
false_negative = conf_matrix[1, 0]

# Calculate true positive rate (sensitivity or recall)
tpr = true_positive / (true_positive + false_negative)

# Calculate true negative rate (specificity)
tnr = true_negative / (true_negative + false_positive)

print(f'True Positive Rate (TPR): {tpr:.4f}')
print(f'True Negative Rate (TNR): {tnr:.4f}')


# # for SPY

# In[8]:


import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

# Load the data for year 1 and year 2
year1_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/spy_weeky_return_volatility_2021.csv')
year2_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/spy_weeky_return_volatility_2022.csv')


features_columns = ['mean_return', 'volatility']
label_column = 'Labels'

# Prepare the data for training and testing
X_train = year1_data[features_columns]
y_train = year1_data[label_column]
X_test = year2_data[features_columns]
y_test = year2_data[label_column]

# Best combination of N and d from your results
best_N = 2
best_d = 1

# Create the Random Forest Classifier with the best combination
rf_classifier = RandomForestClassifier(n_estimators=best_N, max_depth=best_d, random_state=42, criterion='entropy')

# Train the classifier
rf_classifier.fit(X_train, y_train)

# Predict labels for year 2
y_pred = rf_classifier.predict(X_test)

# Compute the confusion matrix
conf_matrix = confusion_matrix(y_test, y_pred)
print('Confusion Matrix for Year 2:')
print(conf_matrix)

# Plot the confusion matrix
plt.figure(figsize=(8, 6))
sns.heatmap(conf_matrix, annot=True, fmt='d', cmap='Blues', xticklabels=['Class 0', 'Class 1'])
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title(f'Confusion Matrix for Year 2\n(N={best_N}, d={best_d}, Error Rate=0.1154)')
plt.show()

conf_matrix = confusion_matrix(y_test, y_pred)

# Extract values from the confusion matrix
true_positive = conf_matrix[1, 1]
true_negative = conf_matrix[0, 0]
false_positive = conf_matrix[0, 1]
false_negative = conf_matrix[1, 0]

# Calculate true positive rate (sensitivity or recall)
tpr = true_positive / (true_positive + false_negative)

# Calculate true negative rate (specificity)
tnr = true_negative / (true_negative + false_positive)

print(f'True Positive Rate (TPR): {tpr:.4f}')
print(f'True Negative Rate (TNR): {tnr:.4f}')


# # 
# 4. implement a trading strategy based on your labels for year 2 and compare the performance with the ”buy-and-hold” strategy. Which strategy results in a larger amount at the end of the year?

# #  for CHDRF

# In[6]:


import pandas as pd

# Load data for year 2
year2_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/chdrf_weekly_return_volatilty_2022.csv')


label_column = 'Labels'


predicted_labels = y_pred  

# Create a copy of the data to store trading decisions
trading_data = year2_data.copy()

# Trading Strategy
capital = 100
shares_held = 0
for i in range(len(predicted_labels)):
    if predicted_labels[i] == 1:  # Buy signal
        shares_bought = capital / year2_data['mean_return'].iloc[i]
        shares_held += shares_bought
        capital -= shares_bought * year2_data['mean_return'].iloc[i]
    # No action needed for sell signal since we assume we sell all our shares at the end of the period

# Calculate the final amount for the trading strategy
final_amount_trading = capital + (shares_held * year2_data['mean_return'].iloc[-1])

# Buy-and-Hold Strategy
shares_bought_hold = capital / year2_data['mean_return'].iloc[0]
final_amount_hold = shares_bought_hold * year2_data['mean_return'].iloc[-1]

# Compare the performance of the two strategies
print(f'Final Amount (Trading Strategy): ${final_amount_trading:.2f}')
print(f'Final Amount (Buy-and-Hold Strategy): ${final_amount_hold:.2f}')


# # for SPY

# In[9]:


import pandas as pd

# Load data for year 2
year2_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment10/spy_weeky_return_volatility_2022.csv')


label_column = 'Labels'


predicted_labels = y_pred  

# Create a copy of the data to store trading decisions
trading_data = year2_data.copy()

# Trading Strategy
capital = 100
shares_held = 0
for i in range(len(predicted_labels)):
    if predicted_labels[i] == 1:  # Buy signal
        shares_bought = capital / year2_data['mean_return'].iloc[i]
        shares_held += shares_bought
        capital -= shares_bought * year2_data['mean_return'].iloc[i]
    # No action needed for sell signal since we assume we sell all our shares at the end of the period

# Calculate the final amount for the trading strategy
final_amount_trading = capital + (shares_held * year2_data['mean_return'].iloc[-1])

# Buy-and-Hold Strategy
shares_bought_hold = capital / year2_data['mean_return'].iloc[0]
final_amount_hold = shares_bought_hold * year2_data['mean_return'].iloc[-1]

# Compare the performance of the two strategies
print(f'Final Amount (Trading Strategy): ${final_amount_trading:.2f}')
print(f'Final Amount (Buy-and-Hold Strategy): ${final_amount_hold:.2f}')

