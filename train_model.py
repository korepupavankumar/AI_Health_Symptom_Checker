# MedAssist AI
# Model Training Module

import pandas as pd
import pickle

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

print("Loading dataset...")

medical_data = pd.read_csv(
    "Training.csv"
)

X = medical_data.drop(
    "prognosis",
    axis=1
)

y = medical_data["prognosis"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

health_model = RandomForestClassifier(
    n_estimators=150,
    random_state=42
)

print("Training model...")

health_model.fit(
    X_train,
    y_train
)

predictions = health_model.predict(
    X_test
)

accuracy = accuracy_score(
    y_test,
    predictions
)

print("Accuracy:", accuracy)

pickle.dump(
    health_model,
    open("model.pkl", "wb")
)

print("Model saved.")