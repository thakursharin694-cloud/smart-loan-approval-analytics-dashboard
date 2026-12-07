# 🏦 Smart Loan Approval Analytics Dashboard

An intelligent Machine Learning-based web application that predicts loan approval eligibility and performs financial risk analysis using applicant information.

This project uses multiple Machine Learning algorithms to evaluate loan applications and provides an interactive analytics dashboard built with Streamlit.

## 🚀 Features

- Loan Approval Prediction
- Real-Time Eligibility Assessment
- Risk Analysis and Evaluation
- Interactive Analytics Dashboard
- Probability-Based Decision Making
- Applicant Financial Analysis
- User-Friendly Web Interface

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Framework | Streamlit |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Data Visualization | Plotly, Matplotlib, Seaborn |
| Model Saving | Joblib |

## 🤖 Machine Learning Models

The following algorithms were evaluated:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier
4. K-Nearest Neighbors (KNN)
5. Naive Bayes
6. Support Vector Machine (SVM)

**Final Selected Model: Random Forest Classifier**

Selected due to its performance and prediction reliability.

## 📊 Input Features

The model evaluates multiple applicant-related parameters:

- Gender
- Marital Status
- Dependents
- Education
- Self Employed
- Applicant Income
- Co-Applicant Income
- Loan Amount
- Loan Amount Term
- Credit History
- Property Area

## 🔄 Project Workflow

1. Data Collection
2. Data Cleaning
3. Missing Value Handling
4. Exploratory Data Analysis
5. Feature Engineering
6. Data Preprocessing
7. Model Training
8. Model Evaluation
9. Loan Approval Prediction
10. Dashboard Development

## 📸 Project Screenshots

### 1. Main Dashboard

Overview of the Smart Loan Approval Analytics Dashboard, including model accuracy, total applications, approval rate and algorithm information.

<img src="dashboard.png" width="100%" alt="Main Dashboard">

---

### 2. Customer Information & Application Summary

Interactive form for entering applicant details and reviewing financial information.

<img src="dashboard2.png" width="100%" alt="Customer Information Dashboard">

---

### 3. Loan Approval Prediction

Decision engine displaying the loan approval probability and rejection risk assessment.

<img src="load%20rejected%20.png" width="100%" alt="Loan Rejection Result">

---

### 4. Loan Approval Result

Displays the approval status, risk category, approval confidence and key factors.

<img src="loanapproved.png" width="100%" alt="Loan Approved Result">

---

### 5. Loan Approval Celebration

Celebration animation displayed after a successful loan approval prediction.

<img src="loanapprovecelebration.png" width="100%" alt="Loan Approval Celebration">

---

### 6. Application Interface

Complete application interface with customer inputs, loan details and application controls.

<img src="smdashboard3.png" width="100%" alt="Application Interface">

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/thakursharin694-cloud/smart-loan-approval-analytics-dashboard.git
```

### 2. Open Project Directory

```bash
cd smart-loan-approval-analytics-dashboard
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
streamlit run app.py
```

## 📁 Project Structure

```text
smart-loan-approval-analytics-dashboard/
│
├── app.py
├── loan_model.pkl
├── loan_sanction_train.csv
├── requirements.txt
├── README.md
├── LICENSE
├── dashboard2.png
└── Other Dashboard Images
```

## 🔮 Future Enhancements

- Explainable AI (XAI)
- Loan Default Prediction
- Cloud Deployment
- Advanced Analytics Dashboard

## 👨‍💻 Author

**Sharin Thakur**

Machine Learning | Data Science | Python | Streamlit

[GitHub Profile](https://github.com/thakursharin694-cloud)

---

⭐ If you find this project interesting, consider giving it a star!
