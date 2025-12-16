import pandas as pd

# Load the dataset
data = pd.read_csv('CICIDS2017.csv')

# Display the first few rows of the dataset
print(data.head())

# Handle missing values
data = data.dropna()

# Display the dataset summary
print(data.describe())
