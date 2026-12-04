#!/usr/bin/env python
# coding: utf-8

# # Question 1: 1)Assigning True Labels (for seperate training and testinfg data)

# In[9]:


import pandas as pd


chdrf_1stock = pd.read_csv('/Users/shivaniparab/Downloads/CHDRF_1stock_data.csv')
chdrf_2stock = pd.read_csv('/Users/shivaniparab/Downloads/CHDRF_2stock_data.csv')
spy_1stock = pd.read_csv('/Users/shivaniparab/Downloads/SPY_1stock_data.csv')
spy_2stock = pd.read_csv('/Users/shivaniparab/Downloads/SPY_2stock_data.csv')

# Function to calculate the "True Label" based on daily returns
def calculate_true_label(daily_return):
    return '+' if daily_return >= 0 else '-'

# Calculating "True Label" 
chdrf_1stock['True Label'] = chdrf_1stock['Return'].apply(calculate_true_label)
chdrf_2stock['True Label'] = chdrf_2stock['Return'].apply(calculate_true_label)
spy_1stock['True Label'] = spy_1stock['Return'].apply(calculate_true_label)
spy_2stock['True Label'] = spy_2stock['Return'].apply(calculate_true_label)

# Save the updated DataFrames with "True Label" to new CSV files
chdrf_1stock.to_csv('/Users/shivaniparab/Downloads/CHDRF_1stock_data.csv')
chdrf_2stock.to_csv('/Users/shivaniparab/Downloads/CHDRF_2stock_data.csv')
spy_1stock.to_csv('/Users/shivaniparab/Downloads/SPY_1stock_data.csv')
spy_2stock.to_csv('/Users/shivaniparab/Downloads/SPY_2stock_data.csv')


# # # Question 1: Assigning True Labels for single CSV files of CHDRF and SPY:

# In[7]:


import pandas as pd


chdrf_stock = pd.read_csv('/Users/shivaniparab/Downloads/CHDRF.csv')
spy_stock = pd.read_csv('/Users/shivaniparab/Downloads/SPY.csv')

# Function to calculate the "True Label" based on daily returns
def calculate_true_label(daily_return):
    return '+' if daily_return >= 0 else '-'

# Calculating "True Label" 
chdrf_stock['True Label'] = chdrf_stock['Return'].apply(calculate_true_label)
spy_stock['True Label'] = spy_stock['Return'].apply(calculate_true_label)

# Save the updated DataFrames with "True Label" to new CSV files
chdrf_stock.to_csv('/Users/shivaniparab/Downloads/assg3/CHDRF.csv')
spy_stock.to_csv('/Users/shivaniparab/Downloads/assg3/SPY.csv')


# # Question 1: 2)computing the default probability p∗ that the next day is a ”up” day.
# 
# 
# 

# In[8]:


import pandas as pd


# Load the datasets into pandas DataFrames
chdrf_stock = pd.read_csv('/Users/shivaniparab/Downloads/assg3/CHDRF.csv')
spy_stock= pd.read_csv('/Users/shivaniparab/Downloads/assg3/SPY.csv')


# Function to calculate the default probability based on "True Label"
def calculate_default_probability(data_frame, label='+'):
    total_trading_days = len(data_frame)
    up_days = len(data_frame[data_frame['True Label'] == label])
    return up_days / total_trading_days

# Calculating default probability for each dataset
default_probability_chdrf = calculate_default_probability(chdrf_stock, label='+')
default_probability_spy = calculate_default_probability(spy_stock, label='+')

print("Default Probability for CHDRF STOCK (p*):", default_probability_chdrf)
print("Default Probability for SPY STOCK (p*):", default_probability_spy)


# # Question 1: 3)the probability that after seeing k consecutive ”down days”, the next day is an ”up day”
# 
# 

# In[10]:


import pandas as pd

# Load the datasets into pandas DataFrames
chdrf_stock = pd.read_csv('/Users/shivaniparab/Downloads/assg3/CHDRF.csv')
spy_stock= pd.read_csv('/Users/shivaniparab/Downloads/assg3/SPY.csv')

chdrf_true_labels = chdrf_stock['True Label']
spy_true_labels = spy_stock['True Label']

# Function to calculate the probability of seeing an "up day" after k consecutive "down days"
def calculate_probability_up_after_down(true_labels, k):
    total_occurrences = 0
    up_after_down_occurrences = 0

    # Iterate through the true_labels to calculate the probabilities
    for i in range(len(true_labels) - k):
        if all(true_labels[j] == '-' for j in range(i, i + k)) and true_labels[i + k] == '+':
            up_after_down_occurrences += 1
        if all(true_labels[j] == '-' for j in range(i, i + k)):
            total_occurrences += 1

    return up_after_down_occurrences / total_occurrences if total_occurrences != 0 else 0

# Calculating probabilities for k = 1, 2, and 3 for both datasets
k_values = [1, 2, 3]
chdrf_probabilities = {}
spy_probabilities = {}

for k in k_values:
    chdrf_probabilities[k] = calculate_probability_up_after_down(chdrf_true_labels, k)
    spy_probabilities[k] = calculate_probability_up_after_down(spy_true_labels, k)

# Print the probabilities for both datasets
for k in k_values:
    print(f"Probability of seeing an 'up day' after {k} consecutive 'down days' for CHDRF Stock: {chdrf_probabilities[k]:.4f}")
    print(f"Probability of seeing an 'up day' after {k} consecutive 'down days' for SPY STOCK: {spy_probabilities[k]:.4f}")


# # Question 1: 4) the probability that after seeing k consecutive ”up days”, the next day is still an ”up day”
# 
# 

# In[11]:


import pandas as pd

# Load the datasets into pandas DataFrames
chdrf_stock = pd.read_csv('/Users/shivaniparab/Downloads/assg3/CHDRF.csv')
spy_stock = pd.read_csv('/Users/shivaniparab/Downloads/assg3/SPY.csv')


chdrf_true_labels = chdrf_stock['True Label']
spy_true_labels = spy_stock['True Label']

# Function to calculate the probability of seeing an "up day" after k consecutive "up days"
def calculate_probability_up_after_up(true_labels, k):
    total_occurrences = 0
    up_after_up_occurrences = 0

    # Iterate through the true_labels to calculate the probabilities
    for i in range(len(true_labels) - k):
        if all(true_labels[j] == '+' for j in range(i, i + k)) and true_labels[i + k] == '+':
            up_after_up_occurrences += 1
        if all(true_labels[j] == '+' for j in range(i, i + k)):
            total_occurrences += 1

    return up_after_up_occurrences / total_occurrences if total_occurrences != 0 else 0

# Calculating probabilities for k = 1, 2, and 3 for both datasets
k_values = [1, 2, 3]
chdrf_probabilities = {}
spy_probabilities = {}

for k in k_values:
    chdrf_probabilities[k] = calculate_probability_up_after_up(chdrf_true_labels, k)
    spy_probabilities[k] = calculate_probability_up_after_up(spy_true_labels, k)

# Print the probabilities for both datasets
for k in k_values:
    print(f"Probability of seeing an 'up day' after {k} consecutive 'up days' for CHDRF: {chdrf_probabilities[k]:.4f}")
    print(f"Probability of seeing an 'up day' after {k} consecutive 'up days' for SPY: {spy_probabilities[k]:.4f}")


# # Question 2: 1) for W = 2, 3, 4, compute predicted labels for each day in year 4 and 5 based on true labels in years 1,2 and 3 only. Perform this for your ticker and for ”spy”.
# 
# 
# 

# In[2]:


import pandas as pd

# Load the training and testing datasets
training_chdrf_stock = pd.read_csv('/Users/shivaniparab/Downloads/CHDRF_1stock_data.csv')
testing_chdrf_stock = pd.read_csv('/Users/shivaniparab/Downloads/CHDRF_2stock_data.csv')

training_spy_stock = pd.read_csv('/Users/shivaniparab/Downloads/SPY_1stock_data.csv')
testing_spy_stock = pd.read_csv('/Users/shivaniparab/Downloads/SPY_2stock_data.csv')


chdrf_true_labels_train = training_chdrf_stock['True Label']
spy_true_labels_train = training_spy_stock['True Label']

chdrf_true_labels_test = testing_chdrf_stock['True Label']
spy_true_labels_test = testing_spy_stock['True Label']

# Function to predict labels for each day based on the described procedure
def predict_labels(true_labels_train, true_labels_test, W):
    predicted_labels = []

    for i in range(W, len(true_labels_test)):
        # Get the sequence of last W true labels
        sequence = tuple(true_labels_test[i - W:i])

        # Count occurrences of sequences "sequence,-" and "sequence,+"
        count_minus = sum(1 for j in range(len(true_labels_train) - W) if tuple(true_labels_train[j:j+W]) == sequence and true_labels_train[j + W] == '-')
        count_plus = sum(1 for j in range(len(true_labels_train) - W) if tuple(true_labels_train[j:j+W]) == sequence and true_labels_train[j + W] == '+')

        # Predict the label for the next day based on counts
        if count_plus >= count_minus:
            predicted_labels.append('+')
        else:
            predicted_labels.append('-')

    return predicted_labels

# Define values of W
W_values = [2, 3, 4]

# Predict labels for each day in year 4 and 5 for different values of W
for W in W_values:
    print(f"Predicted labels for W = {W}:")
    print("For CHDRF Stock :")
    chdrf_predicted_labels = predict_labels(chdrf_true_labels_train, chdrf_true_labels_test, W)
    print(chdrf_predicted_labels)

    print("For SPY Stock:")
    spy_predicted_labels = predict_labels(spy_true_labels_train, spy_true_labels_test, W)
    print(spy_predicted_labels)
    print()


# # Question 2: 1) for W = 2, 3, 4, compute predicted labels for each day in year 4 and 5 based on true labels in years 1,2 and 3 only. Perform this for your ticker and for ”spy”. Adding the column to the CSV data set.
# 

# In[14]:


import pandas as pd

# Load the training and testing datasets
training_chdrf_stock = pd.read_csv('/Users/shivaniparab/Downloads/CHDRF_1stock_data.csv')
testing_chdrf_stock = pd.read_csv('/Users/shivaniparab/Downloads/CHDRF_2stock_data.csv')

training_spy_stock = pd.read_csv('/Users/shivaniparab/Downloads/SPY_1stock_data.csv')
testing_spy_stock = pd.read_csv('/Users/shivaniparab/Downloads/SPY_2stock_data.csv')

# Function to predict labels for each day based on the described procedure
def predict_labels(true_labels_train, true_labels_test, W):
    predicted_labels = []

    for i in range(W, len(true_labels_test)):
        # Get the sequence of last W true labels
        sequence = tuple(true_labels_test[i - W:i])

        # Count occurrences of sequences "sequence,-" and "sequence,+"
        count_minus = sum(1 for j in range(len(true_labels_train) - W) if tuple(true_labels_train[j:j+W]) == sequence and true_labels_train[j + W] == '-')
        count_plus = sum(1 for j in range(len(true_labels_train) - W) if tuple(true_labels_train[j:j+W]) == sequence and true_labels_train[j + W] == '+')

        # Predict the label for the next day based on counts
        if count_plus >= count_minus:
            predicted_labels.append('+')
        else:
            predicted_labels.append('-')

    return predicted_labels

# Define values of W
W_values = [2, 3, 4]


for W in W_values:
    print(f"Predicted labels for W = {W}:")
    chdrf_predicted_labels = predict_labels(training_chdrf_stock['True Label'], testing_chdrf_stock['True Label'], W)
    
    # Ensure lengths match and align the predictions with the appropriate rows
    testing_chdrf_stock = testing_chdrf_stock.head(len(chdrf_predicted_labels))
    testing_chdrf_stock[f'Predicted Label (W={W})'] = chdrf_predicted_labels

    spy_predicted_labels = predict_labels(training_spy_stock['True Label'], testing_spy_stock['True Label'], W)
    
    # Ensure lengths match and align the predictions with the appropriate rows
    testing_spy_stock = testing_spy_stock.head(len(spy_predicted_labels))
    testing_spy_stock[f'Predicted Label (W={W})'] = spy_predicted_labels
    print()

    # Save the modified testing datasets with predicted labels to CSV files
    testing_chdrf_stock.to_csv(f'/Users/shivaniparab/Downloads/CHDRF_2stock_data{W}.csv')
    testing_spy_stock.to_csv(f'/Users/shivaniparab/Downloads/SPY_2stock_data{W}.csv') 


# # Question 2: 2)for each W = 2, 3, 4, compute the accuracy - what percentage of true labels (both positive and negative) have you predicted correctly for the last two years
# 

# In[13]:


import pandas as pd

# Load the complete datasets
chdrf_stock = pd.read_csv('/Users/shivaniparab/Downloads/assg3/CHDRF.csv')
spy_stock = pd.read_csv('/Users/shivaniparab/Downloads/assg3/SPY.csv')


chdrf_true_labels = chdrf_stock['True Label']
spy_true_labels = spy_stock['True Label']

# Split the data into training (years 1, 2, 3) and testing (years 4, 5) sets
# 3 years for training and 2 years for testing
years_training = 3
total_years = 5
training_chdrf_true_labels = chdrf_true_labels[:years_training * 250]
testing_chdrf_true_labels = chdrf_true_labels[years_training * 250:]

training_spy_true_labels = spy_true_labels[:years_training * 250]
testing_spy_true_labels = spy_true_labels[years_training * 250:]

# Function to predict labels for each day based on the described procedure
def predict_labels(true_labels_train, true_labels_test, W):
    predicted_labels = []

    for i in range(W, len(true_labels_test)):
        # Get the sequence of last W true labels
        sequence = tuple(true_labels_test[i - W:i])

        # Count occurrences of sequences "sequence,-" and "sequence,+"
        count_minus = sum(1 for j in range(len(true_labels_train) - W) if tuple(true_labels_train[j:j+W]) == sequence and true_labels_train[j + W] == '-')
        count_plus = sum(1 for j in range(len(true_labels_train) - W) if tuple(true_labels_train[j:j+W]) == sequence and true_labels_train[j + W] == '+')

        # Predict the label for the next day based on counts
        if count_plus >= count_minus:
            predicted_labels.append('+')
        else:
            predicted_labels.append('-')

    return predicted_labels

# Function to calculate accuracy
def calculate_accuracy(true_labels, predicted_labels):
    correct_predictions = sum(1 for true_label, predicted_label in zip(true_labels, predicted_labels) if true_label == predicted_label)
    total_predictions = len(true_labels)
    accuracy = (correct_predictions / total_predictions) * 100
    return accuracy

# Define values of W
W_values = [2, 3, 4]

# Predict labels for each day in year 4 and 5 for different values of W
for W in W_values:
    print(f"Accuracy for W = {W}:")
    
    print("For CHDRF Stock :")
    chdrf_predicted_labels = predict_labels(training_chdrf_true_labels, testing_chdrf_true_labels, W)
    chdrf_accuracy = calculate_accuracy(testing_chdrf_true_labels, chdrf_predicted_labels)
    print(f"Accuracy: {chdrf_accuracy:.2f}%")
    
    print("For SPY Stock:")
    spy_predicted_labels = predict_labels(training_spy_true_labels, testing_spy_true_labels, W)
    spy_accuracy = calculate_accuracy(testing_spy_true_labels, spy_predicted_labels)
    print(f"Accuracy: {spy_accuracy:.2f}%")
    
    print()


# # Question 3: 1)compute ensemble labels for year 4 and 5 for both your stock and S&P-500.
# 

# In[21]:


#For Spy
import pandas as pd

# Function to compute ensemble label for a list of labels
def compute_ensemble_label(labels):
    counts = {'+': 0, '-': 0}
    for label in labels:
        counts[label] += 1

    # Determine the majority label
    if counts['+'] > counts['-']:
        return '+'
    elif counts['-'] > counts['+']:
        return '-'
    else:
        # If there's a tie, choose '+' (as per the provided logic)
        return '+'

# Compute ensemble labels for a given year
def compute_ensemble_labels_for_year(df, year):
    # Filter DataFrame for the specified year
    year_df = df[df['Year'] == year]

    # Initialize a dictionary to store ensemble labels for each day
    ensemble_labels = {}

    # Iterate through each row in the DataFrame
    for index, row in year_df.iterrows():
        # Get the predicted labels for the day
        predicted_labels = [row['Predicted Label (W=2)'], row['Predicted Label (W=3)'], row['Predicted Label (W=4)']]
        
        # Remove NaN values from the predicted labels and exclude empty strings
        predicted_labels = [label for label in predicted_labels if pd.notnull(label) and label.strip() != '']

        # Compute the ensemble label for the day
        ensemble_label = compute_ensemble_label(predicted_labels)

        # Store the ensemble label for the day using the date as the key
        ensemble_labels[row['Date']] = ensemble_label

    return ensemble_labels

# Compute ensemble labels for year 4
ensemble_labels_year_4 = compute_ensemble_labels_for_year(testing_spy_stock, 4)

# Compute ensemble labels for year 5
ensemble_labels_year_5 = compute_ensemble_labels_for_year(testing_spy_stock, 5)

# Update the DataFrame with the ensemble labels
testing_spy_stock.loc[testing_spy_stock['Year'] == 4, 'Ensemble Label Year 4'] = testing_spy_stock[testing_spy_stock['Year'] == 4]['Date'].map(ensemble_labels_year_4)
testing_spy_stock.loc[testing_spy_stock['Year'] == 5, 'Ensemble Label Year 5'] = testing_spy_stock[testing_spy_stock['Year'] == 5]['Date'].map(ensemble_labels_year_5)

# Fill any remaining NaN values with a default label (e.g., '+')
testing_spy_stock['Ensemble Label Year 4'].fillna('+', inplace=True)
testing_spy_stock['Ensemble Label Year 5'].fillna('+', inplace=True)

# Save the modified testing datasets with predicted labels to CSV files
testing_spy_stock.to_csv(f'/Users/shivaniparab/Downloads/SPY_3stock_data5.csv') 


# In[22]:


#FOR CHDRF
import pandas as pd

# Assuming testing_spy_stock is your DataFrame

# Function to compute ensemble label for a list of labels
def compute_ensemble_label(labels):
    counts = {'+': 0, '-': 0}
    for label in labels:
        counts[label] += 1

    # Determine the majority label
    if counts['+'] > counts['-']:
        return '+'
    elif counts['-'] > counts['+']:
        return '-'
    else:
        # If there's a tie, choose '+' (as per the provided logic)
        return '+'

# Compute ensemble labels for a given year
def compute_ensemble_labels_for_year(df, year):
    # Filter DataFrame for the specified year
    year_df = df[df['Year'] == year]

    # Initialize a dictionary to store ensemble labels for each day
    ensemble_labels = {}

    # Iterate through each row in the DataFrame
    for index, row in year_df.iterrows():
        # Get the predicted labels for the day
        predicted_labels = [row['Predicted Label (W=2)'], row['Predicted Label (W=3)'], row['Predicted Label (W=4)']]
        
        # Remove NaN values from the predicted labels and exclude empty strings
        predicted_labels = [label for label in predicted_labels if pd.notnull(label) and label.strip() != '']

        # Compute the ensemble label for the day
        ensemble_label = compute_ensemble_label(predicted_labels)

        # Store the ensemble label for the day using the date as the key
        ensemble_labels[row['Date']] = ensemble_label

    return ensemble_labels

# Compute ensemble labels for year 4
ensemble_labels_year_4 = compute_ensemble_labels_for_year(testing_chdrf_stock, 4)

# Compute ensemble labels for year 5
ensemble_labels_year_5 = compute_ensemble_labels_for_year(testing_chdrf_stock, 5)

# Update the DataFrame with the ensemble labels
testing_chdrf_stock.loc[testing_chdrf_stock['Year'] == 4, 'Ensemble Label Year 4'] = testing_chdrf_stock[testing_chdrf_stock['Year'] == 4]['Date'].map(ensemble_labels_year_4)
testing_chdrf_stock.loc[testing_chdrf_stock['Year'] == 5, 'Ensemble Label Year 5'] = testing_chdrf_stock[testing_chdrf_stock['Year'] == 5]['Date'].map(ensemble_labels_year_5)

# Fill any remaining NaN values with a default label (e.g., '+')
testing_chdrf_stock['Ensemble Label Year 4'].fillna('+', inplace=True)
testing_chdrf_stock['Ensemble Label Year 5'].fillna('+', inplace=True)

# Save the modified testing datasets with predicted labels to CSV files
testing_chdrf_stock.to_csv(f'/Users/shivaniparab/Downloads/CHDRF_3stock_data5.csv')
    


# # Question 3: 2)for both S&P-500 and your ticker, what percentage of labels in year 4 and 5 do you compute correctly by using ensemble?
# 

# In[26]:


import pandas as pd

# Load the CSV data for CHDRF
chdrf_stock = pd.read_csv('/Users/shivaniparab/Downloads/CHDRF_3stock_data5.csv')

# For year 4 CHDRF
chdrf_correct_predictions = (chdrf_stock['Ensemble Label Year 4'] == chdrf_stock['True Label']).sum()
chdrf_total_predictions = len(chdrf_stock)

# Calculate accuracy for year 4 CHDRF
accuracy4_chdrf_stock = (chdrf_correct_predictions / chdrf_total_predictions) * 100
print('Accuracy for CHDRF Stock for Year 4:', accuracy_chdrf_stock)

# For year 5 CHDRF
chdrf_correct_predictions = (chdrf_stock['Ensemble Label Year 5'] == chdrf_stock['True Label']).sum()
chdrf_total_predictions = len(chdrf_stock)

# Calculate accuracy for year 5 CHDRF
accuracy5_chdrf_stock = (chdrf_correct_predictions / chdrf_total_predictions) * 100
print('Accuracy for CHDRF Stock for Year 5:', accuracy_chdrf_stock)

# Load the CSV data for SPY
spy_stock = pd.read_csv('/Users/shivaniparab/Downloads/SPY_3stock_data5.csv')

# For year 4 SPY
spy_correct_predictions = (spy_stock['Ensemble Label Year 4'] == spy_stock['True Label']).sum()
spy_total_predictions = len(spy_stock)

# Calculate accuracy for year 4 SPY
accuracy4_spy_stock = (spy_correct_predictions / spy_total_predictions) * 100
print('Accuracy for SPY Stock for Year 4:', accuracy_spy_stock)

# For year 5 SPY
spy_correct_predictions = (spy_stock['Ensemble Label Year 5'] == spy_stock['True Label']).sum()
spy_total_predictions = len(spy_stock)

# Calculate accuracy for year 5 SPY
accuracy5_spy_stock = (spy_correct_predictions / spy_total_predictions) * 100
print('Accuracy for SPY Stock for Year 5:', accuracy_spy_stock)


# # Question 3: 2)did you improve your accuracy on predicting ”−” labels byusing ensemble compared to W = 2, 3, 4?
# 

# In[29]:


import pandas as pd

chdrf_stock = pd.read_csv('/Users/shivaniparab/Downloads/CHDRF_3stock_data5.csv')
spy_stock = pd.read_csv('/Users/shivaniparab/Downloads/SPY_3stock_data5.csv')

# Function to calculate accuracy for predicting "-" labels
def calculate_accuracy_for_minus_label(df, predicted_label_column):
    correct_predictions = (df[predicted_label_column] == '-').sum()
    total_predictions = len(df)
    accuracy = (correct_predictions / total_predictions) * 100
    return accuracy

# Calculate accuracy for predicting "-" labels for each approach for CHDRF
accuracy_w2_minus_chdrf = calculate_accuracy_for_minus_label(chdrf_stock, 'Predicted Label (W=2)')
accuracy_w3_minus_chdrf = calculate_accuracy_for_minus_label(chdrf_stock, 'Predicted Label (W=3)')
accuracy_w4_minus_chdrf = calculate_accuracy_for_minus_label(chdrf_stock, 'Predicted Label (W=4)')
accuracy_ensemble4_minus_chdrf = calculate_accuracy_for_minus_label(chdrf_stock, 'Ensemble Label Year 4')
accuracy_ensemble5_minus_chdrf = calculate_accuracy_for_minus_label(chdrf_stock, 'Ensemble Label Year 5')

# Calculate accuracy for predicting "-" labels for each approach for SPY
accuracy_w2_minus_spy = calculate_accuracy_for_minus_label(spy_stock, 'Predicted Label (W=2)')
accuracy_w3_minus_spy = calculate_accuracy_for_minus_label(spy_stock, 'Predicted Label (W=3)')
accuracy_w4_minus_spy = calculate_accuracy_for_minus_label(spy_stock, 'Predicted Label (W=4)')
accuracy_ensemble4_minus_spy = calculate_accuracy_for_minus_label(spy_stock, 'Ensemble Label Year 4')
accuracy_ensemble5_minus_spy = calculate_accuracy_for_minus_label(spy_stock, 'Ensemble Label Year 5')

# Print the accuracies for predicting "-" labels for each approach for both datasets
print('Accuracy for predicting "-" labels using W=2 for Dataset 1:', accuracy_w2_minus_chdrf)
print('Accuracy for predicting "-" labels using W=3 for Dataset 1:', accuracy_w3_minus_chdrf)
print('Accuracy for predicting "-" labels using W=4 for Dataset 1:', accuracy_w4_minus_chdrf)
print('Accuracy for predicting "-" labels using ensemble4 for Dataset 1:', accuracy_ensemble4_minus_chdrf)
print('Accuracy for predicting "-" labels using ensemble5 for Dataset 1:', accuracy_ensemble5_minus_chdrf)
print('\n')
print('Accuracy for predicting "-" labels using W=2 for Dataset 2:', accuracy_w2_minus_spy)
print('Accuracy for predicting "-" labels using W=3 for Dataset 2:', accuracy_w3_minus_spy)
print('Accuracy for predicting "-" labels using W=4 for Dataset 2:', accuracy_w4_minus_spy)
print('Accuracy for predicting "-" labels using ensemble4 for Dataset 2:', accuracy_ensemble4_minus_spy)
print('Accuracy for predicting "-" labels using ensemble5 for Dataset 2:', accuracy_ensemble5_minus_spy)


# # Question 3: 3)did you improve your accuracy on predicting ”+” labels byusing ensemble compared to W = 2, 3, 4?

# In[30]:


import pandas as pd

chdrf_stock = pd.read_csv('/Users/shivaniparab/Downloads/CHDRF_3stock_data5.csv')
spy_stock = pd.read_csv('/Users/shivaniparab/Downloads/SPY_3stock_data5.csv')

def calculate_accuracy_for_plus_label(df, predicted_label_column):
    correct_predictions = (df[predicted_label_column] == '+').sum()
    total_predictions = len(df)
    accuracy = (correct_predictions / total_predictions) * 100
    return accuracy

  

# Calculate accuracy for predicting "+" labels for each approach for CHDRF
accuracy_w2_plus_chdrf = calculate_accuracy_for_plus_label(chdrf_stock, 'Predicted Label (W=2)')
accuracy_w3_plus_chdrf = calculate_accuracy_for_plus_label(chdrf_stock, 'Predicted Label (W=3)')
accuracy_w4_plus_chdrf = calculate_accuracy_for_plus_label(chdrf_stock, 'Predicted Label (W=4)')
accuracy_ensemble4_plus_chdrf = calculate_accuracy_for_plus_label(chdrf_stock, 'Ensemble Label Year 4')
accuracy_ensemble5_plus_chdrf = calculate_accuracy_for_plus_label(chdrf_stock, 'Ensemble Label Year 5')

# Calculate accuracy for predicting "+" labels for each approach for SPY
accuracy_w2_plus_spy = calculate_accuracy_for_plus_label(spy_stock, 'Predicted Label (W=2)')
accuracy_w3_plus_spy = calculate_accuracy_for_plus_label(spy_stock, 'Predicted Label (W=3)')
accuracy_w4_plus_spy = calculate_accuracy_for_plus_label(spy_stock, 'Predicted Label (W=4)')
accuracy_ensemble4_plus_spy = calculate_accuracy_for_plus_label(spy_stock, 'Ensemble Label Year 4')
accuracy_ensemble5_plus_spy = calculate_accuracy_for_plus_label(spy_stock, 'Ensemble Label Year 5')

# Print the accuracies for predicting "+" labels for each approach for both datasets
print('Accuracy for predicting "+" labels using W=2 for Dataset 1:', accuracy_w2_plus_chdrf)
print('Accuracy for predicting "+" labels using W=3 for Dataset 1:', accuracy_w3_plus_chdrf)
print('Accuracy for predicting "+" labels using W=4 for Dataset 1:', accuracy_w4_plus_chdrf)
print('Accuracy for predicting "+" labels using ensemble4 for Dataset 1:', accuracy_ensemble4_plus_chdrf)
print('Accuracy for predicting "+" labels using ensemble5 for Dataset 1:', accuracy_ensemble5_plus_chdrf)
print('\n')
print('Accuracy for predicting "+" labels using W=2 for Dataset 2:', accuracy_w2_plus_spy)
print('Accuracy for predicting "+" labels using W=3 for Dataset 2:', accuracy_w3_plus_spy)
print('Accuracy for predicting "+" labels using W=4 for Dataset 2:', accuracy_w4_plus_spy)
print('Accuracy for predicting "+" labels using ensemble4 for Dataset 2:', accuracy_ensemble4_plus_spy)
print('Accuracy for predicting "+" labels using ensemble5 for Dataset 2:', accuracy_ensemble5_plus_spy)


# # Question 4:

# In[34]:


import pandas as pd

# Load the CSV data 
chdrf_stock = pd.read_csv('/Users/shivaniparab/Downloads/CHDRF_3stock_data5.csv')
spy_stock = pd.read_csv('/Users/shivaniparab/Downloads/SPY_3stock_data5.csv')


# Extract the true labels and predicted labels for each W value and ensemble
true_labels = {
    'chdrf': chdrf_stock['True Label'].tolist(),
    'spy': spy_stock['True Label'].tolist()
}

predicted_labels = {
    'W2c': chdrf_stock['Predicted Label (W=2)'].tolist(),
    'W3c': chdrf_stock['Predicted Label (W=3)'].tolist(),
    'W4c': chdrf_stock['Predicted Label (W=4)'].tolist(),
    'ensemble4c': chdrf_stock['Ensemble Label Year 4'].tolist(),
    'ensemble5c': chdrf_stock['Ensemble Label Year 5'].tolist(),
    'W2s': spy_stock['Predicted Label (W=2)'].tolist(),
    'W3s': spy_stock['Predicted Label (W=3)'].tolist(),
    'W4s': spy_stock['Predicted Label (W=4)'].tolist(),
    'ensemble4s': spy_stock['Ensemble Label Year 4'].tolist(),
    'ensemble5s': spy_stock['Ensemble Label Year 5'].tolist()
}

# Initialize dictionaries to store the statistics for each W value and ensemble for each dataset
statistics = {W: {dataset: {} for dataset in ['chdrf', 'spy']} for W in ['W2c', 'W3c', 'W4c', 'ensemble4c','ensemble5c', 'W2s', 'W3s', 'W4s', 'ensemble4s' , 'ensemble5s']}

# Compute statistics for each W value and ensemble for each dataset
for W in ['W2c', 'W3c', 'W4c', 'ensemble4c','ensemble5c', 'W2s', 'W3s', 'W4s', 'ensemble4s' , 'ensemble5s']:
    for dataset in ['chdrf', 'spy']:
        true_positives = sum(1 for true_label, predicted_label in zip(true_labels[dataset], predicted_labels[W]) if true_label == predicted_label == '+')
        false_positives = sum(1 for true_label, predicted_label in zip(true_labels[dataset], predicted_labels[W]) if true_label == '-' and predicted_label == '+')
        true_negatives = sum(1 for true_label, predicted_label in zip(true_labels[dataset], predicted_labels[W]) if true_label == predicted_label == '-')
        false_negatives = sum(1 for true_label, predicted_label in zip(true_labels[dataset], predicted_labels[W]) if true_label == '+' and predicted_label == '-')

        true_positive_rate = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) != 0 else 0
        true_negative_rate = true_negatives / (true_negatives + false_positives) if (true_negatives + false_positives) != 0 else 0

        statistics[W][dataset]['TP'] = true_positives
        statistics[W][dataset]['FP'] = false_positives
        statistics[W][dataset]['TN'] = true_negatives
        statistics[W][dataset]['FN'] = false_negatives
        statistics[W][dataset]['TPR'] = true_positive_rate
        statistics[W][dataset]['TNR'] = true_negative_rate

# Print the statistics
print("Statistics:")

for W in ['W2c', 'W3c', 'W4c', 'ensemble4c','ensemble5c', 'W2s', 'W3s', 'W4s', 'ensemble4s' , 'ensemble5s']:
    print(f"\nFor W = {W}:")
    for dataset in ['chdrf', 'spy']:
        print(f"\nFor {dataset}:")
        print("True Positives (TP):", statistics[W][dataset]['TP'])
        print("False Positives (FP):", statistics[W][dataset]['FP'])
        print("True Negatives (TN):", statistics[W][dataset]['TN'])
        print("False Negatives (FN):", statistics[W][dataset]['FN'])
        print("True Positive Rate (TPR):", statistics[W][dataset]['TPR'])
        print("True Negative Rate (TNR):", statistics[W][dataset]['TNR'])


# #  Question 5: Plot the growth of your amount for 2 years if you trade based on best W∗ and on ensemble. On the same graph, plot the growth of your portfolio for ”buy-and hold” strategy

# In[92]:


import pandas as pd
import matplotlib.pyplot as plt

# Load the data
merged_df = pd.read_csv('/Users/shivaniparab/Downloads/CHDRF_3stock_data5.csv')
merged_df = merged_df.fillna(0)

# Define a function to map '+' to +1 and '-' to -1
def map_labels(label):
    if label == '+':
        return 1
    elif label == '-':
        return -1
    else:
        return 0

merged_df['Predicted_Labels_W2'] = merged_df['Predicted Label (W=2)'].apply(map_labels)
merged_df['Ensemble_Label4'] = merged_df['Ensemble Label Year 4'].apply(map_labels)
merged_df['Ensemble_Label5'] = merged_df['Ensemble Label Year 5'].apply(map_labels)

# Initialize variables
initial_balance = 100  
balance_w2 = [initial_balance]  
balance_ensemble4 = [initial_balance]  
balance_ensemble5 = [initial_balance]  

# Calculate portfolio balance over time
for index, row in merged_df.iterrows():
    balance_w2.append(balance_w2[-1] * (1 + row['Return'] * row['Predicted_Labels_W2']))
    balance_ensemble4.append(balance_ensemble4[-1] * (1 + row['Return'] * row['Ensemble_Label4']))
    balance_ensemble5.append(balance_ensemble5[-1] * (1 + row['Return'] * row['Ensemble_Label5']))

date_index = pd.to_datetime(merged_df['Date'])

# Plot the portfolio growth
plt.figure(figsize=(12, 6))
plt.plot(date_index, balance_w2[:len(date_index)], label='Trading with W2', linestyle='--')
plt.plot(date_index, balance_ensemble4[:len(date_index)], label='Trading with Ensemble4', linestyle='-')
plt.plot(date_index, balance_ensemble5[:len(date_index)], label='Trading with Ensemble5', linestyle='-.')
plt.title('Portfolio Growth Over Time')
plt.xlabel('Date')
plt.ylabel('Portfolio Value ($)')
plt.ylim(0, 200)  # Set y-axis limit for better visualization
plt.legend()
plt.grid(True)
plt.show()


# In[ ]:




