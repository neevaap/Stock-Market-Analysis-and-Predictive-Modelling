#!/usr/bin/env python
# coding: utf-8

# # For Chdrf

# In[2]:


import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn import linear_model
from sklearn.metrics import mean_squared_error

def calculate_SSE(df_subset):
    model = linear_model.LinearRegression()
    X = df_subset["index"].to_numpy().reshape(-1, 1)
    y = df_subset["Close"].to_numpy().reshape(-1, 1)
    model.fit(X, y)
    predicted = model.predict(X)
    residual = (y - predicted)
    sum_of_squares = sum((residual * residual))
    return round(sum_of_squares[0], 2)

# Process data for Year 1
df_year1 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assg8/chdrf_year1_detailed_new.csv')
df_year1['Date'] = pd.to_datetime(df_year1['Date'])
df_year1['Year'] = df_year1['Date'].dt.year
df_year1['Month'] = df_year1['Date'].dt.month

cand_days_year1 = list()

unique_years_year1 = df_year1['Year'].unique()
unique_months_year1 = df_year1['Month'].unique()

for year in unique_years_year1:
    df_year = df_year1.loc[df_year1["Year"] == year]
    for month in unique_months_year1:
        month_df = df_year.loc[df_year["Month"] == month].reset_index()
        if len(month_df) == 0:
            continue
        sum_of_squares = calculate_SSE(month_df)
        best_diff = None
        result = float('inf')
        for diff in range(1, len(month_df)):
            sse_1 = round(calculate_SSE(month_df[:diff]), 2)
            sse_2 = round(calculate_SSE(month_df[diff:]), 2)
            total = sse_1 + sse_2
            if result > total:
                best_diff = diff
                result = total
            if total < sum_of_squares:
                f_statistics = ((sum_of_squares - (total)) / 2) * ((len(month_df) - 4) / (total))
                critical_value = 0.1
                if f_statistics < critical_value:
                    cand_days_year1.append([year, month, diff + 1, f_statistics])

# Process data for Year 2
df_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assg8/chdrf_year2_detailes_new.csv')
df_year2['Date'] = pd.to_datetime(df_year2['Date'])
df_year2['Year'] = df_year2['Date'].dt.year
df_year2['Month'] = df_year2['Date'].dt.month

cand_days_year2 = list()

unique_years_year2 = df_year2['Year'].unique()
unique_months_year2 = df_year2['Month'].unique()

for year in unique_years_year2:
    df_year = df_year2.loc[df_year2["Year"] == year]
    for month in unique_months_year2:
        month_df = df_year.loc[df_year["Month"] == month].reset_index()
        if len(month_df) == 0:
            continue
        sum_of_squares = calculate_SSE(month_df)
        best_diff = None
        result = float('inf')
        for diff in range(1, len(month_df)):
            sse_1 = round(calculate_SSE(month_df[:diff]), 2)
            sse_2 = round(calculate_SSE(month_df[diff:]), 2)
            total = sse_1 + sse_2
            if result > total:
                best_diff = diff
                result = total
            if total < sum_of_squares:
                f_statistics = ((sum_of_squares - (total)) / 2) * ((len(month_df) - 4) / (total))
                critical_value = 0.1
                if f_statistics < critical_value:
                    cand_days_year2.append([year, month, diff + 1, f_statistics])





# In[3]:


# Print output for Year 1
print("Trend Changes for Year 1:")
price_year1 = pd.DataFrame(cand_days_year1, columns=["Year", "Month", "K-Value", "p-value"])
price_year1 = price_year1.drop_duplicates(subset=["Month"], keep="last")

for year in price_year1["Year"].unique():
    print(f"Trend Change For Year {year}:\n")
    print(price_year1[price_year1["Year"] == year])

# Print output for Year 2
print("Trend Changes for Year 2:")
price_year2 = pd.DataFrame(cand_days_year2, columns=["Year", "Month", "K-Value", "p-value"])
price_year2 = price_year2.drop_duplicates(subset=["Month"], keep="last")

for year in price_year2["Year"].unique():
    print(f"Trend Change For Year {year}:\n")
    print(price_year2[price_year2["Year"] == year])


# # for Spy

# In[4]:


import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn import linear_model
from sklearn.metrics import mean_squared_error

def calculate_SSE(df_subset):
    model = linear_model.LinearRegression()
    X = df_subset["index"].to_numpy().reshape(-1, 1)
    y = df_subset["Close"].to_numpy().reshape(-1, 1)
    model.fit(X, y)
    predicted = model.predict(X)
    residual = (y - predicted)
    sum_of_squares = sum((residual * residual))
    return round(sum_of_squares[0], 2)

# Process data for Year 1
df_year1 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assg8/spy_year1_detailed_new.csv')
df_year1['Date'] = pd.to_datetime(df_year1['Date'])
df_year1['Year'] = df_year1['Date'].dt.year
df_year1['Month'] = df_year1['Date'].dt.month

cand_days_year1 = list()

unique_years_year1 = df_year1['Year'].unique()
unique_months_year1 = df_year1['Month'].unique()

for year in unique_years_year1:
    df_year = df_year1.loc[df_year1["Year"] == year]
    for month in unique_months_year1:
        month_df = df_year.loc[df_year["Month"] == month].reset_index()
        if len(month_df) == 0:
            continue
        sum_of_squares = calculate_SSE(month_df)
        best_diff = None
        result = float('inf')
        for diff in range(1, len(month_df)):
            sse_1 = round(calculate_SSE(month_df[:diff]), 2)
            sse_2 = round(calculate_SSE(month_df[diff:]), 2)
            total = sse_1 + sse_2
            if result > total:
                best_diff = diff
                result = total
            if total < sum_of_squares:
                f_statistics = ((sum_of_squares - (total)) / 2) * ((len(month_df) - 4) / (total))
                critical_value = 0.1
                if f_statistics < critical_value:
                    cand_days_year1.append([year, month, diff + 1, f_statistics])

# Process data for Year 2
df_year2 = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Assg8/spy_year2_detailed_new.csv')
df_year2['Date'] = pd.to_datetime(df_year2['Date'])
df_year2['Year'] = df_year2['Date'].dt.year
df_year2['Month'] = df_year2['Date'].dt.month

cand_days_year2 = list()

unique_years_year2 = df_year2['Year'].unique()
unique_months_year2 = df_year2['Month'].unique()

for year in unique_years_year2:
    df_year = df_year2.loc[df_year2["Year"] == year]
    for month in unique_months_year2:
        month_df = df_year.loc[df_year["Month"] == month].reset_index()
        if len(month_df) == 0:
            continue
        sum_of_squares = calculate_SSE(month_df)
        best_diff = None
        result = float('inf')
        for diff in range(1, len(month_df)):
            sse_1 = round(calculate_SSE(month_df[:diff]), 2)
            sse_2 = round(calculate_SSE(month_df[diff:]), 2)
            total = sse_1 + sse_2
            if result > total:
                best_diff = diff
                result = total
            if total < sum_of_squares:
                f_statistics = ((sum_of_squares - (total)) / 2) * ((len(month_df) - 4) / (total))
                critical_value = 0.1
                if f_statistics < critical_value:
                    cand_days_year2.append([year, month, diff + 1, f_statistics])


# In[5]:


# Print output for Year 1
print("Trend Changes for Year 1:")
price_year1 = pd.DataFrame(cand_days_year1, columns=["Year", "Month", "K-Value", "p-value"])
price_year1 = price_year1.drop_duplicates(subset=["Month"], keep="last")

for year in price_year1["Year"].unique():
    print(f"Trend Change For Year {year}:\n")
    print(price_year1[price_year1["Year"] == year])

# Print output for Year 2
print("Trend Changes for Year 2:")
price_year2 = pd.DataFrame(cand_days_year2, columns=["Year", "Month", "K-Value", "p-value"])
price_year2 = price_year2.drop_duplicates(subset=["Month"], keep="last")

for year in price_year2["Year"].unique():
    print(f"Trend Change For Year {year}:\n")
    print(price_year2[price_year2["Year"] == year])


# In[ ]:




