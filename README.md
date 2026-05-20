# 💳 Credit Risk Prediction App (XGBoost)

This project is a Machine Learning web application that predicts whether a credit applicant is a **good or bad credit risk** using an XGBoost classifier.

The model is deployed using **Streamlit** for an interactive user experience.

---

# 🚀 Project Overview

The goal of this project is to predict credit risk based on applicant details such as age, job, income, credit amount, and account status.

I built this project using an **end-to-end Machine Learning pipeline** including:

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Data Visualization
- Encoding Categorical Variables
- Model Training
- Hyperparameter Tuning using GridSearchCV
- Model Comparison (Logistic Regression, Decision Tree, Random Forest, SVR, KNN, XGBoost)
- Final Model Selection (XGBoost)
- Deployment using Streamlit

---

# 📊 Dataset Features

| Feature | Description |
|--------|------------|
| Age | Age of applicant |
| Sex | Gender of applicant |
| Job | Job type (0–3) |
| Housing | Own / Rent / Free |
| Saving accounts | Savings status |
| Checking account | Bank account status |
| Credit amount | Loan amount |
| Duration | Loan duration |

---

# 🧠 Machine Learning Models Used

The following models were tested:

- Logistic Regression
- Decision Tree Regressor
- Random Forest Regressor
- SVR (Support Vector Regression)
- KNN Regressor
- XGBoost Regressor/Classifier

---

# 🏆 Final Model

After evaluating all models using GridSearchCV and cross-validation:

👉 **XGBoost was selected as the best performing model**

---

# ⚙️ Technologies Used

- Python 🐍
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Streamlit
- Joblib
- Matplotlib & Seaborn

---

# 📈 Project Workflow

1. Data Loading
2. Data Cleaning
3. EDA (Visualization)
4. Feature Engineering
5. Encoding categorical variables
6. Train-Test Split
7. Model Training
8. Hyperparameter Tuning (GridSearchCV)
9. Model Evaluation
10. Model Saving (.pkl)
11. Streamlit Web App Deployment

---

# 💻 Streamlit App Features

- User-friendly interface
- Input applicant details
- Instant prediction result
- Shows credit risk as:
  - ✅ Good Credit Risk
  - ❌ Bad Credit Risk

---

# 🚀 How to Run the Project

## 1️⃣ Clone Repository
```bash
git clone https://github.com/your-username/credit-risk-prediction.git
cd credit-risk-prediction