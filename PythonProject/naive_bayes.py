from sklearn import datasets
from sklearn.metrics import confusion_matrix, accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

# Load the Iris dataset
iris = datasets.load_iris()
X = iris.data       # Feature matrix
Y = iris.target     # Target labels

# Split into training and test sets (2/3 train, 1/3 test)
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=1/3)

# Train a Gaussian Naive Bayes classifier
model = GaussianNB()
model.fit(X_train, Y_train)

# Make predictions
model_predictions = model.predict(X_test)

# Display predictions vs actual labels
print("\n", model_predictions)
print("\n", Y_test)

# Calculate accuracy
accuracyScore = accuracy_score(Y_test, model_predictions)
print("\naccuracyScore is", accuracyScore)

# Display confusion matrix
cm = confusion_matrix(Y_test, model_predictions)
print("\nconfusion matrix", cm)
