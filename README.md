### **Credit Risk \& Loan Default Prediction**



### &#x20;**Project Overview**



This project explores borrower credit risk and predicts whether a loan applicant is likely to default. It combines Python-based data analysis and machine learning with an interactive Power BI dashboard.



The project compares Logistic Regression and Random Forest models and evaluates their ability to identify loan defaults using a held-out test dataset.



#### &#x20;**Objectives**



* Explore borrower and loan characteristics associated with loan default.
* Clean and prepare the dataset for analysis.
* Develop and compare classification models.
* Evaluate model performance using ROC-AUC, precision, recall, F1-score, and a confusion matrix.
* Present credit-risk insights through an interactive Power BI dashboard.



#### &#x20;**Dataset**



The project uses `credit\_risk\_dataset.csv`, containing borrower information and loan characteristics.



Selected variables include:



* &#x20;person\_age
* &#x20;person\_income
* &#x20;person\_emp\_length
* &#x20;person\_home\_ownership
* &#x20;loan\_intent
* &#x20;loan\_grade
* &#x20;loan\_amnt
* &#x20;loan\_int\_rate
* &#x20;loan\_percent\_income
* &#x20;cb\_person\_cred\_hist\_length
* &#x20;cb\_person\_default\_on\_file
* &#x20;loan\_status — target variable



The target variable indicates whether a loan was classified as default.



\*\*Dataset source:\*\* 
**Dataset note:** The dataset used in this project is a publicly available credit-risk dataset. The original source and redistribution license are being verified. The raw dataset is not included in this repository.



##### &#x20;**Tools and Technologies**



* &#x20;Python
* &#x20;Pandas and NumPy
* &#x20;Scikit-learn
* &#x20;Matplotlib / Seaborn
* &#x20;Power BI
* &#x20;Excel / CSV



#### &#x20;**Project Workflow**



##### &#x20;1. Exploratory Data Analysis



Explored borrower characteristics, loan grades, loan purposes, home ownership, and default patterns.



##### &#x20;2. Data Preparation



* &#x20;Reviewed missing values and unusual observations.
* &#x20;Imputed missing values.
* &#x20;Encoded categorical variables.
* &#x20;Prepared features for model training.



##### &#x20;**3. Model Development**

###### 

Two classification models were trained and evaluated:



* &#x20;Logistic Regression
* &#x20;Random Forest



The dataset was divided into training and test sets using an 80/20 stratified split.



##### &#x20;**4. Model Evaluation**



Model performance was assessed using:



* &#x20;ROC-AUC
* &#x20;Accuracy
* &#x20;Precision
* &#x20;Recall
* &#x20;F1-score
* &#x20;Confusion matrix



#### &#x20;**Model Results**



|Metric|Logistic Regression|Random Forest|
|-|-|-|
|ROC-AUC|0.8625|0.9301|
|Accuracy|86%|93%|
|Default Precision|77%|96%|
|Default recall|54%|71%|
|Default F1-score|0.64|0.82|

















Random Forest achieved the higher ROC-AUC and stronger default-class performance in this test-set comparison.



#### &#x20;**Random Forest Confusion Matrix**



||Predicted Non-default|Predicted Default|
|-|-|-|
| Actual Non-default|5,055|39|
|Actual Default|412|1,009|



The model correctly identified 1,009 of the 1,421 actual defaults in the test set, corresponding to approximately 71.01% default recall.



#### &#x20;**Feature Importance**

#### 

The Random Forest model identified the following among its most influential features:



1\. Loan-to-income ratio

2\. Borrower income

3\. Loan interest rate

4\. Home ownership status

5\. Loan amount



Feature importance indicates how the model used variables to make predictions; it does not establish causation.



#### &#x20;**Power BI Dashboard**

![Credit Risk Power BI Dashboard](Dashboard/dashboard-preview.png)

The interactive dashboard includes:



* &#x20;Key performance indicators
* &#x20;Default rate by loan grade
* &#x20;Default rate by loan purpose
* &#x20;Default rate by home ownership
* &#x20;Actual versus predicted defaults
* &#x20;Model ROC-AUC comparison
* &#x20;Random Forest confusion matrix



Slicers allow users to explore results across loan grades, loan purposes, and home ownership categories.



#### &#x20;**Limitations**

#### 

* &#x20;The dataset is not specific to Malawi and may not represent local borrowers or lending conditions.
* &#x20;Model performance on this dataset does not guarantee performance on new or real-world loan applications.
* &#x20;ROC-AUC and classification metrics do not determine whether a model is suitable for actual lending decisions.
* &#x20;Feature importance should not be interpreted as causal evidence.
* &#x20;Risk categories and thresholds used in the project are illustrative and are not an approved lending policy.



#### &#x20;**Conclusion**



The project demonstrates a complete credit-risk analysis workflow, from data preparation and exploratory analysis to machine learning evaluation and interactive visualization.



Random Forest outperformed Logistic Regression on the test set, particularly in identifying loan defaults. The Power BI dashboard provides an accessible way to explore borrower risk patterns and model performance.



This project is intended for learning and portfolio demonstration, not for making actual lending decisions.

