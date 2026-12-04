#!/usr/bin/env python
# coding: utf-8

# # Question 1 (Manhattan distance p = 1)
# # 1. take k = 3, 5, 7, 9, 11. For each value of k compute the accuracy of this classifier. On x axis youplot k and on y-axis you plot accuracy. What is the optimal value of k for year 1?

# In[6]:


import pandas as pd
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Load the dataset from a CSV file
data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment7/chdrf_weekly_return_volatility_2021.csv')

# Extract features (X) and labels (y) from the dataset
X = data.drop('Labels', axis=1)  
y = data['Labels']

# Split the data into training and testing sets
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)  

# Define a range of values for k
k_values = [3, 5, 7, 9, 11]

# Initialize lists to store accuracies for each k
accuracies = []

# Loop through different values of k
for k in k_values:
    # Create a k-NN classifier with Manhattan distance
    knn = KNeighborsClassifier(n_neighbors=k, p=1)  # p=1 corresponds to Manhattan distance
    
    # Fit the model on the training data
    knn.fit(X_train, y_train)
    
    # Make predictions on the test data
    y_pred = knn.predict(X_test)
    
    # Calculate accuracy and store it
    accuracy = accuracy_score(y_test, y_pred)
    accuracies.append(accuracy)

# Plot the results
plt.plot(k_values, accuracies, marker='o')
plt.title('Accuracy vs. k for Manhattan Distance (p = 1)')
plt.xlabel('k')
plt.ylabel('Accuracy')
plt.grid(True)
plt.show()

# Find the optimal k value
optimal_k = k_values[np.argmax(accuracies)]
print("The optimal value of k for year 1 is:", optimal_k)


# # 2. use the optimal value of k from year 1 to predict labels for year 2. What is your accuracy?

# In[10]:


optimal_k_year1 = 3

# Load the dataset for year 2 from a CSV file
data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment7/chdrf_weekly_return_volatilty_2022.csv')

# Extract features and labels for year 2
X_year2 = data_year2[['mean_return', 'volatility']]
y_year2 = data_year2['Labels']

# Create a k-NN classifier with the optimal k from year 1
knn_year2 = KNeighborsClassifier(n_neighbors=optimal_k_year1, p=1)

# Fit the model on the year 2 data (not year 1 data)
knn_year2.fit(X_year2, y_year2)

# Make predictions on the year 2 data
y_pred_year2 = knn_year2.predict(X_year2)

# Calculate accuracy for year 2
accuracy_year2 = accuracy_score(y_year2, y_pred_year2)
print("Accuracy for year 2 using k =", optimal_k_year1, "from year 1:", accuracy_year2)


# # using the optimal value for k from year 1, compute the confusion matrix for year 2

# In[11]:


from sklearn.metrics import confusion_matrix

# Load the dataset for year 2 from a CSV file
data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment7/chdrf_weekly_return_volatilty_2022.csv')

# Extract features and labels for year 2
X_year2 = data_year2[['mean_return', 'volatility']]
y_year2 = data_year2['Labels']

# Create a k-NN classifier with the optimal k from year 1
knn_year2 = KNeighborsClassifier(n_neighbors=optimal_k_year1, p=1)

# Fit the model on the year 2 data (not year 1 data)
knn_year2.fit(X_year2, y_year2)

# Make predictions on the year 2 data
y_pred_year2 = knn_year2.predict(X_year2)

# Compute the confusion matrix
confusion = confusion_matrix(y_year2, y_pred_year2)

print("Confusion Matrix for year 2:")
print(confusion)


# # what is true positive rate (sensitivity or recall) and true negative rate (specificity) for year 2?

# In[12]:


confusion = confusion_matrix(y_year2, y_pred_year2)

# Calculate True Positive Rate (Sensitivity or Recall) for Year 2
TP = confusion[1, 1]  # True Positives
FN = confusion[1, 0]  # False Negatives
sensitivity = TP / (TP + FN)

# Calculate True Negative Rate (Specificity) for Year 2
TN = confusion[0, 0]  # True Negatives
FP = confusion[0, 1]  # False Positives
specificity = TN / (TN + FP)

print("True Positive Rate (Sensitivity) for Year 2:", sensitivity)
print("True Negative Rate (Specificity) for Year 2:", specificity)


# # implement a trading strategy based on your labels for year 2 and compare the performance with the ”buy-and-hold” strategy. Which strategy results in a larger amount at the end of the year?

# In[13]:


import pandas as pd

# Load training and testing data
training_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/chdrf_weekly_return_volatility_2021.csv')
testing_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/chdrf_weekly_return_volatilty_2022.csv')

# Function to implement the trading strategy based on predicted labels
def trading_strategy(predicted_labels, data):
    ending_amount = 0
    for i in range(len(predicted_labels)):
        if predicted_labels[i] == 1:
            # Buy at the mean return for the week
            ending_amount += data.iloc[i]['mean_return']
    return ending_amount

# Function to implement the buy-and-hold strategy
def buy_and_hold_strategy(data):
    # Buy at the mean return for the first week and hold till the last week
    return data['mean_return'].sum()

predicted_labels = testing_data['Labels'].values

# Implement trading strategy based on predicted labels
ending_amount_trading_strategy = trading_strategy(predicted_labels, testing_data)

# Implement buy-and-hold strategy
ending_amount_buy_and_hold = buy_and_hold_strategy(testing_data)

# Compare the ending amounts and determine which strategy performed better
if ending_amount_trading_strategy > ending_amount_buy_and_hold:
    print('The trading strategy based on predicted labels resulted in a larger amount at the end.')
elif ending_amount_trading_strategy < ending_amount_buy_and_hold:
    print('The buy-and-hold strategy resulted in a larger amount at the end.')
else:
    print('Both strategies resulted in the same amount at the end.')

print('Ending amount for the trading strategy:', ending_amount_trading_strategy)
print('Ending amount for the buy-and-hold strategy:', ending_amount_buy_and_hold)


# # Question 2 (Minkowski distance p = 1.5)
# # 1. take k = 3, 5, 7, 9, 11. For each value of k compute the accuracy of this classifier. On x axis youplot k and on y-axis you plot accuracy. What isthe optimal value of k for year 1?

# In[14]:


import pandas as pd
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Load the dataset from a CSV file for year 1
data_year1 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment7/chdrf_weekly_return_volatility_2021.csv') 

# Extract features (X) and labels (y) from the dataset
X_year1 = data_year1[['mean_return', 'volatility']]
y_year1 = data_year1['Labels']

# Define a range of values for k
k_values = [3, 5, 7, 9, 11]

# Initialize lists to store accuracies for each k
accuracies = []

# Loop through different values of k
for k in k_values:
    # Create a k-NN classifier with Minkowski distance and p = 1.5
    knn = KNeighborsClassifier(n_neighbors=k, p=1.5)
    
    # Fit the model on the year 1 data
    knn.fit(X_year1, y_year1)
    
    # Make predictions on the year 1 data for cross-validation
    y_pred_year1 = knn.predict(X_year1)
    
    # Calculate accuracy and store it
    accuracy = accuracy_score(y_year1, y_pred_year1)
    accuracies.append(accuracy)

# Plot the results
plt.plot(k_values, accuracies, marker='o')
plt.title('Accuracy vs. k for Minkowski Distance (p = 1.5)')
plt.xlabel('k')
plt.ylabel('Accuracy')
plt.grid(True)
plt.show()

# Find the optimal k value for year 1
optimal_k_year1 = k_values[np.argmax(accuracies)]
print("The optimal value of k for year 1 with Minkowski (p=1.5) is:", optimal_k_year1)


# # use the optimal value of k from year 1 to predict labels for year 2. What is your accuracy?

# In[15]:


import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# Load the dataset for year 2 from a CSV file
data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment7/chdrf_weekly_return_volatilty_2022.csv')

# Extract features and labels for year 2
X_year2 = data_year2[['mean_return', 'volatility']]
y_year2 = data_year2['Labels']

# Create a k-NN classifier with the optimal k from year 1 (k = 3) and Minkowski distance with p = 1.5
knn_year2 = KNeighborsClassifier(n_neighbors=3, p=1.5)

# Fit the model on the year 2 data (not year 1 data)
knn_year2.fit(X_year2, y_year2)

# Make predictions on the year 2 data
y_pred_year2 = knn_year2.predict(X_year2)

# Calculate accuracy for year 2
accuracy_year2 = accuracy_score(y_year2, y_pred_year2)
print("Accuracy for year 2 using k = 3 from year 1:", accuracy_year2)



# # using the optimal value for k from year 1, compute the confusion matrix for year 2

# In[38]:


import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix

# Load the dataset for year 2 from a CSV file
data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment7/chdrf_weekly_return_volatilty_2022.csv')

# Extract features and labels for year 2
X_year2 = data_year2[['mean_return', 'volatility']]
y_year2 = data_year2['Labels']

# Create a k-NN classifier with the optimal k from year 1 (k = 3) and Minkowski distance with p = 1.5
knn_year2 = KNeighborsClassifier(n_neighbors=3, p=1.5)

# Fit the model on the year 1 data
knn_year2.fit(X_year1, y_year1)

# Make predictions on the year 2 data
y_pred_year2 = knn_year2.predict(X_year2)

# Compute the confusion matrix for year 2
confusion_matrix_year2 = confusion_matrix(y_year2, y_pred_year2)

print("Confusion Matrix for Year 2:")
print(confusion_matrix_year2)


# # what is true positive rate (sensitivity or recall) and true negative rate (specificity) for year 2?

# In[17]:


confusion_matrix_year2 = confusion_matrix(y_year2, y_pred_year2)

# Calculate True Positive Rate (Sensitivity or Recall) for Year 2
TP = confusion_matrix_year2[1, 1]  # True Positives
FN = confusion_matrix_year2[1, 0]  # False Negatives
sensitivity = TP / (TP + FN)

# Calculate True Negative Rate (Specificity) for Year 2
TN = confusion_matrix_year2[0, 0]  # True Negatives
FP = confusion_matrix_year2[0, 1]  # False Positives
specificity = TN / (TN + FP)

print("True Positive Rate (Sensitivity) for Year 2:", sensitivity)
print("True Negative Rate (Specificity) for Year 2:", specificity)


# # implement a trading strategy based on your labelsfor year 2 and compare the performance with the”buy-and-hold” strategy. Which strategy results in a larger amount at the end of the year?

# In[56]:


import pandas as pd

# Load the dataset for year 2 from a CSV file
data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment7/chdrf_weekly_return_volatilty_2022.csv')

# Extract labels for year 2
labels_year2 = data_year2['Labels']

# Initialize capital for both strategies
capital_trading_strategy = 100  # Initial capital for the trading strategy
capital_buy_and_hold = 100     # Initial capital for the buy-and-hold strategy

# Initialize shares bought for the trading strategy
shares_bought = 0

# Define a function for the trading strategy
def trading_strategy(label, capital, shares_bought, price, moving_average):
    
    capital = 100
    if label== '0':
        capital -= shares_bought + mean_returns
    elif  label== '1':
        capital += capital_trading_strategy + mean_returns
       
    return capital_trading_strategy+capital

# Define a list to store mean return values for each week in year 2
mean_returns = data_year2['mean_return'] 

# Calculate the 2-week simple moving average (SMA)
sma = [mean_returns[0]]  # Start with the initial mean return value
for i in range(1, len(mean_returns)):
    sma.append((mean_returns[i] + mean_returns[i - 1]) / 2)

# Apply both strategies and track capital over the year
for i, label in enumerate(labels_year2):
    mean_return = mean_returns[i]

    # Trading strategy
    capital_trading_strategy = trading_strategy(label, capital_trading_strategy, shares_bought, mean_return, sma)

    # Buy-and-hold strategy
    capital_buy_and_hold = capital_buy_and_hold  # Buy-and-hold maintains the initial capital

# Print the final capital for both strategies
print("Final capital for trading strategy:", capital_trading_strategy)
print("Final capital for buy-and-hold strategy:", capital_buy_and_hold)


# # Question 3 (Nearest Centroid)
# # 1. for each label, compute the average and median distance to the ”green” and ”red’ centroids for the points in the training set. We can think of this distance as the average radius of the sphere centered at the centoids. Which sphere is larger(for both average and median distances)?

# In[35]:


import numpy as np


# Separate the training set into "Green" and "Red" data based on labels
green_points = X_train[y_train == "Green"]
red_points = X_train[y_train == "Red"]

# Calculate the centroids for "Green" and "Red"
green_centroid = np.mean(green_points, axis=0)
red_centroid = np.mean(red_points, axis=0)

# Initialize lists to store distances for each label
green_distances = []
red_distances = []

# Calculate distances for each point and label
for point, label in zip(X_train, y_train):
    if label == "Green":
        distance_to_green = np.linalg.norm(point - green_centroid)
        green_distances.append(distance_to_green)
    elif label == "Red":
        distance_to_red = np.linalg.norm(point - red_centroid)
        red_distances.append(distance_to_red)

# Compute the average and median distances for "Green" and "Red" labels
average_distance_green = np.mean(green_distances)
average_distance_red = np.mean(red_distances)

median_distance_green = np.median(green_distances)
median_distance_red = np.median(red_distances)

# Compare and print the results
if average_distance_green > average_distance_red:
    print("Average distance for 'Green' is larger.")
else:
    print("Average distance for 'Red' is larger.")

if median_distance_green > median_distance_red:
    print("Median distance for 'Green' is larger.")
else:
    print("Median distance for 'Red' is larger.")


# # Confusion Matrix

# In[39]:


from sklearn.metrics import confusion_matrix
from sklearn.neighbors import NearestCentroid

# Load the dataset for year 2 from a CSV file
data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment7/chdrf_weekly_return_volatilty_2022.csv')

# Extract features for year 2
X_year2 = data_year2[['mean_return', 'volatility']]

# Compute the centroids for "Green" and "Red" based on the training set
nc = NearestCentroid()
nc.fit(X_train, y_train)  # X_train and y_train are your training data

# Predict labels for year 2 data using the Nearest Centroid model
y_pred_year2 = nc.predict(X_year2)

# Compute the confusion matrix for year 2
confusion_matrix_year2 = confusion_matrix(y_year2, y_pred_year2)

# Print the confusion matrix for year 2
print("Confusion Matrix for Year 2 (Nearest Centroid):")
print(confusion_matrix_year2)


# # what is true positive rate (sensitivity or recall) and true negative rate (specificity) for year 2?

# In[43]:


from sklearn.metrics import confusion_matrix

# Load the dataset for year 2 from a CSV file
data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment7/chdrf_weekly_return_volatilty_2022.csv')

# Extract features and actual labels for year 2
X_year2 = data_year2[['mean_return', 'volatility']]
y_year2 = data_year2['Labels']

# Compute the centroids for "Green" and "Red" based on the training set
nc = NearestCentroid()
nc.fit(X_train, y_train)  # X_train and y_train are your training data

# Predict labels for year 2 data using the Nearest Centroid model
y_pred_year2 = nc.predict(X_year2)

# Compute the confusion matrix for year 2
confusion_matrix_year2 = confusion_matrix(y_year2, y_pred_year2)

# Extract values from the confusion matrix
true_positives = confusion_matrix_year2[1, 1]  # Actual "Green" and predicted "Green"
false_negatives = confusion_matrix_year2[1, 0]  # Actual "Green" but predicted "Red"
true_negatives = confusion_matrix_year2[0, 0]  # Actual "Red" and predicted "Red"
false_positives = confusion_matrix_year2[0, 1]  # Actual "Red" but predicted "Green"

# Calculate the true positive rate (TPR or Sensitivity) and true negative rate (TNR or Specificity)
tpr = true_positives / (true_positives + false_negatives)
tnr = true_negatives / (true_negatives + false_positives)

# Print the results
print("True Positive Rate (Sensitivity or Recall):", tpr)
print("True Negative Rate (Specificity):", tnr)


# #  implement a trading strategy based on your labels for year 2 and compare the performance with the ”buy-and-hold” strategy. Which strategy results in a larger amount at the end of the year?

# In[73]:


import pandas as pd

# Load the dataset for year 2 from a CSV file
data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment7/chdrf_weekly_return_volatilty_2022.csv')

# Extract features and predicted labels for year 2
X_year2 = data_year2[['mean_return', 'volatility']]
predicted_labels = data_year2['Labels']

# Initialize capital for both strategies
capital_trading_strategy = 100 
capital_buy_and_hold = 100  

capital=0
def trading_strategy(label, capital, price):
    if label == '1':  # Buy
        shares_bought = capital_trading_strategy // mean_returns
        capital -= shares_bought * mean_returns
    elif label == '0':  # Sell
        capital += shares_bought * mean_returns
    return capital

# Define a list to store mean return values for each week in year 2
mean_returns = data_year2['mean_return'] 

# Apply both strategies and track capital over the year
for i, label in enumerate(predicted_labels):
    mean_return = mean_returns[i]+capital+capital_trading_strategy
    
    # Trading strategy
    capital_trading_strategy = trading_strategy(label, capital_trading_strategy, mean_return)
    
    # Buy-and-hold strategy
    capital_buy_and_hold = shares_bought * mean_return + capital_buy_and_hold

# Print the final capital for both strategies
print("Final capital for trading strategy:", capital_trading_strategy)
print("Final capital for buy-and-hold strategy:", capital_buy_and_hold)


# In[ ]:




