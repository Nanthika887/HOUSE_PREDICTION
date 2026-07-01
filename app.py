import streamlit as st
import pickle
import numpy as np

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠"
)

# Load saved model
with open("model_pickle", "rb") as f:
    model = pickle.load(f)

st.title("🏠 House Price Prediction")

area = st.number_input("Area", value=1000)
bedrooms = st.number_input("Bedrooms", value=2)
bathrooms = st.number_input("Bathrooms", value=2)

if st.button("Predict"):

    data = np.array([
        [area, bedrooms, bathrooms]
    ])

    result = model.predict(data)

    st.success(
        f"Predicted Price: ₹ {result[0]:,.0f}"
    )
