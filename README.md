# 🏦 Customer Churn Prediction in Banking using Machine Learning

## 📌 Project Overview

Customer retention is one of the biggest challenges in the banking industry. Acquiring a new customer is significantly more expensive than retaining an existing one. This project uses **Machine Learning** to predict whether a customer is likely to leave (churn) the bank based on historical customer data.

The model is built using the **Random Forest Classifier**, which provides high prediction accuracy while handling complex relationships between customer attributes.

---

## 🚀 Features

- Customer churn prediction using Machine Learning
- Data preprocessing and cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Data Visualization
- Random Forest Classification
- Model Performance Evaluation
- Confusion Matrix
- Feature Importance Visualization
- Prediction on new customer data

---

## 🎯 Problem Statement

Banks lose a significant number of customers every year. Identifying customers who are likely to churn enables the bank to:

- Improve customer retention
- Reduce revenue loss
- Provide personalized offers
- Increase customer satisfaction
- Optimize marketing strategies

This project predicts whether a customer will **Stay** or **Leave** the bank.

---

## 🧠 Machine Learning Algorithm

The project uses the **Random Forest Classifier** because it:

- Handles both numerical and categorical features
- Reduces overfitting
- Works well on structured datasets
- Provides high prediction accuracy
- Calculates feature importance

---

## 📂 Dataset Information

The dataset contains banking customer information such as:

- Customer ID
- Credit Score
- Geography
- Gender
- Age
- Tenure
- Balance
- Number of Products
- Has Credit Card
- Is Active Member
- Estimated Salary
- Churn (Target Variable)

**Target Variable**

- **0 → Customer Stays**
- **1 → Customer Churns**

---

## ⚙️ Project Workflow

```
Data Collection
        │
        ▼
Data Cleaning
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Feature Engineering
        │
        ▼
Train-Test Split
        │
        ▼
Random Forest Model Training
        │
        ▼
Model Evaluation
        │
        ▼
Customer Churn Prediction
```

---

## 🛠️ Tech Stack

### Programming Language

- Python

### Machine Learning

- Scikit-learn

### Data Processing

- Pandas
- NumPy

### Data Visualization

- Matplotlib
- Seaborn

### Development Environment

- Jupyter Notebook
- VS Code

---

## 📦 Libraries Used

```python
pandas
numpy
matplotlib
seaborn
scikit-learn
joblib
```

---

## 📊 Exploratory Data Analysis

The project includes:

- Missing Value Analysis
- Correlation Heatmap
- Churn Distribution
- Age Distribution
- Credit Score Analysis
- Geography-wise Analysis
- Gender-wise Analysis
- Balance Distribution
- Active Member Analysis

---

## 🤖 Model Training

### Algorithm

- Random Forest Classifier

### Steps

- Data Preprocessing
- Feature Encoding
- Train-Test Split
- Model Training
- Hyperparameter Selection
- Prediction
- Evaluation

---

## 📈 Model Evaluation Metrics

The model is evaluated using:

- Accuracy Score
- Precision
- Recall
- F1 Score
- Confusion Matrix
- Classification Report

---

## 📊 Feature Importance

The Random Forest model identifies the most influential features affecting customer churn, helping banks understand the key reasons behind customer attrition.

---

## 📁 Project Structure

```
Customer-Churn-Prediction/
│
├── data/
│   └── Churn_Modelling.csv
│
├── notebooks/
│   └── Customer_Churn_Prediction.ipynb
│
├── models/
│   └── random_forest_model.pkl
│
├── images/
│
├── requirements.txt
│
├── README.md
│
└── app.py
```

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/customer-churn-prediction.git
```

Move into the project directory:

```bash
cd customer-churn-prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python app.py
```

or

```bash
jupyter notebook
```

---

## 📊 Future Improvements

- XGBoost Implementation
- LightGBM Model
- CatBoost Model
- Hyperparameter Tuning
- Model Deployment using Flask/FastAPI
- Interactive Dashboard
- Real-time Customer Prediction
- Explainable AI using SHAP

---

## 🎯 Applications

- Banking Industry
- Customer Retention
- CRM Analytics
- Marketing Campaign Optimization
- Business Intelligence
- Financial Analytics

---

## 👨‍💻 Author

**Sujal Bhatt**

- B.Tech – Computer Science & Business Systems
- Machine Learning Enthusiast
- Python Developer
- Data Science & AI Learner

---

## ⭐ If you found this project helpful

Please consider giving it a ⭐ on GitHub.

---

## 📄 License

This project is developed for educational and portfolio purposes.
