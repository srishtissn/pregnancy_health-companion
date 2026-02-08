# model/train_model.py  (scikit-learn version)
"""
Train RandomForest classifier and save pipeline.
Expects CSV: data/Maternal Health Risk Data Set.csv
Saves: model/saved_model/pregnancy_model.joblib
"""
import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from joblib import dump

DATA_PATH = os.path.join("data", "Maternal Health Risk Data Set.csv")
SAVE_DIR = os.path.join("model", "saved_model")
os.makedirs(SAVE_DIR, exist_ok=True)

def clean_and_prepare(df):
    expected = ["Age", "SystolicBP", "DiastolicBP", "BS", "BodyTemp", "HeartRate", "RiskLevel"]
    missing = [c for c in expected if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns in CSV: {missing}. Available: {list(df.columns)}")
    df["RiskLevel"] = df["RiskLevel"].astype(str).str.strip().str.lower()
    mapping = {"low risk": 0, "mid risk": 1, "midrisk": 1, "medium risk": 1, "high risk": 2}
    df["RiskLevel_num"] = df["RiskLevel"].map(mapping)
    if df["RiskLevel_num"].isnull().any():
        unknown = df[df["RiskLevel_num"].isnull()]["RiskLevel"].unique()
        raise ValueError(f"Found unknown RiskLevel labels: {unknown}. Please fix or extend mapping.")
    numeric_cols = ["Age", "SystolicBP", "DiastolicBP", "BS", "BodyTemp", "HeartRate"]
    for c in numeric_cols:
        df[c] = pd.to_numeric(df[c], errors="coerce")
        if df[c].isnull().any():
            df[c].fillna(df[c].median(), inplace=True)
    X = df[numeric_cols]
    y = df["RiskLevel_num"].astype(int)
    return X, y

def main():
    print("Loading CSV:", DATA_PATH)
    df = pd.read_csv(DATA_PATH)
    X, y = clean_and_prepare(df)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.18, random_state=42, stratify=y)

    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("rf", RandomForestClassifier(n_estimators=150, random_state=42, n_jobs=-1))
    ])

    print("Training model...")
    pipeline.fit(X_train, y_train)
    acc = pipeline.score(X_test, y_test)
    print(f"Validation accuracy: {acc:.4f}")

    model_file = os.path.join(SAVE_DIR, "pregnancy_model.joblib")
    dump({"pipeline": pipeline, "feature_order": list(X.columns), "label_map": {0:"Low Risk", 1:"Medium Risk", 2:"High Risk"}}, model_file)
    print(f"Saved model and metadata to: {model_file}")

if __name__ == "__main__":
    main()
