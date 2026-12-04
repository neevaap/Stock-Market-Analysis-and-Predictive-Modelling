#!/usr/bin/env python
# coding: utf-8

# In[6]:


import pandas as pd
import numpy as np
from collections import Counter

training_data_year1 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment6/chdrf_weekly_return_volatility_2021.csv')
testing_data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assignment6/chdrf_weekly_return_volatilty_2022.csv')

# Function to calculate Euclidean distance between two feature vectors
def euclidean_distance(x1, x2):
    return np.sqrt(np.sum((x1 - x2) ** 2))

# Function to find k nearest neighbors for a given test sample
def find_k_nearest_neighbors(test_sample, training_features, k):
    distances = [(euclidean_distance(test_sample, train_sample), label) for train_sample, label in training_features]
    distances.sort(key=lambda x: x[0])
    return [neighbor[1] for neighbor in distances[:k]]

training_features = training_data_year1[['mean_return', 'volatility']].values
training_labels = training_data_year1['Labels'].values


testing_features_year2 = testing_data_year2[['mean_return', 'volatility']].values


# Set the value of k (number of nearest neighbors to consider)
k = 5

# Predict labels for Year 2 using k-NN classifier
predicted_labels_year2 = []

for test_sample in testing_features_year2:
    nearest_neighbors_labels = find_k_nearest_neighbors(test_sample, training_features, k)
    predicted_label = max(set(nearest_neighbors_labels), key=nearest_neighbors_labels.count)
    predicted_labels_year2.append(predicted_label)

# Now, predicted_labels_year2 contains the predicted labels for each week in Year 2
predicted_labels_df.to_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/chdrf_weekly_return_volatilty_2022.csv', index=False)


# # QUESTION 1: For each value of k compute theaccuracy of your k-NN classifier on year 1 data. On x axisyou plot k and on y-axis you plot accuracy. What is theoptimal value of k for year 1?

# In[7]:


import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Load training data from CSV for Year 1
training_data_year1 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/chdrf_weekly_return_volatility_2021.csv')
X = training_data_year1[['mean_return', 'volatility']].values
y = training_data_year1['Labels'].values

# Initialize k values to experiment with
k_values = [3, 5, 7, 9, 11]

# Initialize lists to store accuracy for each k
accuracies = []

# Split the data into training and validation sets
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

# Calculate accuracy for each k value
for k in k_values:
    # Train k-NN classifier
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train, y_train)

    # Predict labels for validation set
    y_pred = knn.predict(X_val)

    # Calculate accuracy
    accuracy = accuracy_score(y_val, y_pred)
    accuracies.append(accuracy)

# Plot accuracy vs. k
plt.plot(k_values, accuracies, marker='o')
plt.xlabel('k (Number of Neighbors)')
plt.ylabel('Accuracy')
plt.title('Accuracy vs. k for k-NN on Year 1 Data')
plt.grid(True)
plt.show()

# Find the optimal value of k with the highest accuracy
optimal_k = k_values[np.argmax(accuracies)]
print('Optimal value of k for Year 1:', optimal_k)


# # QUESTION 2: use the optimal value of k from year 1 to predict labels foryear 2. What is your accuracy?

# In[11]:


import numpy as np
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# Load training data from CSV for Year 1
training_data_year1 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/chdrf_weekly_return_volatility_2021.csv')
X_train = training_data_year1[['mean_return', 'volatility']].values
y_train = training_data_year1['Labels'].values

# Load test data from CSV for Year 2
test_data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/chdrf_weekly_return_volatilty_2022.csv')


# Drop rows with missing 'Labels'
test_data_year2.dropna(subset=['Labels'], inplace=True)

# Extract features and labels for Year 2
X_test = test_data_year2[['mean_return', 'volatility']].values
y_test = test_data_year2['Labels'].values

# Set the optimal value of k
optimal_k = 3

# Train k-NN classifier using the optimal value of k
knn = KNeighborsClassifier(n_neighbors=optimal_k)
knn.fit(X_train, y_train)

# Predict labels for Year 2
y_pred = knn.predict(X_test)

# Calculate accuracy for Year 2
accuracy_year2 = accuracy_score(y_test, y_pred)
print('Accuracy for Year 2 using k =', optimal_k, ':', accuracy_year2)


# # QUESTION 3: using the optimal value for k from year 1, compute theconfusion matrix for year 2

# In[15]:


import numpy as np
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

# Load training data from CSV for Year 1
training_data_year1 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/chdrf_weekly_return_volatility_2021.csv')
X_train = training_data_year1[['mean_return', 'volatility']].values
y_train = training_data_year1['Labels'].values

# Load test data from CSV for Year 2
test_data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assginment4/chdrf_weekly_return_volatilty_2022.csv')
X_test = test_data_year2[['mean_return', 'volatility']].values
y_test = test_data_year2['Labels'].values

# Set the optimal value of k
optimal_k = 3

# Train k-NN classifier using the optimal value of k
knn = KNeighborsClassifier(n_neighbors=optimal_k)
knn.fit(X_train, y_train)

# Predict labels for Year 2
y_pred = knn.predict(X_test)

# Compute confusion matrix
conf_matrix = confusion_matrix(y_test, y_pred)

# Display the confusion matrix using a heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(conf_matrix, annot=True, fmt='d', cmap='Blues', xticklabels=['Class 0', 'Class 1'], yticklabels=['Class 0', 'Class 1'])
plt.xlabel('Predicted Label')
plt.ylabel('True Label')
plt.title('Confusion Matrix for Year 2 (k = 3)')
plt.show()

print('Confusion Matrix for Year 2 (k = 3):')
print(conf_matrix)


# # QUESTION 4: what is true positive rate (sensitivity or recall) and truenegative rate (specificity) for year 2?

# In[16]:


# Extract values from the confusion matrix for Year 2
true_positives = conf_matrix[1, 1]
false_positives = conf_matrix[0, 1]
true_negatives = conf_matrix[0, 0]
false_negatives = conf_matrix[1, 0]

# Calculate Sensitivity (True Positive Rate or Recall)
sensitivity = true_positives / (true_positives + false_negatives)

# Calculate Specificity (True Negative Rate)
specificity = true_negatives / (true_negatives + false_positives)

print('True Positive Rate (Sensitivity or Recall) for Year 2:', sensitivity)
print('True Negative Rate (Specificity) for Year 2:', specificity)


# # QUESTION 5: implement a trading strategy based on your labels for year 2 and compare the performance with the ”buy-and-hold”strategy. Which strategy results in a larger amount at theend of the year?

# In[22]:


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

# Assuming predicted labels for the testing data are available
# Replace 'predicted_labels' with the actual predicted labels for the testing data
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

