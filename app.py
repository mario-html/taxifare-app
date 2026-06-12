import streamlit as st
import requests
from datetime import datetime
import pandas as pd

# Page config
st.set_page_config(page_title="TaxiFare Predictor", page_icon="🚕")

st.markdown("""
# 🚕 Taxi Fare Predictor
### Predict how much your taxi ride will cost in New York City
""")

st.write("Enter the details of your ride below and get an instant prediction!")

# === INPUTS ===
st.header("📍 Ride Details")

col1, col2 = st.columns(2)

with col1:
    pickup_date = st.date_input("Pickup date", value=datetime(2012, 10, 6))
    pickup_time = st.time_input("Pickup time", value=datetime(2012, 10, 6, 12, 10).time())
    pickup_longitude = st.number_input("Pickup longitude", value=-73.985, format="%.6f", step=0.0001)
    pickup_latitude = st.number_input("Pickup latitude", value=40.748, format="%.6f", step=0.0001)

with col2:
    dropoff_longitude = st.number_input("Dropoff longitude", value=-73.975, format="%.6f", step=0.0001)
    dropoff_latitude = st.number_input("Dropoff latitude", value=40.758, format="%.6f", step=0.0001)
    passenger_count = st.number_input("Number of passengers", min_value=1, max_value=8, value=1, step=1)

pickup_datetime = f"{pickup_date} {pickup_time}"

# === PARAMETERS ===
params = {
    "pickup_datetime": pickup_datetime,
    "pickup_longitude": pickup_longitude,
    "pickup_latitude": pickup_latitude,
    "dropoff_longitude": dropoff_longitude,
    "dropoff_latitude": dropoff_latitude,
    "passenger_count": passenger_count
}

# === PREDICTION BUTTON ===
st.header("💰 Get Prediction")

if st.button("🚀 Predict my fare", type="primary"):
    url = "https://taxifare.lewagon.ai/predict"

    try:
        response = requests.get(url, params=params)

        if response.status_code == 200:
            result = response.json()
            fare = result.get("fare", result.get("prediction"))

            if fare is not None:
                st.success(f"### 💵 Estimated fare: **${fare:.2f}**")
                st.balloons()
            else:
                st.error("Could not read the prediction.")
                st.write(result)
        else:
            st.error(f"API error (status {response.status_code})")
            st.write(response.text)
    except Exception as e:
        st.error("Failed to call the API")
        st.write(e)

# === MAP ===
st.header("🗺️ Ride on the map")

map_data = pd.DataFrame({
    'lat': [pickup_latitude, dropoff_latitude],
    'lon': [pickup_longitude, dropoff_longitude]
})
st.map(map_data, zoom=12)
st.caption("Blue dots show pickup → dropoff locations")
