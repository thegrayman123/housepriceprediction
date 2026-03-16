import streamlit as st
import joblib

model = joblib.load("house_price_model.pkl")

st.title("House Price Prediction")

area = st.number_input("Area")
bedrooms = st.number_input("Bedrooms")
bathrooms = st.number_input("Bathrooms")
stories = st.number_input("Stories")
parking = st.number_input("Parking")

if st.button("Predict Price"):
    prediction = model.predict([[area, bedrooms, bathrooms, stories, parking]])
    st.write("Predicted Price:", prediction[0])