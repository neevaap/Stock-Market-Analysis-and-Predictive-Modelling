#!/usr/bin/env python
# coding: utf-8

# # for CHDRF

# #1. take k = 3 and use k-means sklearn library routing for kmeans (random initialization and use the defaults). Take k = 1, 2, . . . 7, 8 and compute the distortion vs. k. Use the”knee” method to find out the best k.

# In[1]:


import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Load data from CSV files
year1_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Asgg12/chdrf_weekly_return_volatility_2021.csv')
year2_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Asgg12/chdrf_weekly_return_volatilty_2022.csv')

# Selecting relevant columns for clustering (mean_return and volatility)
year1_features = year1_data[['mean_return', 'volatility']]
year2_features = year2_data[['mean_return', 'volatility']]

# Concatenating both year1 and year2 data
combined_data = pd.concat([year1_features, year2_features], axis=0)

# Initializing variables
distortions = []

# Computing distortions for different values of k (from 1 to 8)
for k in range(1, 9):
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(combined_data)
    distortions.append(kmeans.inertia_)

# Plotting distortion vs. k
plt.figure(figsize=(8, 6))
plt.plot(range(1, 9), distortions, marker='o')
plt.xlabel('Number of clusters (k)')
plt.ylabel('Distortion')
plt.title('Distortion vs. Number of Clusters')
plt.show()



# #2. for this optimal k, examine your clusters and for each cluster compute the percentage of ”green” and ”red” weeks in that cluster.

# In[12]:


# Concatenate the Year 1 and Year 2 data
combined_data = pd.concat([year1_data[['mean_return', 'volatility']], year2_data[['mean_return', 'volatility']]], axis=0)

# Initialize KMeans with 4 clusters and fit the combined data
kmeans_optimal = KMeans(n_clusters=4, random_state=0)
combined_data['cluster'] = kmeans_optimal.fit_predict(combined_data)

# Merge the cluster labels back to the individual year data
year1_data['cluster'] = combined_data.iloc[:len(year1_data), -1].values
year2_data['cluster'] = combined_data.iloc[len(year1_data):, -1].values

# Calculate the percentage of 'green' (positive mean_return) and 'red' (negative mean_return) weeks per cluster
cluster_summary_year1 = year1_data.groupby('cluster')['mean_return'].agg(['mean', 'count'])
cluster_summary_year1['green_weeks'] = year1_data[year1_data['mean_return'] > 0].groupby('cluster')['mean_return'].count()
cluster_summary_year1['red_weeks'] = year1_data[year1_data['mean_return'] < 0].groupby('cluster')['mean_return'].count()
cluster_summary_year1['percent_green'] = (cluster_summary_year1['green_weeks'] / cluster_summary_year1['count']) * 100
cluster_summary_year1['percent_red'] = (cluster_summary_year1['red_weeks'] / cluster_summary_year1['count']) * 100

cluster_summary_year2 = year2_data.groupby('cluster')['mean_return'].agg(['mean', 'count'])
cluster_summary_year2['green_weeks'] = year2_data[year2_data['mean_return'] > 0].groupby('cluster')['mean_return'].count()
cluster_summary_year2['red_weeks'] = year2_data[year2_data['mean_return'] < 0].groupby('cluster')['mean_return'].count()
cluster_summary_year2['percent_green'] = (cluster_summary_year2['green_weeks'] / cluster_summary_year2['count']) * 100
cluster_summary_year2['percent_red'] = (cluster_summary_year2['red_weeks'] / cluster_summary_year2['count']) * 100

# Display the summaries for both years
print("Cluster Summary - Year 1:")
print(cluster_summary_year1)

print("\nCluster Summary - Year 2:")
print(cluster_summary_year2)


# #3. does your k-means clustering find any ”pure” clusters (percent of red or green weeks in a cluster is more than, say, 90% of all weeks in that cluster)?

# In[13]:


# Function to find clusters with a high percentage of 'green' or 'red' weeks
def find_pure_clusters(summary_df, label):
    pure_clusters = summary_df[(summary_df[f'percent_{label}'] > 90)]
    return pure_clusters.index.tolist()

# Finding 'pure' clusters in Year 1 and Year 2 for 'green' and 'red' weeks
pure_green_clusters_year1 = find_pure_clusters(cluster_summary_year1, 'green')
pure_red_clusters_year1 = find_pure_clusters(cluster_summary_year1, 'red')

pure_green_clusters_year2 = find_pure_clusters(cluster_summary_year2, 'green')
pure_red_clusters_year2 = find_pure_clusters(cluster_summary_year2, 'red')

# Displaying the identified 'pure' clusters
print("Pure Green Clusters - Year 1:", pure_green_clusters_year1)
print("Pure Red Clusters - Year 1:", pure_red_clusters_year1)
print("Pure Green Clusters - Year 2:", pure_green_clusters_year2)
print("Pure Red Clusters - Year 2:", pure_red_clusters_year2)


# # for SPY

# #1. take k = 3 and use k-means sklearn library routing for kmeans (random initialization and use the defaults). Take k = 1, 2, . . . 7, 8 and compute the distortion vs. k. Use the”knee” method to find out the best k.

# In[14]:


import pandas as pd
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Load data from CSV files
year1_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Asgg12/spy_weeky_return_volatility_2021.csv')
year2_data = pd.read_csv('/Users/shivaniparab/Downloads/Shivani_Parab_Asgg12/spy_weeky_return_volatility_2022.csv')

# Selecting relevant columns for clustering (mean_return and volatility)
year1_features = year1_data[['mean_return', 'volatility']]
year2_features = year2_data[['mean_return', 'volatility']]

# Concatenating both year1 and year2 data
combined_data = pd.concat([year1_features, year2_features], axis=0)

# Initializing variables
distortions = []

# Computing distortions for different values of k (from 1 to 8)
for k in range(1, 9):
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(combined_data)
    distortions.append(kmeans.inertia_)

# Plotting distortion vs. k
plt.figure(figsize=(8, 6))
plt.plot(range(1, 9), distortions, marker='o')
plt.xlabel('Number of clusters (k)')
plt.ylabel('Distortion')
plt.title('Distortion vs. Number of Clusters')
plt.show()



# #2. for this optimal k, examine your clusters and for each cluster compute the percentage of ”green” and ”red” weeks in that cluster.

# In[15]:


# Concatenate the Year 1 and Year 2 data
combined_data = pd.concat([year1_data[['mean_return', 'volatility']], year2_data[['mean_return', 'volatility']]], axis=0)

# Initialize KMeans with 4 clusters and fit the combined data
kmeans_optimal = KMeans(n_clusters=4, random_state=0)
combined_data['cluster'] = kmeans_optimal.fit_predict(combined_data)

# Merge the cluster labels back to the individual year data
year1_data['cluster'] = combined_data.iloc[:len(year1_data), -1].values
year2_data['cluster'] = combined_data.iloc[len(year1_data):, -1].values

# Calculate the percentage of 'green' (positive mean_return) and 'red' (negative mean_return) weeks per cluster
cluster_summary_year1 = year1_data.groupby('cluster')['mean_return'].agg(['mean', 'count'])
cluster_summary_year1['green_weeks'] = year1_data[year1_data['mean_return'] > 0].groupby('cluster')['mean_return'].count()
cluster_summary_year1['red_weeks'] = year1_data[year1_data['mean_return'] < 0].groupby('cluster')['mean_return'].count()
cluster_summary_year1['percent_green'] = (cluster_summary_year1['green_weeks'] / cluster_summary_year1['count']) * 100
cluster_summary_year1['percent_red'] = (cluster_summary_year1['red_weeks'] / cluster_summary_year1['count']) * 100

cluster_summary_year2 = year2_data.groupby('cluster')['mean_return'].agg(['mean', 'count'])
cluster_summary_year2['green_weeks'] = year2_data[year2_data['mean_return'] > 0].groupby('cluster')['mean_return'].count()
cluster_summary_year2['red_weeks'] = year2_data[year2_data['mean_return'] < 0].groupby('cluster')['mean_return'].count()
cluster_summary_year2['percent_green'] = (cluster_summary_year2['green_weeks'] / cluster_summary_year2['count']) * 100
cluster_summary_year2['percent_red'] = (cluster_summary_year2['red_weeks'] / cluster_summary_year2['count']) * 100

# Display the summaries for both years
print("Cluster Summary - Year 1:")
print(cluster_summary_year1)

print("\nCluster Summary - Year 2:")
print(cluster_summary_year2)


# #3. does your k-means clustering find any ”pure” clusters (percent of red or green weeks in a cluster is more than, say, 90% of all weeks in that cluster)?

# In[16]:


# Function to find clusters with a high percentage of 'green' or 'red' weeks
def find_pure_clusters(summary_df, label):
    pure_clusters = summary_df[(summary_df[f'percent_{label}'] > 90)]
    return pure_clusters.index.tolist()

# Finding 'pure' clusters in Year 1 and Year 2 for 'green' and 'red' weeks
pure_green_clusters_year1 = find_pure_clusters(cluster_summary_year1, 'green')
pure_red_clusters_year1 = find_pure_clusters(cluster_summary_year1, 'red')

pure_green_clusters_year2 = find_pure_clusters(cluster_summary_year2, 'green')
pure_red_clusters_year2 = find_pure_clusters(cluster_summary_year2, 'red')

# Displaying the identified 'pure' clusters
print("Pure Green Clusters - Year 1:", pure_green_clusters_year1)
print("Pure Red Clusters - Year 1:", pure_red_clusters_year1)
print("Pure Green Clusters - Year 2:", pure_green_clusters_year2)
print("Pure Red Clusters - Year 2:", pure_red_clusters_year2)


# In[ ]:




