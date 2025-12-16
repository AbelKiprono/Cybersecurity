import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.decomposition import PCA

# Load the clustered dataset
df = pd.read_csv("CICIDS2017_clustered.csv")

# Separate features for anomaly detection
X = df.drop(columns=['Label', 'KMeans_Cluster', 'DBSCAN_Cluster'])  # Drop non-numeric columns

# Step 1: Apply Isolation Forest
iso_forest = IsolationForest(n_estimators=100, contamination=0.05, random_state=42)  # Adjust contamination level
df['IsolationForest_Anomaly'] = iso_forest.fit_predict(X)

# Step 2: Apply Local Outlier Factor (LOF)
lof = LocalOutlierFactor(n_neighbors=20, contamination=0.05)  # Adjust contamination level
df['LOF_Anomaly'] = lof.fit_predict(X)

# Step 3: Reduce Dimensions for Visualization using PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)
df['PCA1'] = X_pca[:, 0]
df['PCA2'] = X_pca[:, 1]

# Step 4: Visualize Isolation Forest Results
plt.figure(figsize=(10, 5))
sns.scatterplot(x=df['PCA1'], y=df['PCA2'], hue=df['IsolationForest_Anomaly'], palette='coolwarm')
plt.title("Anomaly Detection using Isolation Forest (PCA Reduced)")
plt.xlabel("PCA1")
plt.ylabel("PCA2")
plt.legend(title="Anomaly (-1: Anomalous, 1: Normal)")
plt.show()

# Step 5: Visualize LOF Results
plt.figure(figsize=(10, 5))
sns.scatterplot(x=df['PCA1'], y=df['PCA2'], hue=df['LOF_Anomaly'], palette='viridis')
plt.title("Anomaly Detection using LOF (PCA Reduced)")
plt.xlabel("PCA1")
plt.ylabel("PCA2")
plt.legend(title="Anomaly (-1: Anomalous, 1: Normal)")
plt.show()

# Step 6: Save Anomaly Detection Results
df.to_csv("CICIDS2017_anomalies.csv", index=False)
print("Anomaly detection complete. Results saved to 'CICIDS2017_anomalies.csv'.")
