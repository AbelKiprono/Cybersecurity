import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler

# Load CICIDS2017 dataset (Replace with your actual file path)
df = pd.read_csv("CICIDS2017.csv")

# Display basic info about the dataset
print("Dataset Shape:", df.shape)
print("Columns:", df.columns)
print(df.head())

# Step 1: Handling Missing Values
df = df.dropna()  # Remove missing values

# Step 2: Convert Categorical Features to Numerical
categorical_cols = ['Protocol', 'Label']  # Example categorical features in CICIDS2017
label_encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

# Step 3: Feature Selection (Key Network Traffic Features)
selected_features = [
    'Flow Duration', 'Total Fwd Packets', 'Total Backward Packets',
    'Total Length of Fwd Packets', 'Total Length of Bwd Packets',
    'Flow Bytes/s', 'Flow Packets/s', 'Fwd Packet Length Mean',
    'Bwd Packet Length Mean', 'Packet Length Mean', 'Protocol', 'Label'
]

df_selected = df[selected_features]

# Step 4: Normalization (Scaling the Features)
scaler = StandardScaler()
df_scaled = scaler.fit_transform(df_selected.drop(columns=['Label']))  # Exclude label

# Convert back to DataFrame
df_processed = pd.DataFrame(df_scaled, columns=df_selected.drop(columns=['Label']).columns)

# Add the label column back (for later anomaly detection)
df_processed['Label'] = df_selected['Label']

# Save Processed Data
df_processed.to_csv("CICIDS2017_processed.csv", index=False)
print("Data Preprocessing Complete. Saved as 'CICIDS2017_processed.csv'")
