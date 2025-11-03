import streamlit as st
from src.predict import predict

st.title("🪙 Crypto Trend Predictor")
st.write("Enter today's market stats to predict tomorrow's Bitcoin trend.")

price_change = st.number_input("Price Change (%)", format="%.4f")
volume_change = st.number_input("Volume Change (%)", format="%.4f")
market_cap_change = st.number_input("Market Cap Change (%)", format="%.4f")

if st.button("Predict"):
    result = predict({
        "price_change": price_change,
        "volume_change": volume_change,
        "market_cap_change": market_cap_change
    })
    st.success("Prediction: 📈 Up" if result == 1 else "📉 Down")