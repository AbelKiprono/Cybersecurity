import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans, DBSCAN
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
input()
# Load the preprocessed dataset
df = pd.read_csv("CICIDS2017_processed.csv")

# Separate features and labels
X = df.drop(columns=['Label'])  # Features for clustering

# Step 1: Apply K-Means Clustering
kmeans = KMeans(n_clusters=3, random_state=42)  # Adjust the number of clusters as needed
df['KMeans_Cluster'] = kmeans.fit_predict(X)

# Step 2: Apply DBSCAN Clustering
dbscan = DBSCAN(eps=2, min_samples=5)  # Tune parameters based on data distribution
df['DBSCAN_Cluster'] = dbscan.fit_predict(X)

# Step 3: Reduce Dimensions for Visualization using PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)
df['PCA1'] = X_pca[:, 0]
df['PCA2'] = X_pca[:, 1]

# Step 4: Visualize K-Means Clustering
plt.figure(figsize=(10, 5))
sns.scatterplot(x=df['PCA1'], y=df['PCA2'], hue=df['KMeans_Cluster'], palette='viridis')
plt.title("K-Means Clustering Results (PCA Reduced)")
plt.xlabel("PCA1")
plt.ylabel("PCA2")
plt.legend(title="Cluster")
plt.show()

# Step 5: Visualize DBSCAN Clustering
plt.figure(figsize=(10, 5))
sns.scatterplot(x=df['PCA1'], y=df['PCA2'], hue=df['DBSCAN_Cluster'], palette='coolwarm')
plt.title("DBSCAN Clustering Results (PCA Reduced)")
plt.xlabel("PCA1")
plt.ylabel("PCA2")
plt.legend(title="Cluster")
plt.show()

# Step 6: Save the results
df.to_csv("CICIDS2017_clustered.csv", index=False)
print("Clustering complete. Results saved to 'CICIDS2017_clustered.csv'.")
