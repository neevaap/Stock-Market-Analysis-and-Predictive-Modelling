#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler

# Load the training data
training_data_year1 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment6/chdrf_weekly_return_volatility_2021.csv')
X_train = training_data_year1[['mean_return', 'volatility']].values
y_train = training_data_year1['Labels'].values

# Load the testing data
testing_data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment6/chdrf_weekly_return_volatilty_2022.csv')
X_test = testing_data_year2[['mean_return', 'volatility']].values
y_true = testing_data_year2['Labels'].values

# Standardize the features (mean centering and scaling to unit variance)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Initialize and train the logistic regression model
logreg = LogisticRegression()
logreg.fit(X_train, y_train)

# Predict labels for the testing data
y_pred = logreg.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_true, y_pred)
print("Accuracy:", accuracy)

# Coefficients of the logistic regression model
coefficients = logreg.coef_[0]
intercept = logreg.intercept_[0]
print("Coefficients:", coefficients)
print("Intercept:", intercept)


# # QUESTION 1:what is the equation for logistic regression that your classifier found from year 1 data?

# In[2]:


# Display the equation
print("The equation for the logistic regression model is:")
print(f"P(y = 1 | mean_return, volatility) = 1 / (1 + e^(-({coefficients[0]} * mean_return + {coefficients[1]} * volatility + {intercept})))")


# #  QUESTION 2: what is the accuracy for year 2?

# In[3]:


from sklearn.metrics import accuracy_score

# Calculate accuracy for year 2
accuracy_year2 = accuracy_score(y_true, y_pred) * 100

# Display the accuracy for year 2
print("Accuracy for year 2:", accuracy_year2)


# # QUESTION 3: compute the confusion matrix for year 2

# In[4]:


from sklearn.metrics import confusion_matrix

# Compute the confusion matrix
conf_matrix = confusion_matrix(y_true, y_pred)

# Display the confusion matrix
print("Confusion Matrix for year 2:")
print(conf_matrix)


# # QUESTION 4: what is true positive rate (sensitivity or recall) and true negative rate (specificity) for year 2?

# In[5]:


# Extract values from the confusion matrix for year 2
tn, fp, fn, tp = conf_matrix.ravel()

# Calculate true positive rate (sensitivity or recall)
sensitivity = tp / (tp + fn)

# Calculate true negative rate (specificity)
specificity = tn / (tn + fp)

# Display the true positive rate (sensitivity) and true negative rate (specificity)
print("True Positive Rate (Sensitivity or Recall) for year 2:", sensitivity)
print("True Negative Rate (Specificity) for year 2:", specificity)


# # QUESTION 5: implement a trading strategy based on your labels for year 2 and compare the performance with the ”buy-and-hold” strategy. Which strategy results in a larger amount at the end of the year?

# In[11]:


import pandas as pd

# Load the testing data
testing_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/chdrf_weekly_return_volatilty_2022.csv')

# Define the trading strategy based on predicted labels
def trading_strategy(predicted_labels, data):
    ending_amount = 0
    for i in range(len(predicted_labels)):
        if predicted_labels[i] == 1:
            # Buy at the mean return for the week
            ending_amount += data.iloc[i]['mean_return']
    return ending_amount

# Define the buy-and-hold strategy
def buy_and_hold_strategy(data):
    # Buy at the mean return for the first week and hold till the last week
    return data['mean_return'].sum()

# Assuming you have the predicted labels for year 2 (y_pred)
# and the mean_return for year 2 (assuming 'mean_return' is the column name)

# Calculate the ending amount for the trading strategy based on predicted labels
ending_amount_trading_strategy = trading_strategy(y_pred, testing_data)

# Calculate the ending amount for the buy-and-hold strategy
ending_amount_buy_and_hold = buy_and_hold_strategy(testing_data)

# Compare the ending amounts for each strategy
print("Ending amount for trading strategy based on predicted labels:", ending_amount_trading_strategy)
print("Ending amount for 'buy-and-hold' strategy:", ending_amount_buy_and_hold)

# Determine which strategy resulted in a larger ending amount
if ending_amount_buy_and_hold > ending_amount_trading_strategy:
    print("The 'buy-and-hold' strategy resulted in a larger ending amount.")
elif ending_amount_buy_and_hold < ending_amount_trading_strategy:
    print("The trading strategy based on predicted labels resulted in a larger ending amount.")
else:
    print("Both strategies resulted in the same ending amount.")


# In[ ]:




