from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import joblib

# Step 1 - Load and explore the dataset
iris = load_iris()

X = iris.data
y = iris.target

print("Number of samples:", X.shape[0])
print("Number of features:", X.shape[1])
print("Feature names:", iris.feature_names)
print("Class names:", iris.target_names)

# Step 2 - Split the dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

print("\nTraining samples:", len(X_train))
print("Test samples:", len(X_test))

# Step 3 - Train the model
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# Step 4 - Make predictions
y_pred = model.predict(X_test)

print("\nActual values:", y_test[:10])
print("Predicted values:", y_pred[:10])

# Step 5 - Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

print("\nTest Accuracy:", accuracy)
print("Confusion Matrix:")
print(cm)

print("Correct predictions:", sum(y_test == y_pred))
print("Incorrect predictions:", sum(y_test != y_pred))

# Step 6 - Save the model
joblib.dump(model, "model.joblib")
print("\nModel saved as model.joblib")

# Step 7 - Load and reuse the model
loaded_model = joblib.load("model.joblib")

loaded_predictions = loaded_model.predict(X_test)
loaded_accuracy = accuracy_score(y_test, loaded_predictions)

print("\nOriginal model accuracy:", accuracy)
print("Loaded model accuracy:", loaded_accuracy)
print("Same predictions:", (y_pred == loaded_predictions).all())
