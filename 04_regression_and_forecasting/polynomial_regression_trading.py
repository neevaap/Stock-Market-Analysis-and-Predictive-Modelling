#!/usr/bin/env python
# coding: utf-8

# # for Chdrf

# # Question 1: take weekly data for year 1. For each W = 5, 6, . . . , 12 and for each d = 1, 2, 3 construct the corresponding polynomials Use these polynomials to predict weekly labels. Plot the accuracy - on x axis you have W and you plot three curves for accuracy (separate curve for each d)

# In[1]:


import pandas as pd
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Load the data from CSV files
year1_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab_Assg8/chdrf_year1_weekly_new.csv")
year2_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab_Assg8/chdrf_year2_weekly_new.csv")

# Extract relevant columns
columns_to_use = ['Week_Number', 'Adj Close', 'Labels']
year1_data = year1_data[columns_to_use]
year2_data = year2_data[columns_to_use]

# Define the range of W values
W_values = list(range(5, 13))

# Initialize lists to store accuracy for each degree d
accuracy_results_d1 = []
accuracy_results_d2 = []
accuracy_results_d3 = []

for d in [1, 2, 3]:
    for W in W_values:
        # Create polynomial features
        poly = PolynomialFeatures(degree=d)
        
        # Extract data for the first W weeks
        X = year1_data.loc[year1_data['Week_Number'] <= W, 'Week_Number'].values.reshape(-1, 1)
        y = year1_data.loc[year1_data['Week_Number'] <= W, 'Adj Close'].values

        # Transform the features to include polynomial terms
        X_poly = poly.fit_transform(X)

        # Fit a linear regression model
        model = LinearRegression()
        model.fit(X_poly, y)

        # Make predictions
        X_next_week = poly.transform(np.array(W + 1).reshape(1, -1))
        P_star_W_plus_1 = model.predict(X_next_week)

        # Assign labels
        if P_star_W_plus_1 > y[-1]:
            predicted_label = 'green'
        elif P_star_W_plus_1 < y[-1]:
            predicted_label = 'red'
        else:
            predicted_label = year1_data.loc[year1_data['Week_Number'] == W, 'Labels'].values[0]

        # Calculate accuracy
        actual_label = year2_data.loc[year2_data['Week_Number'] == W + 1, 'Labels'].values[0]
        accuracy = 1 if predicted_label == actual_label else 0

        if d == 1:
            accuracy_results_d1.append(accuracy)
        elif d == 2:
            accuracy_results_d2.append(accuracy)
        else:
            accuracy_results_d3.append(accuracy)

# Plot the accuracy results
plt.figure(figsize=(10, 6))
plt.plot(W_values, accuracy_results_d1, label='Degree 1')
plt.plot(W_values, accuracy_results_d2, label='Degree 2')
plt.plot(W_values, accuracy_results_d3, label='Degree 3')
plt.xlabel('W (Number of Weeks)')
plt.ylabel('Accuracy')
plt.legend()
plt.title('Accuracy of Polynomial Models for Different Degrees')
plt.show()


# # Question 2: for each d take the best W that gives you the highest accuracy. Use this W to predict labels for year 2. What is your accuracy?

# In[ ]:


# import pandas as pd
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Load the data from CSV files
year1_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab_Assg8/chdrf_year1_weekly_new.csv")
year2_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab_Assg8/chdrf_year2_weekly_new.csv")

# Extract relevant columns
columns_to_use = ['Week_Number', 'Adj Close', 'Labels']
year1_data = year1_data[columns_to_use]
year2_data = year2_data[columns_to_use]

# Define the range of W values
W_values = list(range(5, 13))

# Initialize a variable to store the best degree
best_degree = None

# Initialize dictionaries to store the best W for each degree
best_W = {1: None, 2: None, 3: None}
max_accuracy = {1: 0, 2: 0, 3: 0}

for d in [1, 2, 3]:
    for W in W_values:
        # Create polynomial features
        poly = PolynomialFeatures(degree=d)
        
        # Extract data for the first W weeks
        X = year1_data.loc[year1_data['Week_Number'] <= W, 'Week_Number'].values.reshape(-1, 1)
        y = year1_data.loc[year1_data['Week_Number'] <= W, 'Adj Close'].values

        # Transform the features to include polynomial terms
        X_poly = poly.fit_transform(X)

        # Fit a linear regression model
        model = LinearRegression()
        model.fit(X_poly, y)

        # Make predictions
        X_next_week = poly.transform(np.array(W + 1).reshape(1, -1))
        P_star_W_plus_1 = model.predict(X_next_week)

        # Assign labels
        if P_star_W_plus_1 > y[-1]:
            predicted_label = 'green'
        elif P_star_W_plus_1 < y[-1]:
            predicted_label = 'red'
        else:
            predicted_label = year1_data.loc[year1_data['Week_Number'] == W, 'Labels'].values[0]

        # Calculate accuracy
        actual_label = year2_data.loc[year2_data['Week_Number'] == W + 1, 'Labels'].values[0]
        accuracy = 1 if predicted_label == actual_label else 0

        if accuracy > max_accuracy[d]:
            max_accuracy[d] = accuracy
            best_W[d] = W

# Find the degree with the highest accuracy
for d in [1, 2, 3]:
    if max_accuracy[d] > max_accuracy.get(best_degree, 0):
        best_degree = d

if best_degree is not None:
    best_W_d = best_W[best_degree]
    
    if best_W_d is not None:
        # Use the best W for the best degree to predict labels for year 2
        predicted_labels_year2 = []

        # Create polynomial features
        poly = PolynomialFeatures(degree=best_degree)

        # Extract data for the first best_W_d weeks in year 1
        X = year1_data.loc[year1_data['Week_Number'] <= best_W_d, 'Week_Number'].values.reshape(-1, 1)
        y = year1_data.loc[year1_data['Week_Number'] <= best_W_d, 'Adj Close'].values

        # Transform the features to include polynomial terms
        X_poly = poly.fit_transform(X)

        # Fit a linear regression model
        model = LinearRegression()
        model.fit(X_poly, y)

        # Make predictions for year 2 using the best W
        X_year2 = np.array(best_W_d + 1).reshape(1, -1)
        X_year2_poly = poly.transform(X_year2)
        P_star_year2 = model.predict(X_year2_poly)

        # Assign labels for year 2
        if P_star_year2 > y[-1]:
            predicted_label_year2 = 'green'
        elif P_star_year2 < y[-1]:
            predicted_label_year2 = 'red'
        else:
            predicted_label_year2 = year1_data.loc[year1_data['Week_Number'] == best_W_d, 'Labels'].values[0]

        predicted_labels_year2.append(predicted_label_year2)

        # Calculate accuracy for year 2
        actual_labels_year2 = year2_data.loc[year2_data['Week_Number'] == best_W_d + 1, 'Labels'].values
        accuracy_year2 = accuracy_score(actual_labels_year2, predicted_labels_year2)
        print(f"Accuracy on year 2 data with best W values: {accuracy_year2}")
    else:
        print("No valid best W found for the best degree.")
else:
    print("No valid best degree found.")


# # Question 3: compute confusion matrices (for each d) for year 2

# In[7]:


from sklearn.metrics import confusion_matrix

# Initialize dictionaries to store the confusion matrices for each degree
confusion_matrices = {1: None, 2: None, 3: None}

for d in [1, 2, 3]:
    best_W_d = best_W.get(d)
    
    if best_W_d is not None:
        # Create polynomial features
        poly = PolynomialFeatures(degree=d)

        # Extract data for the first best_W_d weeks in year 1
        X = year1_data.loc[year1_data['Week_Number'] <= best_W_d, 'Week_Number'].values.reshape(-1, 1)
        y = year1_data.loc[year1_data['Week_Number'] <= best_W_d, 'Adj Close'].values

        # Transform the features to include polynomial terms
        X_poly = poly.fit_transform(X)

        # Fit a linear regression model
        model = LinearRegression()
        model.fit(X_poly, y)

        # Make predictions for year 2 using the best W
        X_year2 = np.array(best_W_d + 1).reshape(1, -1)
        X_year2_poly = poly.transform(X_year2)
        P_star_year2 = model.predict(X_year2_poly)

        # Assign labels for year 2
        if P_star_year2 > y[-1]:
            predicted_label_year2 = 'green'
        elif P_star_year2 < y[-1]:
            predicted_label_year2 = 'red'
        else:
            predicted_label_year2 = year1_data.loc[year1_data['Week_Number'] == best_W_d, 'Labels'].values[0]

        # Calculate confusion matrix for year 2
        actual_labels_year2 = year2_data.loc[year2_data['Week_Number'] == best_W_d + 1, 'Labels'].values
        confusion_matrix_year2 = confusion_matrix(actual_labels_year2, [predicted_label_year2])

        confusion_matrices[d] = confusion_matrix_year2

# Print the confusion matrices
for d in [1, 2, 3]:
    print(f"Confusion Matrix for degree {d}:")
    print(confusion_matrices[d])


# # Question 4: implement three trading strategies for year 2 (for each d using the ”best” values for W from year 1 that you have computed)

# In[15]:


strategies = ["Buy and Hold", "Weekly Trading", "Rebalance"]
initial_cash = 10000  # Initial cash for the portfolio

for d in [1, 2, 3]:
    best_W_d = 1
    
    if best_W_d is not None:
        print(f"Trading Strategy for Degree {d}:")

        # Initialize the portfolio with cash
        cash = initial_cash
        assets = 0
        portfolio_value = [initial_cash]

        for i in range(len(predicted_labels_year2)):
            label = predicted_labels_year2[i]
            adj_close = year2_data.loc[year2_data['Week_Number'] == best_W_d + i + 1, 'Adj Close'].values[0]

            if strategies[0] == "Buy and Hold":
                if label == "green":
                    assets += cash / adj_close
                    cash = 0

            elif strategies[1] == "Weekly Trading":
                if label == "green":
                    assets += cash / adj_close
                    cash = 0
                else:
                    cash += assets * adj_close
                    assets = 0

            elif strategies[2] == "Rebalance":
                if label == "green":
                    assets += cash / adj_close
                    cash = 0
                else:
                    cash += assets * adj_close
                    assets = 0

            # Calculate portfolio value
            portfolio_value.append(cash + assets * adj_close)

        print(f"Final Portfolio Value: ${portfolio_value[-1]:.2f}")
    else:
        print(f"No valid best W found for Degree {d}. Skipping.")




# # for Spy

# # Question 1: take weekly data for year 1. For each W = 5, 6, . . . , 12 and for each d = 1, 2, 3 construct the corresponding polynomials Use these polynomials to predict weekly labels. Plot the accuracy - on x axis you have W and you plot three curves for accuracy (separate curve for each d)

# In[ ]:


import pandas as pd
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Load the data from CSV files
year1_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab_Assg8/chdrf_year1_weekly_new.csv")
year2_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab_Assg8/chdrf_year2_weekly_new.csv")

# Extract relevant columns
columns_to_use = ['Week_Number', 'Adj Close', 'Labels']
year1_data = year1_data[columns_to_use]
year2_data = year2_data[columns_to_use]

# Define the range of W values
W_values = list(range(5, 13))

# Initialize lists to store accuracy for each degree d
accuracy_results_d1 = []
accuracy_results_d2 = []
accuracy_results_d3 = []

for d in [1, 2, 3]:
    for W in W_values:
        # Create polynomial features
        poly = PolynomialFeatures(degree=d)
        
        # Extract data for the first W weeks
        X = year1_data.loc[year1_data['Week_Number'] <= W, 'Week_Number'].values.reshape(-1, 1)
        y = year1_data.loc[year1_data['Week_Number'] <= W, 'Adj Close'].values

        # Transform the features to include polynomial terms
        X_poly = poly.fit_transform(X)

        # Fit a linear regression model
        model = LinearRegression()
        model.fit(X_poly, y)

        # Make predictions
        X_next_week = poly.transform(np.array(W + 1).reshape(1, -1))
        P_star_W_plus_1 = model.predict(X_next_week)

        # Assign labels
        if P_star_W_plus_1 > y[-1]:
            predicted_label = 'green'
        elif P_star_W_plus_1 < y[-1]:
            predicted_label = 'red'
        else:
            predicted_label = year1_data.loc[year1_data['Week_Number'] == W, 'Labels'].values[0]

        # Calculate accuracy
        actual_label = year2_data.loc[year2_data['Week_Number'] == W + 1, 'Labels'].values[0]
        accuracy = 1 if predicted_label == actual_label else 0

        if d == 1:
            accuracy_results_d1.append(accuracy)
        elif d == 2:
            accuracy_results_d2.append(accuracy)
        else:
            accuracy_results_d3.append(accuracy)

# Plot the accuracy results
plt.figure(figsize=(10, 6))
plt.plot(W_values, accuracy_results_d1, label='Degree 1')
plt.plot(W_values, accuracy_results_d2, label='Degree 2')
plt.plot(W_values, accuracy_results_d3, label='Degree 3')
plt.xlabel('W (Number of Weeks)')
plt.ylabel('Accuracy')
plt.legend()
plt.title('Accuracy of Polynomial Models for Different Degrees')
plt.show()


# #  Question 2: for each d take the best W that gives you the highest accuracy. Use this W to predict labels for year 2. What is your accuracy?

# In[ ]:


# import pandas as pd
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Load the data from CSV files
year1_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab_Assg8/chdrf_year1_weekly_new.csv")
year2_data = pd.read_csv("/Users/shivaniparab/Downloads/Shivani_Parab_Assg8/chdrf_year2_weekly_new.csv")

# Extract relevant columns
columns_to_use = ['Week_Number', 'Adj Close', 'Labels']
year1_data = year1_data[columns_to_use]
year2_data = year2_data[columns_to_use]

# Define the range of W values
W_values = list(range(5, 13))

# Initialize a variable to store the best degree
best_degree = None

# Initialize dictionaries to store the best W for each degree
best_W = {1: None, 2: None, 3: None}
max_accuracy = {1: 0, 2: 0, 3: 0}

for d in [1, 2, 3]:
    for W in W_values:
        # Create polynomial features
        poly = PolynomialFeatures(degree=d)
        
        # Extract data for the first W weeks
        X = year1_data.loc[year1_data['Week_Number'] <= W, 'Week_Number'].values.reshape(-1, 1)
        y = year1_data.loc[year1_data['Week_Number'] <= W, 'Adj Close'].values

        # Transform the features to include polynomial terms
        X_poly = poly.fit_transform(X)

        # Fit a linear regression model
        model = LinearRegression()
        model.fit(X_poly, y)

        # Make predictions
        X_next_week = poly.transform(np.array(W + 1).reshape(1, -1))
        P_star_W_plus_1 = model.predict(X_next_week)

        # Assign labels
        if P_star_W_plus_1 > y[-1]:
            predicted_label = 'green'
        elif P_star_W_plus_1 < y[-1]:
            predicted_label = 'red'
        else:
            predicted_label = year1_data.loc[year1_data['Week_Number'] == W, 'Labels'].values[0]

        # Calculate accuracy
        actual_label = year2_data.loc[year2_data['Week_Number'] == W + 1, 'Labels'].values[0]
        accuracy = 1 if predicted_label == actual_label else 0

        if accuracy > max_accuracy[d]:
            max_accuracy[d] = accuracy
            best_W[d] = W

# Find the degree with the highest accuracy
for d in [1, 2, 3]:
    if max_accuracy[d] > max_accuracy.get(best_degree, 0):
        best_degree = d

if best_degree is not None:
    best_W_d = best_W[best_degree]
    
    if best_W_d is not None:
        # Use the best W for the best degree to predict labels for year 2
        predicted_labels_year2 = []

        # Create polynomial features
        poly = PolynomialFeatures(degree=best_degree)

        # Extract data for the first best_W_d weeks in year 1
        X = year1_data.loc[year1_data['Week_Number'] <= best_W_d, 'Week_Number'].values.reshape(-1, 1)
        y = year1_data.loc[year1_data['Week_Number'] <= best_W_d, 'Adj Close'].values

        # Transform the features to include polynomial terms
        X_poly = poly.fit_transform(X)

        # Fit a linear regression model
        model = LinearRegression()
        model.fit(X_poly, y)

        # Make predictions for year 2 using the best W
        X_year2 = np.array(best_W_d + 1).reshape(1, -1)
        X_year2_poly = poly.transform(X_year2)
        P_star_year2 = model.predict(X_year2_poly)

        # Assign labels for year 2
        if P_star_year2 > y[-1]:
            predicted_label_year2 = 'green'
        elif P_star_year2 < y[-1]:
            predicted_label_year2 = 'red'
        else:
            predicted_label_year2 = year1_data.loc[year1_data['Week_Number'] == best_W_d, 'Labels'].values[0]

        predicted_labels_year2.append(predicted_label_year2)

        # Calculate accuracy for year 2
        actual_labels_year2 = year2_data.loc[year2_data['Week_Number'] == best_W_d + 1, 'Labels'].values
        accuracy_year2 = accuracy_score(actual_labels_year2, predicted_labels_year2)
        print(f"Accuracy on year 2 data with best W values: {accuracy_year2}")
    else:
        print("No valid best W found for the best degree.")
else:
    print("No valid best degree found.")


# # Question 3: compute confusion matrices (for each d) for year 2

# In[ ]:


from sklearn.metrics import confusion_matrix

# Initialize dictionaries to store the confusion matrices for each degree
confusion_matrices = {1: None, 2: None, 3: None}

for d in [1, 2, 3]:
    best_W_d = best_W.get(d)
    
    if best_W_d is not None:
        # Create polynomial features
        poly = PolynomialFeatures(degree=d)

        # Extract data for the first best_W_d weeks in year 1
        X = year1_data.loc[year1_data['Week_Number'] <= best_W_d, 'Week_Number'].values.reshape(-1, 1)
        y = year1_data.loc[year1_data['Week_Number'] <= best_W_d, 'Adj Close'].values

        # Transform the features to include polynomial terms
        X_poly = poly.fit_transform(X)

        # Fit a linear regression model
        model = LinearRegression()
        model.fit(X_poly, y)

        # Make predictions for year 2 using the best W
        X_year2 = np.array(best_W_d + 1).reshape(1, -1)
        X_year2_poly = poly.transform(X_year2)
        P_star_year2 = model.predict(X_year2_poly)

        # Assign labels for year 2
        if P_star_year2 > y[-1]:
            predicted_label_year2 = 'green'
        elif P_star_year2 < y[-1]:
            predicted_label_year2 = 'red'
        else:
            predicted_label_year2 = year1_data.loc[year1_data['Week_Number'] == best_W_d, 'Labels'].values[0]

        # Calculate confusion matrix for year 2
        actual_labels_year2 = year2_data.loc[year2_data['Week_Number'] == best_W_d + 1, 'Labels'].values
        confusion_matrix_year2 = confusion_matrix(actual_labels_year2, [predicted_label_year2])

        confusion_matrices[d] = confusion_matrix_year2

# Print the confusion matrices
for d in [1, 2, 3]:
    print(f"Confusion Matrix for degree {d}:")
    print(confusion_matrices[d])


# # Question 4: implement three trading strategies for year 2 (for each d using the ”best” values for W from year 1 that you have computed)

# In[16]:


strategies = ["Buy and Hold", "Weekly Trading", "Rebalance"]
initial_cash = 10000  # Initial cash for the portfolio

for d in [1, 2, 3]:
    best_W_d = 2
    
    if best_W_d is not None:
        print(f"Trading Strategy for Degree {d}:")

        # Initialize the portfolio with cash
        cash = initial_cash
        assets = 0
        portfolio_value = [initial_cash]

        for i in range(len(predicted_labels_year2)):
            label = predicted_labels_year2[i]
            adj_close = year2_data.loc[year2_data['Week_Number'] == best_W_d + i + 1, 'Adj Close'].values[0]

            if strategies[0] == "Buy and Hold":
                if label == "green":
                    assets += cash / adj_close
                    cash = 0

            elif strategies[1] == "Weekly Trading":
                if label == "green":
                    assets += cash / adj_close
                    cash = 0
                else:
                    cash += assets * adj_close
                    assets = 0

            elif strategies[2] == "Rebalance":
                if label == "green":
                    assets += cash / adj_close
                    cash = 0
                else:
                    cash += assets * adj_close
                    assets = 0

            # Calculate portfolio value
            portfolio_value.append(cash + assets * adj_close)

        print(f"Final Portfolio Value: ${portfolio_value[-1]:.2f}")
    else:
        print(f"No valid best W found for Degree {d}. Skipping.")




# In[ ]:




