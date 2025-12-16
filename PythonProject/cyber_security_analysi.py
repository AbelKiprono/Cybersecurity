import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.cluster import KMeans, DBSCAN
from sklearn.decomposition import PCA
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor

# Step 1: Load the Dataset
df = pd.read_csv("/home/signal/PycharmProjects/PythonProject/sample_data.csv")
print("Dataset Shape:", df.shape)
print("Columns:", df.columns)
print(df.head())

# Step 2: Data Cleaning
df = df.dropna()

# Step 3: Encode Categorical Features
categorical_cols = ['Protocol', 'Label']
label_encoders = {}
for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

# Step 4: Select and Scale Features
selected_features = [
    'Flow Duration', 'Total Fwd Packets', 'Total Backward Packets',
    'Total Length of Fwd Packets', 'Total Length of Bwd Packets',
    'Flow Bytes/s', 'Flow Packets/s', 'Fwd Packet Length Mean',
    'Bwd Packet Length Mean', 'Packet Length Mean', 'Protocol', 'Label'
]
df_selected = df[selected_features]

scaler = StandardScaler()
df_scaled = scaler.fit_transform(df_selected.drop(columns=['Label']))

df_processed = pd.DataFrame(df_scaled, columns=df_selected.drop(columns=['Label']).columns)
df_processed['Label'] = df_selected['Label']

df_processed.to_csv("CICIDS2017_processed.csv", index=False)
print("Data Preprocessing Complete. Saved as 'CICIDS2017_processed.csv'")

# Step 5: Clustering
df = pd.read_csv("CICIDS2017_processed.csv")
X = df.drop(columns=['Label'])

kmeans = KMeans(n_clusters=3, random_state=42)
df['KMeans_Cluster'] = kmeans.fit_predict(X)

dbscan = DBSCAN(eps=2, min_samples=5)
df['DBSCAN_Cluster'] = dbscan.fit_predict(X)

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)
df['PCA1'] = X_pca[:, 0]
df['PCA2'] = X_pca[:, 1]

plt.figure(figsize=(10, 5))
sns.scatterplot(x=df['PCA1'], y=df['PCA2'], hue=df['KMeans_Cluster'], palette='viridis')
plt.title("K-Means Clustering Results (PCA Reduced)")
plt.xlabel("PCA1")
plt.ylabel("PCA2")
plt.legend(title="Cluster")
plt.show()

plt.figure(figsize=(10, 5))
sns.scatterplot(x=df['PCA1'], y=df['PCA2'], hue=df['DBSCAN_Cluster'], palette='coolwarm')
plt.title("DBSCAN Clustering Results (PCA Reduced)")
plt.xlabel("PCA1")
plt.ylabel("PCA2")
plt.legend(title="Cluster")
plt.show()

df.to_csv("CICIDS2017_clustered.csv", index=False)
print("Clustering complete. Results saved to 'CICIDS2017_clustered.csv'.")

# Step 6: Anomaly Detection
df = pd.read_csv("CICIDS2017_clustered.csv")
X = df.drop(columns=['Label', 'KMeans_Cluster', 'DBSCAN_Cluster'])

iso_forest = IsolationForest(n_estimators=100, contamination=0.05, random_state=42)
df['IsolationForest_Anomaly'] = iso_forest.fit_predict(X)

lof = LocalOutlierFactor(n_neighbors=20, contamination=0.05)
df['LOF_Anomaly'] = lof.fit_predict(X)

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)
df['PCA1'] = X_pca[:, 0]
df['PCA2'] = X_pca[:, 1]

plt.figure(figsize=(10, 5))
sns.scatterplot(x=df['PCA1'], y=df['PCA2'], hue=df['IsolationForest_Anomaly'], palette='coolwarm')
plt.title("Anomaly Detection using Isolation Forest (PCA Reduced)")
plt.xlabel("PCA1")
plt.ylabel("PCA2")
plt.legend(title="Anomaly (-1: Anomalous, 1: Normal)")
plt.show()

plt.figure(figsize=(10, 5))
sns.scatterplot(x=df['PCA1'], y=df['PCA2'], hue=df['LOF_Anomaly'], palette='viridis')
plt.title("Anomaly Detection using LOF (PCA Reduced)")
plt.xlabel("PCA1")
plt.ylabel("PCA2")
plt.legend(title="Anomaly (-1: Anomalous, 1: Normal)")
plt.show()

df.to_csv("CICIDS2017_anomalies.csv", index=False)
print("Anomaly detection complete. Results saved to 'CICIDS2017_anomalies.csv'.")

# Step 7: Visualization
df = pd.read_csv("CICIDS2017_anomalies.csv")

plt.figure(figsize=(8, 5))
sns.countplot(x=df['IsolationForest_Anomaly'], palette="coolwarm")
plt.title("Distribution of Normal vs. Anomalous Traffic (Isolation Forest)")
plt.xlabel("Anomaly Label (-1: Anomalous, 1: Normal)")
plt.ylabel("Count")
plt.show()

plt.figure(figsize=(8, 5))
sns.countplot(x=df['LOF_Anomaly'], palette="viridis")
plt.title("Distribution of Normal vs. Anomalous Traffic (LOF)")
plt.xlabel("Anomaly Label (-1: Anomalous, 1: Normal)")
plt.ylabel("Count")
plt.show()

plt.figure(figsize=(10, 5))
sns.scatterplot(x=df['PCA1'], y=df['PCA2'], hue=df['KMeans_Cluster'], palette="tab10")
plt.title("K-Means Clustering Results (PCA Reduced)")
plt.xlabel("PCA1")
plt.ylabel("PCA2")
plt.legend(title="Cluster")
plt.show()

plt.figure(figsize=(10, 5))
sns.scatterplot(x=df['PCA1'], y=df['PCA2'], hue=df['DBSCAN_Cluster'], palette="coolwarm")
plt.title("DBSCAN Clustering Results (PCA Reduced)")
plt.xlabel("PCA1")
plt.ylabel("PCA2")
plt.legend(title="Cluster")
plt.show()

plt.figure(figsize=(12, 8))
sns.heatmap(df.corr(), cmap="coolwarm", annot=False)
plt.title("Feature Correlation Heatmap")
plt.show()

if 'Label' in df.columns:
    plt.figure(figsize=(10, 5))
    sns.countplot(y=df['Label'], order=df['Label'].value_counts().index, palette="viridis")
    plt.title("Frequency of Different Attack Types")
    plt.xlabel("Count")
    plt.ylabel("Attack Type")
    plt.show()

print("Visualization complete.")
