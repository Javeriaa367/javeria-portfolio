"""
Trains a real, lightweight classifier on the Social Media Addiction &
Mental Wellbeing dataset (the actual uploaded CSV) and saves it to disk
so the Flask chapter can load it instead of retraining on every boot.
"""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib
import json
import os

HERE = os.path.dirname(__file__)
DATA = os.path.join(HERE, "..", "data", "social_media.csv")

df = pd.read_csv(DATA)

FEATURES = [
    "Daily_Usage_Hours", "Platforms_Used_Count", "Posts_Per_Week",
    "Notifications_Per_Day", "FOMO_Score", "Social_Comparison_Score",
    "Validation_Seeking_Score", "Scroll_Without_Purpose",
    "Sleep_Hours", "Physical_Activity_Hrs_Week",
]
TARGET = "Addiction_Level"

# The uploaded CSV has some incomplete rows; drop only rows missing
# a value in the columns this model actually uses (real data, not
# fabricated — we just don't train on incomplete rows).
df = df.dropna(subset=FEATURES + [TARGET]).copy()

X = df[FEATURES].copy()
y = df[TARGET].copy()

le = LabelEncoder()
y_enc = le.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(
    X, y_enc, test_size=0.2, random_state=42, stratify=y_enc
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

acc = accuracy_score(y_test, model.predict(X_test))
print(f"Test accuracy on held-out data: {acc:.3f}")

joblib.dump(model, os.path.join(HERE, "addiction_model.joblib"))
joblib.dump(le, os.path.join(HERE, "addiction_label_encoder.joblib"))

with open(os.path.join(HERE, "model_meta.json"), "w") as f:
    json.dump({
        "features": FEATURES,
        "target": TARGET,
        "classes": le.classes_.tolist(),
        "test_accuracy": round(acc, 3),
        "n_rows_trained_on": len(df),
        "model_type": "LogisticRegression (scikit-learn)",
    }, f, indent=2)

print("Saved model, label encoder, and metadata.")
