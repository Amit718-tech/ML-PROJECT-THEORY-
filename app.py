
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("models/traffic_severity_pipeline.pkl")

st.set_page_config(
    page_title="Traffic Accident Severity Prediction",
    page_icon="🚦",
    layout="centered"
)

st.title("🚦 Traffic Accident Severity Prediction")

st.write(
    "Enter the accident-related details below "
    "to get a predicted severity category."
)

st.info(
    "This is an academic machine-learning prototype "
    "using historical UK road collision records."
)

# Input fields
number_of_vehicles = st.number_input(
    "Number of Vehicles",
    min_value=1,
    max_value=20,
    value=2
)

speed_limit = st.selectbox(
    "Speed Limit (mph)",
    [20, 30, 40, 50, 60, 70]
)

road_types = {
    "Roundabout": 1,
    "One way street": 2,
    "Dual carriageway": 3,
    "Single carriageway": 6,
    "Slip road": 7,
    "Unknown": 9
}

weather_types = {
    "Fine, no high winds": 1,
    "Raining, no high winds": 2,
    "Snowing, no high winds": 3,
    "Fine with high winds": 4,
    "Raining with high winds": 5,
    "Snowing with high winds": 6,
    "Fog or mist": 7,
    "Other": 8,
    "Unknown": 9
}

surface_types = {
    "Dry": 1,
    "Wet or damp": 2,
    "Snow": 3,
    "Frost or ice": 4,
    "Flood": 5,
    "Oil or diesel": 6,
    "Mud": 7,
    "Unknown": 9
}

light_types = {
    "Daylight": 1,
    "Darkness - lights lit": 4,
    "Darkness - lights unlit": 5,
    "Darkness - no lighting": 6,
    "Darkness - lighting unknown": 7
}

area_types = {
    "Urban": 1,
    "Rural": 2,
    "Unallocated": 3
}

road = st.selectbox("Road Type", list(road_types.keys()))
weather = st.selectbox("Weather Conditions", list(weather_types.keys()))
surface = st.selectbox("Road Surface Conditions", list(surface_types.keys()))
light = st.selectbox("Light Conditions", list(light_types.keys()))
area = st.selectbox("Area Type", list(area_types.keys()))

if st.button("Predict Accident Severity"):

    input_data = pd.DataFrame([{
        "number_of_vehicles": number_of_vehicles,
        "speed_limit": speed_limit,
        "road_type": road_types[road],
        "weather_conditions": weather_types[weather],
        "road_surface_conditions": surface_types[surface],
        "light_conditions": light_types[light],
        "urban_or_rural_area": area_types[area]
    }])

    prediction = int(model.predict(input_data)[0])

    severity_names = {
        1: "Fatal",
        2: "Serious",
        3: "Slight"
    }

    result = severity_names.get(prediction, "Unknown")

    st.subheader("Prediction Result")

    if prediction == 1:
        st.error(f"Predicted Severity: {result}")
    elif prediction == 2:
        st.warning(f"Predicted Severity: {result}")
    else:
        st.success(f"Predicted Severity: {result}")

    st.caption(
        "This prediction is an educational estimate, "
        "not a reliable assessment of actual accident risk."
    )
