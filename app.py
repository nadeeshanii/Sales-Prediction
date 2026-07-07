import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("models/sales_model.pkl")

st.title("📊 Sales Prediction App")

st.write("Enter advertisement budget values:")

# Inputs
tv = st.number_input("TV Ads", min_value=0.0)
radio = st.number_input("Radio Ads", min_value=0.0)
newspaper = st.number_input("Newspaper Ads", min_value=0.0)

# Predict button
if st.button("Predict Sales"):
    input_data = np.array([[tv, radio, newspaper]])
    prediction = model.predict(input_data)

    st.success(f"Predicted Sales: {prediction[0]:.2f}")