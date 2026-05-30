import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load('sales_prediction_model.pkl')

# Load encoders
brand_encoder = joblib.load('brand_encoder.pkl')

location_encoder = joblib.load('location_encoder.pkl')

season_encoder = joblib.load('season_encoder.pkl')

# App Title
st.title("AI-Based Sales Prediction System")

st.write("Enter business details to predict future sales.")

# Brand Dropdown
brand = st.selectbox(
    "Select Brand",
    brand_encoder.classes_
)

# Location Dropdown
location = st.selectbox(
    "Select Location",
    location_encoder.classes_
)

# Gross Sales Input
gross_sales = st.number_input(
    "Gross Sales",
    min_value=0.0
)

# Total Sales Input
total_sales = st.number_input(
    "Total Sales",
    min_value=0.0
)

# Advertisement Spend
ad_spend = st.number_input(
    "Advertisement Spending",
    min_value=0.0
)

# Order Count
order_count = st.number_input(
    "Order Count",
    min_value=0
)

# Return Amount
return_amount = st.number_input(
    "Return Amount",
    min_value=0
)

# Season Dropdown
season = st.selectbox(
    "Select Season",
    season_encoder.classes_
)

# Month Slider
month = st.slider(
    "Select Month",
    1,
    12
)

# Year Input
year = st.number_input(
    "Enter Year",
    min_value=2024,
    max_value=2035,
    value=2026
)

# Prediction Button
if st.button("Predict Sales"):

    # Encode categorical values
    brand_encoded = brand_encoder.transform([brand])[0]

    location_encoded = location_encoder.transform([location])[0]

    season_encoded = season_encoder.transform([season])[0]

    # Create dataframe
    input_data = pd.DataFrame({

        'Brand': [brand_encoded],

        'Location': [location_encoded],

        'Gross Sales': [gross_sales],

        'Total Sales': [total_sales],

        'Ad_Spend': [ad_spend],

        'Order Count': [order_count],

        'Return Amount': [return_amount],

        'Season': [season_encoded],

        'Month': [month],

        'Year': [year]
    })

    # Predict
    prediction = model.predict(input_data)

    # Display prediction
    st.success(
        f"Predicted Net Sales: ₹ {prediction[0]:,.2f}"
    )