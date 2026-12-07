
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
