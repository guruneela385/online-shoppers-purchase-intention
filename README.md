# Online Shoppers Purchasing Intention Prediction

## Overview
This project predicts whether an online shopping session will result in a purchase
based on user behavior and session-level attributes. The objective is to help
e-commerce platforms identify high-intent users and improve conversion rates.

## Objective
- Predict purchase intention (Revenue: True/False)
- Analyze user behavior patterns influencing conversions
- Identify key features impacting purchase decisions

## Dataset
- Source: UCI Machine Learning Repository
- Records: ~12,330 online shopping sessions
- Target Variable: Revenue

Key features include browsing behavior (PageValues, BounceRates, ExitRates),
session duration, visitor type, and time-based attributes.

## Methodology
- Exploratory Data Analysis (EDA)
- Handling class imbalance
- Encoding categorical variables
- Model building using Logistic Regression and Random Forest
- Model evaluation using Precision, Recall, F1-score, and ROC-AUC

## Results
- Random Forest outperformed Logistic Regression by capturing non-linear
  relationships in user behavior
- PageValues, ProductRelated_Duration, and ExitRates were key predictors
  of purchase intent

## Tools & Technologies
- Python
- Pandas, NumPy
- Matplotlib, Seaborn
- Scikit-learn
- Jupyter Notebook

## Project Structure
```
online-shoppers-purchase-intention/
├── README.md                                        # Project documentation
├── online_shoppers_intention.csv                   # Dataset
└── Online_Shoppers_Purchasing_Intention_Prediction.ipynb  # Main analysis notebook
```


## Conclusion
This project demonstrates how machine learning can be applied to analyze
user behavior and predict purchase intent, providing actionable insights
for e-commerce conversion optimization.

## Acknowledgment
Dataset sourced from the UCI Machine Learning Repository.

## Contact
For questions or suggestions about this project, feel free to reach out.
