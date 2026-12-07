import pandas as pd

df = pd.read_csv("credit_risk_dataset.csv")

# 1. Summary statistics to spot impossible outliers
print("--- NUMERICAL SUMMARY ---")
print(df.describe())

# 2. Check categorical distributions
print("\n--- HOME OWNERSHIP ---")
print(df["person_home_ownership"].value_counts())

print("\n--- LOAN INTENT ---")
print(df["loan_intent"].value_counts())

print("\n--- LOAN GRADE ---")
print(df["loan_grade"].value_counts().sort_index())

# 3. Default rate by Loan Grade and Prior Default (Risk Business Insights)
print("\n--- DEFAULT RATE BY LOAN GRADE ---")
print(df.groupby("loan_grade")["loan_status"].mean().round(3))

print("\n--- DEFAULT RATE BY PRIOR DEFAULT ON FILE ---")
print(df.groupby("cb_person_default_on_file")["loan_status"].mean().round(3))