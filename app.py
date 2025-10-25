# streamlit_calories_app.py
import streamlit as st
import numpy as np
import joblib

# Load trained model and scaler
model = joblib.load("calories_model.pkl")
scaler = joblib.load("scaler.pkl")

st.title("Calories Prediction")
st.write("Enter your details to predict calories burned:")

# Input features
age = st.number_input("Age", min_value=15, max_value=80, value=25)
height = st.number_input("Height (in cm)", min_value=130, max_value=230, value=170)
weight = st.number_input("Weight (in kg)", min_value=30, max_value=200, value=70)
duration = st.number_input("Exercise Duration (in minutes)", min_value=1, max_value=120, value=30)

# Prepare input and predict
if st.button("Predict Calories"):
    # Create input array and scale it
    X_input = np.array([age, height, weight, duration]).reshape(1, -1)
    X_scaled = scaler.transform(X_input)
    
    # Make prediction
    predicted_calories = model.predict(X_scaled)
    st.success(f"Predicted Calories Burned: {int(predicted_calories[0])} kcal")
    
