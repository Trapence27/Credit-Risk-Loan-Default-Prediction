import pandas as pd
# Load dataset 
df=pd.read_csv('credit_risk_dataset.csv')
# Basic shape and first few rows of the dataset
print("Shape(rows, columns):", df.shape)
print("\nFirst 5 rows:")
print(df.head())

# Data types and missing values
print("\nData types and missing values:")
print(df.dtypes)
print("\nMissing values:")
print(df.isnull().sum())  

# Default rate (loan_status)
print("\nloan status counts")
print(df['loan_status'].value_counts(dropna=False))
print("\nLoan status proportions:")
print(df['loan_status'].value_counts(normalize=True))