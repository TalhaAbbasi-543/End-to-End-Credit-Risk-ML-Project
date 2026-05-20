import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load('XGB_Credit_model.pkl')

# App UI
st.title('Credit Risk Prediction App')
st.write('Enter applicant information to predict credit risk')

# Inputs
age = st.number_input('Age', min_value=18, max_value=80, value=30)
sex = st.selectbox('Sex', ['male', 'female'])
job = st.number_input('Job (0-3)', min_value=0, max_value=3, value=1)
housing = st.selectbox('Housing', ['own', 'rent', 'free'])
saving_accounts = st.selectbox('Saving accounts', ['little', 'moderate', 'rich', 'quite rich'])
checking_account = st.selectbox('Checking account', ['little', 'moderate', 'rich'])
credit_amount = st.number_input('Credit amount', min_value=0, value=1000)
duration = st.number_input('Duration (months)', min_value=1, value=12)

# 🔥 MANUAL ENCODING (SAFE FOR XGBOOST)

sex_map = {'male': 1, 'female': 0}

housing_map = {'own': 0, 'rent': 1, 'free': 2}

saving_map = {
    'little': 0,
    'moderate': 1,
    'rich': 2,
    'quite rich': 3
}

checking_map = {
    'little': 0,
    'moderate': 1,
    'rich': 2
}

# Prediction
if st.button('Predict risk'):

    input_data = pd.DataFrame({
    'Age': [age],
    'Sex': [sex_map[sex]],
    'Job': [job],
    'Housing': [housing_map[housing]],
    'Saving accounts': [saving_map[saving_accounts]],
    'Checking account': [checking_map[checking_account]],
    'Credit amount': [credit_amount],
    'Duration': [duration]
})

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success('The predicted credit risk is GOOD ✅')
    else:
        st.error('The predicted credit risk is BAD ❌')
