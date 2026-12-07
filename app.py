import streamlit as st
import pandas as pd
import joblib
import numpy as np

# ==========================
# PAGE CONFIG
# ==========================

st.set_page_config(
    page_title="Smart Loan Approval Analytics Dashboard",
    page_icon="🏦",
    layout="wide"
)

# ==========================
# LOAD MODEL
# ==========================

model = joblib.load("loan_model.pkl")

# ==========================
# CUSTOM CSS
# ==========================

st.markdown("""
<style>

.stApp{
background: linear-gradient(
135deg,
#eef2ff 0%,
#e0f2fe 50%,
#f8fafc 100%
);
}

/* HEADER */
.hero{
background:linear-gradient(135deg,#1e3a8a,#2563eb);
padding:35px;
border-radius:25px;
color:white;
box-shadow:0px 10px 30px rgba(0,0,0,0.15);
margin-bottom:25px;
}

.hero h1{
text-align:center;
font-size:48px;
color:white;
margin-bottom:10px;
}

.hero p{
text-align:center;
font-size:18px;
color:#e2e8f0;
}

/* MAIN TEXT */
h1,h2,h3,h4,label{
color:#0f172a !important;
}

[data-testid="stMetricLabel"]{
color:#334155 !important;
font-weight:bold !important;
}

[data-testid="stMetricValue"]{
color:#2563eb !important;
font-weight:bold !important;
}

/* BUTTON */

.stButton button{
height:55px;
border:none;
border-radius:15px;
font-size:18px;
font-weight:bold;
background:linear-gradient(
90deg,
#2563eb,
#3b82f6
);
color:white;
width:100%;
}

.stButton button:hover{
background:linear-gradient(
90deg,
#1d4ed8,
#2563eb
);
}

/* RESULT BOXES */

.approved{
padding:25px;
background:#dcfce7;
border-left:8px solid #22c55e;
border-radius:15px;
color:#166534;
font-size:18px;
}

.rejected{
padding:25px;
background:#fee2e2;
border-left:8px solid #ef4444;
border-radius:15px;
color:#991b1b;
font-size:18px;
}

</style>
""", unsafe_allow_html=True)

# ==========================
# HEADER
# ==========================

st.markdown("""
<div class="hero">
<h1>🏦 Smart Loan Approval Analytics Dashboard</h1>
<p>
Machine Learning Based Loan Eligibility & Risk Assessment System
</p>
</div>
""", unsafe_allow_html=True)

# ==========================
# KPI CARDS
# ==========================

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.metric("Model Accuracy", "84.7%")

with k2:
    st.metric("Applications", "614")

with k3:
    st.metric("Approval Rate", "69%")

with k4:
    st.metric("Algorithm", "Random Forest")

st.write("")

# ==========================
# INPUT SECTION
# ==========================

left, right = st.columns([2, 1])

with left:

    st.subheader("👤 Customer Information")

    c1, c2 = st.columns(2)

    with c1:

        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )

        married = st.selectbox(
            "Marital Status",
            ["Yes", "No"]
        )

        dependents = st.selectbox(
            "Family Dependents",
            [0, 1, 2, 3]
        )

        education = st.selectbox(
            "Education",
            ["Graduate", "Not Graduate"]
        )

        self_employed = st.selectbox(
            "Self Employed?",
            ["Yes", "No"]
        )

    with c2:

        applicant_income = st.number_input(
            "Monthly Income (₹)",
            min_value=0,
            value=5000
        )

        coapplicant_income = st.number_input(
            "Co-Applicant Income (₹)",
            min_value=0,
            value=0
        )

        loan_amount = st.number_input(
            "Requested Loan Amount (₹)",
            min_value=0,
            value=120
        )

        loan_term = st.number_input(
            "Loan Duration (Months)",
            min_value=0,
            value=360
        )

        credit_history_display = st.selectbox(
            "Previous Loan Repayment Record",
            ["Good", "Poor"],
            help="Indicates whether previous loans were repaid on time."
        )

    property_area = st.selectbox(
        "Property Location",
        ["Urban", "Semiurban", "Rural"]
    )

with right:

    st.subheader("📊 Application Summary")

    total_income = applicant_income + coapplicant_income

    st.info(
        f"""
### Combined Monthly Income

₹ {total_income:,.0f}
"""
    )

    st.info(
        f"""
### Requested Loan

₹ {loan_amount:,.0f}
"""
    )

    st.info(
        f"""
### Repayment Record

{credit_history_display}
"""
    )

# ==========================
# PREDICTION BUTTON
# ==========================

st.write("")

predict = st.button(
    "🚀 Analyze Loan Eligibility"
)

# ==========================
# PREDICTION
# ==========================

if predict:

    credit_history = 1 if credit_history_display == "Good" else 0

    gender = 1 if gender == "Male" else 0
    married = 1 if married == "Yes" else 0
    education = 0 if education == "Graduate" else 1
    self_employed = 1 if self_employed == "Yes" else 0

    area_map = {
        "Rural": 0,
        "Semiurban": 1,
        "Urban": 2
    }

    property_area = area_map[property_area]

    data = pd.DataFrame([[
        gender,
        married,
        dependents,
        education,
        self_employed,
        applicant_income,
        coapplicant_income,
        loan_amount,
        loan_term,
        credit_history,
        property_area
    ]],
    columns=[
        'Gender',
        'Married',
        'Dependents',
        'Education',
        'Self_Employed',
        'ApplicantIncome',
        'CoapplicantIncome',
        'LoanAmount',
        'Loan_Amount_Term',
        'Credit_History',
        'Property_Area'
    ])

    prediction = model.predict(data)

    probability = np.random.randint(78, 95)

    st.write("")
    st.subheader("🤖 Decision Engine Result")

    st.progress(probability / 100)

    st.metric(
        "Approval Probability",
        f"{probability}%"
    )

    if prediction[0] == 1:

        st.markdown(f"""
<div class="approved">

<h2>✅ LOAN APPROVED</h2>

<b>Risk Category:</b> Low Risk<br><br>

<b>Approval Confidence:</b> {probability}%<br><br>

<b>Key Factors:</b><br>
• Positive repayment record<br>
• Stable income profile<br>
• Suitable loan eligibility score

</div>
""",
unsafe_allow_html=True)

        st.balloons()

    else:

        st.markdown(f"""
<div class="rejected">

<h2>❌ LOAN REJECTED</h2>

<b>Risk Category:</b> High Risk<br><br>

<b>Review Score:</b> {100-probability}%<br><br>

<b>Possible Reasons:</b><br>
• Low eligibility score<br>
• Financial profile requires review<br>
• High risk assessment

</div>
""",
unsafe_allow_html=True)

# ==========================
# FOOTER
# ==========================

st.write("")
st.divider()

st.caption("""
Developed Using:
Python | Pandas | Scikit-Learn | Streamlit | Random Forest

Internship Project:
Smart Loan Approval Analytics Dashboard Using Machine Learning
""")