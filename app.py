import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load(open("best_model.pkl", "rb"))

st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="centered"
)

st.title("❤️ Heart Disease Prediction")
st.write("Enter patient details below.")

age = st.number_input("Age", 20, 100, 40)

sex = st.selectbox(
    "Sex",
    [0, 1],
    format_func=lambda x: "Female" if x == 0 else "Male"
)

cp = st.selectbox("Chest Pain Type", [1, 2, 3, 4])

bp = st.number_input("Blood Pressure", 80, 250, 120)

chol = st.number_input("Cholesterol", 100, 600, 200)

fbs = st.selectbox(
    "Fasting Blood Sugar >120",
    [0, 1],
    format_func=lambda x: "No" if x == 0 else "Yes"
)

ekg = st.selectbox("EKG Result", [0, 1, 2])

hr = st.number_input("Maximum Heart Rate", 60, 220, 150)

exang = st.selectbox(
    "Exercise Angina",
    [0, 1],
    format_func=lambda x: "No" if x == 0 else "Yes"
)

oldpeak = st.number_input("ST Depression", 0.0, 10.0, 1.0)

slope = st.selectbox("Slope of ST", [1, 2, 3])

ca = st.selectbox("Number of Major Vessels", [0, 1, 2, 3])

thal = st.selectbox("Thallium", [3, 6, 7])

if st.button("Predict"):

    features = np.array([[age, sex, cp, bp, chol,
                          fbs, ekg, hr, exang,
                          oldpeak, slope, ca, thal]])

    prediction = model.predict(features)

    if prediction[0] == 1:
        st.error("⚠️ Heart Disease Detected")
    else:
        st.success("✅ No Heart Disease Detected")