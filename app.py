import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

st.title("🌍 CO2 Saved Prediction App")
st.write("🚗 Enter vehicle details to predict CO2 saved")
# ===== User Inputs =====
distance_km = st.number_input("📏 Distance (km)")
energy_consumption = st.number_input("⚡ Energy Consumption")
engine_efficiency = st.number_input("🔧 Engine Efficiency")
co2_emission = st.number_input("🏭 CO2 Emission")

vehicle_category = st.selectbox("🚙 Vehicle Category", ["Car", "Bus", "Bike"])
engine_type = st.selectbox("⛽ Engine Type", ["EV", "Petrol", "Diesel"])

# ===== Encoding (same as get_dummies drop_first=True) =====
vehicle_bus = 1 if vehicle_category == "Bus" else 0
vehicle_car = 1 if vehicle_category == "Car" else 0

engine_petrol = 1 if engine_type == "Petrol" else 0
engine_ev = 1 if engine_type == "EV" else 0

# ===== Prediction =====
if st.button("🌱 Predict CO2 Saved"):
    input_data = np.array([[distance_km,
                             energy_consumption,
                             engine_efficiency,
                             co2_emission,
                             vehicle_bus,
                             vehicle_car,
                             engine_petrol,
                             engine_ev]])

    prediction = model.predict(input_data)

    st.success(f"✅ Predicted CO2 Saved: {prediction[0]:.2f}")