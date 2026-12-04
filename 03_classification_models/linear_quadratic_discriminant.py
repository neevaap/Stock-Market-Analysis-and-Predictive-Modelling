#!/usr/bin/env python
# coding: utf-8

# # for Chdrf

# # Question 2: what is the accuracy for year 2 for each classifier. Whichclassifier is ”better”?

# In[5]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis
from sklearn.metrics import accuracy_score

# Load data for Year 1 and Year 2 separately
df_year1 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/chdrf_weekly_return_volatility_2021.csv')
df_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/chdrf_weekly_return_volatilty_2022.csv')

# Assuming that both CSV files have the same column names and structure
X_year1 = df_year1[['mean_return', 'volatility']]
y_year1 = df_year1['Labels']

X_year2 = df_year2[['mean_return', 'volatility']]
y_year2 = df_year2['Labels']

# Train-test split for Year 1 and Year 2
X_train_year1, X_test_year1, y_train_year1, y_test_year1 = train_test_split(X_year1, y_year1, test_size=0.2, random_state=42)
X_train_year2, X_test_year2, y_train_year2, y_test_year2 = train_test_split(X_year2, y_year2, test_size=0.2, random_state=42)

# Create and fit the LDA and QDA models for Year 1
lda_year1 = LinearDiscriminantAnalysis()
lda_year1.fit(X_train_year1, y_train_year1)

qda_year1 = QuadraticDiscriminantAnalysis()
qda_year1.fit(X_train_year1, y_train_year1)

# Predict using LDA for Year 2
y_pred_lda_year2 = lda_year2.predict(X_test_year2)

# Predict using QDA for Year 2
y_pred_qda_year2 = qda_year2.predict(X_test_year2)

# Calculate accuracy for Year 2 LDA
accuracy_lda_year2 = accuracy_score(y_test_year2, y_pred_lda_year2)

# Calculate accuracy for Year 2 QDA
accuracy_qda_year2 = accuracy_score(y_test_year2, y_pred_qda_year2)

# Print accuracy scores for Year 2
print('Linear discriminant classifier accuracy for Year 2:', accuracy_lda_year2)
print('Quadratic discriminant classifier accuracy for Year 2:', accuracy_qda_year2)



# # Question 3: compute the confusion matrix for year 2 for each classifier

# In[6]:


from sklearn.metrics import confusion_matrix

# Compute the confusion matrix for Year 2 data for LDA
confusion_matrix_lda_year2 = confusion_matrix(y_test_year2, y_pred_lda_year2)

# Compute the confusion matrix for Year 2 data for QDA
confusion_matrix_qda_year2 = confusion_matrix(y_test_year2, y_pred_qda_year2)

# Print the confusion matrices for Year 2
print("Confusion Matrix (LDA - Year 2):")
print(confusion_matrix_lda_year2)

print("\nConfusion Matrix (QDA - Year 2):")
print(confusion_matrix_qda_year2)


# # Question 4: what is true positive rate (sensitivity or recall) and truenegative rate (specificity) for year 2?

# In[7]:


def calculate_sensitivity_specificity(confusion_matrix):
    tn, fp, fn, tp = confusion_matrix.ravel()
    sensitivity = tp / (tp + fn)
    specificity = tn / (tn + fp)
    return sensitivity, specificity

# Calculate Sensitivity and Specificity for LDA on Year 2
sensitivity_lda_year2, specificity_lda_year2 = calculate_sensitivity_specificity(confusion_matrix_lda_year2)

# Calculate Sensitivity and Specificity for QDA on Year 2
sensitivity_qda_year2, specificity_qda_year2 = calculate_sensitivity_specificity(confusion_matrix_qda_year2)

# Print Sensitivity and Specificity for Year 2
print("Year 2 - LDA Sensitivity (True Positive Rate):", sensitivity_lda_year2)
print("Year 2 - LDA Specificity (True Negative Rate):", specificity_lda_year2)

print("Year 2 - QDA Sensitivity (True Positive Rate):", sensitivity_qda_year2)
print("Year 2 - QDA Specificity (True Negative Rate):", specificity_qda_year2)


# # Questionn 5: implement trading strategyies based on your labels for year 2 (for both linear and quadratic) and compare the performance with the ”buy-and-hold” strategy. Which strategy results in a larger amount at the end of the year?

# In[8]:


# Initialize initial investments
initial_investment = 100
amount_linear_strategy = initial_investment
amount_quadratic_strategy = initial_investment
amount_buy_and_hold = initial_investment

# Get the labels for Year 2
y_year2_labels = y_test_year2

# Implement trading strategy for Linear Classifier
for idx, label in enumerate(y_pred_lda_year2):
    if label == 1:
        amount_linear_strategy += X_test_year2['mean_return'].iloc[idx]

# Implement trading strategy for Quadratic Classifier
for idx, label in enumerate(y_pred_qda_year2):
    if label == 1:
        amount_quadratic_strategy += X_test_year2['mean_return'].iloc[idx]

# Implement "buy-and-hold" strategy
for idx in range(len(y_year2_labels)):
    amount_buy_and_hold += X_test_year2['mean_return'].iloc[idx]

# Print final amounts for each strategy
print(f"Final amount for Linear Classifier Trading Strategy: ${amount_linear_strategy:.2f}")
print(f"Final amount for Quadratic Classifier Trading Strategy: ${amount_quadratic_strategy:.2f}")
print(f"Final amount for Buy-and-Hold Strategy: ${amount_buy_and_hold:.2f}")

# Compare the strategies
if amount_linear_strategy > amount_quadratic_strategy:
    print("Linear Classifier Trading Strategy resulted in a larger amount.")
elif amount_quadratic_strategy > amount_linear_strategy:
    print("Quadratic Classifier Trading Strategy resulted in a larger amount.")
else:
    print("Both trading strategies resulted in the same amount.")


# # for Spy

# # Question 2: what is the accuracy for year 2 for each classifier. Whichclassifier is ”better”?

# In[9]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis
from sklearn.metrics import accuracy_score

# Load data for Year 1 and Year 2 separately
df_year1 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/spy_weeky_return_volatility_2021.csv')
df_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab-Assg9/spy_weeky_return_volatility_2022.csv')

# Assuming that both CSV files have the same column names and structure
X_year1 = df_year1[['mean_return', 'volatility']]
y_year1 = df_year1['Labels']

X_year2 = df_year2[['mean_return', 'volatility']]
y_year2 = df_year2['Labels']

# Train-test split for Year 1 and Year 2
X_train_year1, X_test_year1, y_train_year1, y_test_year1 = train_test_split(X_year1, y_year1, test_size=0.2, random_state=42)
X_train_year2, X_test_year2, y_train_year2, y_test_year2 = train_test_split(X_year2, y_year2, test_size=0.2, random_state=42)

# Create and fit the LDA and QDA models for Year 1
lda_year1 = LinearDiscriminantAnalysis()
lda_year1.fit(X_train_year1, y_train_year1)

qda_year1 = QuadraticDiscriminantAnalysis()
qda_year1.fit(X_train_year1, y_train_year1)

# Predict using LDA for Year 2
y_pred_lda_year2 = lda_year2.predict(X_test_year2)

# Predict using QDA for Year 2
y_pred_qda_year2 = qda_year2.predict(X_test_year2)

# Calculate accuracy for Year 2 LDA
accuracy_lda_year2 = accuracy_score(y_test_year2, y_pred_lda_year2)

# Calculate accuracy for Year 2 QDA
accuracy_qda_year2 = accuracy_score(y_test_year2, y_pred_qda_year2)

# Print accuracy scores for Year 2
print('Linear discriminant classifier accuracy for Year 2:', accuracy_lda_year2)
print('Quadratic discriminant classifier accuracy for Year 2:', accuracy_qda_year2)



# # Question 3: compute the confusion matrix for year 2 for each classifier

# In[10]:


from sklearn.metrics import confusion_matrix

# Compute the confusion matrix for Year 2 data for LDA
confusion_matrix_lda_year2 = confusion_matrix(y_test_year2, y_pred_lda_year2)

# Compute the confusion matrix for Year 2 data for QDA
confusion_matrix_qda_year2 = confusion_matrix(y_test_year2, y_pred_qda_year2)

# Print the confusion matrices for Year 2
print("Confusion Matrix (LDA - Year 2):")
print(confusion_matrix_lda_year2)

print("\nConfusion Matrix (QDA - Year 2):")
print(confusion_matrix_qda_year2)


# # Question 4: what is true positive rate (sensitivity or recall) and truenegative rate (specificity) for year 2?

# In[11]:


def calculate_sensitivity_specificity(confusion_matrix):
    tn, fp, fn, tp = confusion_matrix.ravel()
    sensitivity = tp / (tp + fn)
    specificity = tn / (tn + fp)
    return sensitivity, specificity

# Calculate Sensitivity and Specificity for LDA on Year 2
sensitivity_lda_year2, specificity_lda_year2 = calculate_sensitivity_specificity(confusion_matrix_lda_year2)

# Calculate Sensitivity and Specificity for QDA on Year 2
sensitivity_qda_year2, specificity_qda_year2 = calculate_sensitivity_specificity(confusion_matrix_qda_year2)

# Print Sensitivity and Specificity for Year 2
print("Year 2 - LDA Sensitivity (True Positive Rate):", sensitivity_lda_year2)
print("Year 2 - LDA Specificity (True Negative Rate):", specificity_lda_year2)

print("Year 2 - QDA Sensitivity (True Positive Rate):", sensitivity_qda_year2)
print("Year 2 - QDA Specificity (True Negative Rate):", specificity_qda_year2)


# # Questionn 5: implement trading strategyies based on your labels for year 2 (for both linear and quadratic) and compare the performance with the ”buy-and-hold” strategy. Which strategy results in a larger amount at the end of the year?

# In[12]:


# Initialize initial investments
initial_investment = 100
amount_linear_strategy = initial_investment
amount_quadratic_strategy = initial_investment
amount_buy_and_hold = initial_investment

# Get the labels for Year 2
y_year2_labels = y_test_year2

# Implement trading strategy for Linear Classifier
for idx, label in enumerate(y_pred_lda_year2):
    if label == 1:
        amount_linear_strategy += X_test_year2['mean_return'].iloc[idx]

# Implement trading strategy for Quadratic Classifier
for idx, label in enumerate(y_pred_qda_year2):
    if label == 1:
        amount_quadratic_strategy += X_test_year2['mean_return'].iloc[idx]

# Implement "buy-and-hold" strategy
for idx in range(len(y_year2_labels)):
    amount_buy_and_hold += X_test_year2['mean_return'].iloc[idx]

# Print final amounts for each strategy
print(f"Final amount for Linear Classifier Trading Strategy: ${amount_linear_strategy:.2f}")
print(f"Final amount for Quadratic Classifier Trading Strategy: ${amount_quadratic_strategy:.2f}")
print(f"Final amount for Buy-and-Hold Strategy: ${amount_buy_and_hold:.2f}")

# Compare the strategies
if amount_linear_strategy > amount_quadratic_strategy:
    print("Linear Classifier Trading Strategy resulted in a larger amount.")
elif amount_quadratic_strategy > amount_linear_strategy:
    print("Quadratic Classifier Trading Strategy resulted in a larger amount.")
else:
    print("Both trading strategies resulted in the same amount.")


# In[ ]:




