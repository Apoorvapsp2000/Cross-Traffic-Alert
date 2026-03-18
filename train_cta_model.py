import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# -----------------------------
# Load dataset (must include: distance, velocity, angle, alert)
# -----------------------------
df = pd.read_csv("cta_data.csv")

# Features and target
X = df[["distance", "velocity", "angle"]]
y = df["alert"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Random Forest model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save trained model
joblib.dump(model, "cta_model.pkl")
print("✅ Model trained and saved as cta_model.pkl")
