import pandas as pd  

# Specify the file path
file_path = "/home/signal/Videos/cic-collection.parquet"

# Define important columns (Modify based on your dataset)
columns_to_load = ["Flow Duration", "Total Fwd Packets", "Total Backward Packets", "Label"]

# Read only these columns and take a random sample to avoid memory crash
df_sample = pd.read_parquet(file_path, columns=columns_to_load, engine="pyarrow").sample(n=5000, random_state=42)

# Save the sample to CSV
df_sample.to_csv("sample_data.csv", index=False)

print("✅ Sample data saved as 'sample_data.csv'!")
