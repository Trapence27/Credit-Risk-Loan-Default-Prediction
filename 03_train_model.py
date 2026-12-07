import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# 1. Load data
df = pd.read_csv("credit_risk_dataset.csv")

# 2. Remove impossible outliers
df = df[df["person_age"] <= 100].copy()
df = df[
    (df["person_emp_length"] <= 60) | (df["person_emp_length"].isnull())
].copy()

# 3. Impute missing values
df["person_emp_length"] = df["person_emp_length"].fillna(
    df["person_emp_length"].median()
)
df["loan_int_rate"] = df.groupby("loan_grade")["loan_int_rate"].transform(
    lambda x: x.fillna(x.median())
)

print("Cleaned dataset shape:", df.shape)
print("Remaining missing values:", df.isnull().sum().sum())

# 4. Prepare features (One-Hot Encoding for categoricals)
X = pd.get_dummies(df.drop("loan_status", axis=1), drop_first=True)
y = df["loan_status"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 5. Model 1: Logistic Regression (scaled features)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

log_model = LogisticRegression(max_iter=1000, random_state=42)
log_model.fit(X_train_scaled, y_train)
log_probs = log_model.predict_proba(X_test_scaled)[:, 1]
log_preds = log_model.predict(X_test_scaled)

print("\n=== LOGISTIC REGRESSION ===")
print(f"ROC-AUC Score: {roc_auc_score(y_test, log_probs):.4f}")
print(classification_report(y_test, log_preds))

# 6. Model 2: Random Forest
rf_model = RandomForestClassifier(
    n_estimators=200, random_state=42, n_jobs=-1
)
rf_model.fit(X_train, y_train)
rf_probs = rf_model.predict_proba(X_test)[:, 1]
rf_preds = rf_model.predict(X_test)

print("\n=== RANDOM FOREST ===")
print(f"ROC-AUC Score: {roc_auc_score(y_test, rf_probs):.4f}")
print(classification_report(y_test, rf_preds))

# 7. Top Risk Drivers (Feature Importance)
importances = pd.Series(
    rf_model.feature_importances_, index=X.columns
).sort_values(ascending=False)
print("\n=== TOP 10 RISK DRIVERS ===")
print(importances.head(10).round(4))

# 8. Score full dataset & export for Power BI / Tableau
df["default_probability"] = rf_model.predict_proba(X)[:, 1].round(4)
df["risk_tier"] = pd.cut(
    df["default_probability"],
    bins=[-0.01, 0.20, 0.50, 1.0],
    labels=["Low Risk", "Medium Risk", "High Risk"],
)

df.to_csv("credit_risk_scored.csv", index=False)
print("\nExported 'credit_risk_scored.csv' successfully!")
print(df["risk_tier"].value_counts())
print("Confusion Matrix:")
print(confusion_matrix(y_test, rf_preds))

# 9. Export test-set predictions for Power BI

test_predictions = df.loc[X_test.index].copy()

# Actual outcome
test_predictions["actual_loan_status"] = y_test

# Random Forest predicted probability of default
test_predictions["default_probability"] = rf_probs.round(4)

# Predicted default class
test_predictions["predicted_loan_status"] = rf_preds

# Assign risk tiers based on predicted probability
test_predictions["risk_tier"] = pd.cut(
    test_predictions["default_probability"],
    bins=[-0.01, 0.20, 0.50, 1.0],
    labels=["Low Risk", "Medium Risk", "High Risk"]
)

# Export test predictions
test_predictions.to_csv(
    "credit_risk_test_predictions.csv",
    index=False
)

print("\nExported 'credit_risk_test_predictions.csv' successfully!")
print("\nTest-set risk tier counts:")
print(test_predictions["risk_tier"].value_counts())
