
# 🛒 Online Shoppers Purchase Prediction

## 📌 Project Overview

This project predicts whether a website visitor is likely to make a purchase based on their browsing behavior on an e-commerce website.

Using machine learning, the system analyzes session data such as:

* number of product pages visited
* time spent on pages
* bounce rate
* exit rate
* page value

A trained **Random Forest model** predicts whether the visitor will likely complete a purchase.

The project also includes a **Streamlit web application** where users can enter browsing behavior and instantly see the prediction and purchase probability.

---

## ⚙️ Technologies Used

* Python
* Pandas
* Scikit-Learn
* Joblib
* Streamlit

---

## 📊 Dataset

Dataset used: **Online Shoppers Purchasing Intention Dataset**

It contains **12,000+ user sessions** with features describing browsing behavior and whether the session resulted in a purchase.

Target variable:

```
Revenue
```

* `1` → Purchase
* `0` → No Purchase

---

## 🚀 Features

* Data preprocessing and analysis
* Machine Learning model training
* Random Forest classifier
* Model saved using Joblib
* Interactive Streamlit web application
* Purchase probability prediction

---

## 🖥️ How to Run the Project

### 1️⃣ Clone the repository

```
git clone https://github.com/guruneela385/online-shoppers-purchase-intention.git
```

### 2️⃣ Install dependencies

```
pip install streamlit pandas scikit-learn joblib
```

### 3️⃣ Run the Streamlit application

```
streamlit run app.py
```

Then open the browser at:

```
http://localhost:8501
```

---

## 🧠 Example Prediction

Input browsing behavior such as:

```
Product Pages Viewed: 15
Product Page Duration: 500 seconds
Bounce Rate: 0.02
Exit Rate: 0.05
```

Output:

```
User is likely to make a purchase
Purchase Probability: 78%
```

---

## 📁 Project Structure

```
online-shoppers-purchase-intention
│
├── app.py
├── model.pkl
├── online_shoppers_intention.csv
├── Online_Shoppers_Purchasing_Intention_Prediction.ipynb
└── README.md
```

---

## 🎯 Future Improvements

* Add feature importance visualization
* Deploy the application online
* Improve model performance with hyperparameter tuning

---

## 👩‍💻 Author

**Neela**

GitHub:
https://github.com/guruneela385

