import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import joblib
import os

# -----------------------------
# 1. Load dataset
# -----------------------------
data = pd.read_csv("data/advertising.csv")

print("Dataset Preview:")
print(data.head())

print("\nDataset Shape:", data.shape)

# -----------------------------
# 2. Split features (X) and target (y)
# -----------------------------
X = data[["TV", "Radio", "Newspaper"]]
y = data["Sales"]

# -----------------------------
# 3. Split into training and testing data
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining samples:", X_train.shape[0])
print("Testing samples:", X_test.shape[0])

# -----------------------------
# 4. Create model
# -----------------------------
model = LinearRegression()

# -----------------------------
# 5. Train model
# -----------------------------
model.fit(X_train, y_train)

# -----------------------------
# 6. Test model
# -----------------------------
accuracy = model.score(X_test, y_test)
print("\nModel Accuracy (R² Score):", accuracy)

# -----------------------------
# 7. Make prediction example
# -----------------------------
sample_input = [[200, 40, 50]]  # TV, Radio, Newspaper
prediction = model.predict(sample_input)

print("\nSample Prediction:")
print("Predicted Sales:", prediction[0])

# -----------------------------
# 8. Save model
# -----------------------------
os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/sales_model.pkl")

print("\nModel saved successfully in models/sales_model.pkl")