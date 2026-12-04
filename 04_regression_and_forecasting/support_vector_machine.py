#!/usr/bin/env python
# coding: utf-8

# # For CHDRF

# #Question1: implement a linear SVM. What is the accuracy of your SVM for year 2?

# In[2]:


from sklearn.svm import SVC
import pandas as pd
from sklearn.metrics import accuracy_score

# Load data for year 1 and year 2
data_year1 = pd.read_csv('/Users/shivaniparab/Downloads/Shivanini_Parab_Assg11/chdrf_weekly_return_volatility_2021.csv')
data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivanini_Parab_Assg11/chdrf_weekly_return_volatilty_2022.csv')

# Extracting features and labels for year 1
X_train = data_year1[['mean_return', 'volatility']].values
y_train = data_year1['Labels'].values

# Extracting features for year 2
X_test = data_year2[['mean_return', 'volatility']].values
y_test = data_year2['Labels'].values

# Initialize linear SVM classifier
svm_classifier = SVC(kernel='linear')

# Train the classifier on the data from year 1
svm_classifier.fit(X_train, y_train)

# Predict labels for year 2
predicted_labels_year2 = svm_classifier.predict(X_test)

# Calculate accuracy for year 2
accuracy_year2 = accuracy_score(y_test, predicted_labels_year2)
print(f"Accuracy for year 2: {accuracy_year2}")


# #2. compute the confusion matrix for year 2

# In[9]:


from sklearn.metrics import confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

# Calculate confusion matrix for year 2
conf_matrix_year2 = confusion_matrix(y_test, predicted_labels_year2)

# Plot the confusion matrix
plt.figure(figsize=(8, 6))
sns.heatmap(conf_matrix_year2, annot=True, fmt='d', cmap='Blues', cbar=False)
plt.xlabel('Predicted Labels')
plt.ylabel('True Labels')
plt.title('Confusion Matrix for Year 2')
plt.show()

print(f"Confusion matrix:\n {conf_matrix_year2}")


# #3. what is true positive rate and true negative rate for year 2?

# In[6]:


from sklearn.metrics import confusion_matrix

# True positive rate (Sensitivity/Recall)
TP = conf_matrix_year2[1, 1]  # True Positives
FN = conf_matrix_year2[1, 0]  # False Negatives
actual_positive = TP + FN  # Total Actual Positives
TPR = TP / actual_positive
print(f"True Positive Rate (TPR): {TPR}")

# True negative rate
TN = conf_matrix_year2[0, 0]  # True Negatives
FP = conf_matrix_year2[0, 1]  # False Positives
actual_negative = TN + FP  # Total Actual Negatives
TNR = TN / actual_negative
print(f"True Negative Rate (TNR): {TNR}")


# #4.implement a Gaussian SVM and compute its accuracy for year 2? Is it better than linear SVM (use default values for parameters)

# In[7]:


from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
import pandas as pd

# Load data for year 1 and year 2
data_year1 = pd.read_csv('/Users/shivaniparab/Downloads/Shivanini_Parab_Assg11/chdrf_weekly_return_volatility_2021.csv')
data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivanini_Parab_Assg11/chdrf_weekly_return_volatilty_2022.csv')

# Extracting features and labels for year 1
X_train = data_year1[['mean_return', 'volatility']].values
y_train = data_year1['Labels'].values

# Extracting features and actual labels for year 2
X_test = data_year2[['mean_return', 'volatility']].values
y_test = data_year2['Labels'].values

# Initialize Gaussian SVM classifier (with default RBF kernel)
svm_gaussian = SVC()  # Default kernel is RBF

# Train the classifier on the data from year 1
svm_gaussian.fit(X_train, y_train)

# Predict labels for year 2 using Gaussian SVM
predicted_labels_year2_gaussian = svm_gaussian.predict(X_test)

# Calculate accuracy for year 2 using Gaussian SVM
accuracy_year2_gaussian = accuracy_score(y_test, predicted_labels_year2_gaussian)
print(f"Accuracy for year 2 (Gaussian SVM): {accuracy_year2_gaussian}")


# #5. implement polynomial SVM for degree 2 and compute its accuracy? Is it better than linear SVM?

# In[10]:


from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

# Initialize Polynomial SVM classifier with degree 2
svm_poly = SVC(kernel='poly', degree=2)  # Polynomial kernel with degree 2

# Train the classifier on the data from year 1
svm_poly.fit(X_train, y_train)

# Predict labels for year 2 using Polynomial SVM
predicted_labels_year2_poly = svm_poly.predict(X_test)

# Calculate accuracy for year 2 using Polynomial SVM
accuracy_year2_poly = accuracy_score(y_test, predicted_labels_year2_poly)
print(f"Accuracy for year 2 (Polynomial SVM - degree 2): {accuracy_year2_poly}")


# #6. implement a trading strategy based on your labels (from linear SVM) for year 2 and compare the performance with the ”buy-and-hold” strategy. Which strategy results in a larger amount at the end of the year?

# In[16]:


# Calculate returns based on SVM strategy
initial_capital = 100  # Initial capital
capital = initial_capital
shares_held = 0
current_price = data_year2['mean_return'].values  

for i in range(len(predicted_labels_year2)):
    if predicted_labels_year2[i] == 1:  # Buy signal
        shares_to_buy = capital / current_price[i]
        shares_held += shares_to_buy
        capital += shares_to_buy + current_price[i]
    elif predicted_labels_year2[i] == 0:  # Sell signal
        capital -= shares_held + current_price[i]
        shares_held = 0

ending_amount_svm_strategy = capital + shares_held * current_price[-1]  # Final amount using SVM strategy

# Buy-and-hold strategy
shares_held_bah = initial_capital / current_price[0]  # Buy at the beginning
ending_amount_bah = shares_held_bah * current_price[-1]  # Final amount using buy-and-hold strategy

print(f"Final Amount (Trading Stragedy): ${ending_amount_svm_strategy}")
print(f"Final Amount (Buy-and-Hold Stragedy): ${ending_amount_bah}")


# # For SPY

# #1. implement a linear SVM. What is the accuracy of your SVM for year 2?

# In[17]:


from sklearn.svm import SVC
import pandas as pd
from sklearn.metrics import accuracy_score

# Load data for year 1 and year 2
data_year1 = pd.read_csv('/Users/shivaniparab/Downloads/Shivanini_Parab_Assg11/spy_weeky_return_volatility_2021.csv')
data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivanini_Parab_Assg11/spy_weeky_return_volatility_2022.csv')

# Extracting features and labels for year 1
X_train = data_year1[['mean_return', 'volatility']].values
y_train = data_year1['Labels'].values

# Extracting features for year 2
X_test = data_year2[['mean_return', 'volatility']].values
y_test = data_year2['Labels'].values

# Initialize linear SVM classifier
svm_classifier = SVC(kernel='linear')

# Train the classifier on the data from year 1
svm_classifier.fit(X_train, y_train)

# Predict labels for year 2
predicted_labels_year2 = svm_classifier.predict(X_test)

# Calculate accuracy for year 2
accuracy_year2 = accuracy_score(y_test, predicted_labels_year2)
print(f"Accuracy for year 2: {accuracy_year2}")


# #2. compute the confusion matrix for year 2

# In[18]:


from sklearn.metrics import confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

# Calculate confusion matrix for year 2
conf_matrix_year2 = confusion_matrix(y_test, predicted_labels_year2)

# Plot the confusion matrix
plt.figure(figsize=(8, 6))
sns.heatmap(conf_matrix_year2, annot=True, fmt='d', cmap='Blues', cbar=False)
plt.xlabel('Predicted Labels')
plt.ylabel('True Labels')
plt.title('Confusion Matrix for Year 2')
plt.show()

print(f"Confusion matrix:\n {conf_matrix_year2}")


# #3. what is true positive rate and true negative rate for year 2?

# In[19]:


from sklearn.metrics import confusion_matrix

# True positive rate (Sensitivity/Recall)
TP = conf_matrix_year2[1, 1]  # True Positives
FN = conf_matrix_year2[1, 0]  # False Negatives
actual_positive = TP + FN  # Total Actual Positives
TPR = TP / actual_positive
print(f"True Positive Rate (TPR): {TPR}")

# True negative rate
TN = conf_matrix_year2[0, 0]  # True Negatives
FP = conf_matrix_year2[0, 1]  # False Positives
actual_negative = TN + FP  # Total Actual Negatives
TNR = TN / actual_negative
print(f"True Negative Rate (TNR): {TNR}")


# #4. implement a Gaussian SVM and compute its accuracy for year 2? Is it better than linear SVM (use default values for parameters)

# In[20]:


from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
import pandas as pd

# Load data for year 1 and year 2
data_year1 = pd.read_csv('/Users/shivaniparab/Downloads/Shivanini_Parab_Assg11/chdrf_weekly_return_volatility_2021.csv')
data_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivanini_Parab_Assg11/chdrf_weekly_return_volatilty_2022.csv')

# Extracting features and labels for year 1
X_train = data_year1[['mean_return', 'volatility']].values
y_train = data_year1['Labels'].values

# Extracting features and actual labels for year 2
X_test = data_year2[['mean_return', 'volatility']].values
y_test = data_year2['Labels'].values

# Initialize Gaussian SVM classifier (with default RBF kernel)
svm_gaussian = SVC()  # Default kernel is RBF

# Train the classifier on the data from year 1
svm_gaussian.fit(X_train, y_train)

# Predict labels for year 2 using Gaussian SVM
predicted_labels_year2_gaussian = svm_gaussian.predict(X_test)

# Calculate accuracy for year 2 using Gaussian SVM
accuracy_year2_gaussian = accuracy_score(y_test, predicted_labels_year2_gaussian)
print(f"Accuracy for year 2 (Gaussian SVM): {accuracy_year2_gaussian}")


# #5. implement polynomial SVM for degree 2 and compute its accuracy? Is it better than linear SVM?

# In[21]:


from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

# Initialize Polynomial SVM classifier with degree 2
svm_poly = SVC(kernel='poly', degree=2)  # Polynomial kernel with degree 2

# Train the classifier on the data from year 1
svm_poly.fit(X_train, y_train)

# Predict labels for year 2 using Polynomial SVM
predicted_labels_year2_poly = svm_poly.predict(X_test)

# Calculate accuracy for year 2 using Polynomial SVM
accuracy_year2_poly = accuracy_score(y_test, predicted_labels_year2_poly)
print(f"Accuracy for year 2 (Polynomial SVM - degree 2): {accuracy_year2_poly}")


# #6. implement a trading strategy based on your labels (from linear SVM) for year 2 and compare the performance with the ”buy-and-hold” strategy. Which strategy results in a larger amount at the end of the year?

# In[26]:


initial_capital = 100  # Initial capital
capital = initial_capital
shares_held = 0
current_price = data_year2['mean_return'].values  

for i in range(len(predicted_labels_year2)):
    if i < len(current_price) and current_price[i] != 0:  
        if predicted_labels_year2[i] == 1:  # Buy signal
            shares_to_buy = capital / current_price[i]
            shares_held += shares_to_buy
            capital -= shares_to_buy * current_price[i]
        elif predicted_labels_year2[i] == 0:  # Sell signal
            capital += shares_held * current_price[i]
            shares_held = 0

ending_amount_svm_strategy = capital + shares_held * current_price[-1]  # Final amount using SVM strategy

# Buy-and-hold strategy
shares_held_bah = initial_capital / current_price[0]  # Buy at the beginning
ending_amount_bah = shares_held_bah * current_price[-1]  # Final amount using buy-and-hold strategy

print(f"Final Amount (Trading Strategy): ${ending_amount_svm_strategy}")
print(f"Final Amount (Buy-and-Hold Strategy): ${ending_amount_bah}")


# In[ ]:




