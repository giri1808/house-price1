import streamlit as st
import pickle
import pandas as pd

# Title
st.set_page_config(page_title="House Price Prediction", page_icon="🏠")
st.title("🏠 House Price Prediction")

# Load model
try:
    with open("model_pickle1", "rb") as file:
        model = pickle.load(file)
except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()

# User input
area = st.number_input(
    "Enter House Area (sq.ft)",
    min_value=100,
    max_value=10000,
    value=1000,
    step=50
)

# Prediction
if st.button("Predict Price"):
    try:
        input_data = pd.DataFrame({
            "area": [area]
        })

        prediction = model.predict(input_data)

        st.success(f"Predicted House Price: ₹ {prediction[0]:,.2f}")

    except Exception as e:
        st.error(f"Prediction Error: {e}")
