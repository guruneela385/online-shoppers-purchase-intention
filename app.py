import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("model.pkl")

# Columns used during training
model_columns = model.feature_names_in_

st.set_page_config(page_title="Online Shopper Purchase Prediction", layout="centered")

st.title("🛒 Online Shopper Purchase Prediction")

st.write(
"""
This tool predicts whether a visitor will likely purchase a product based on their browsing behavior.
Fill in the browsing session details below.
"""
)

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    Administrative = st.number_input(
        "Administrative Pages",
        min_value=0.0,
        help="Number of admin-related pages visited (login, account settings, checkout etc.)"
    )

    Administrative_Duration = st.number_input(
        "Administrative Duration (seconds)",
        min_value=0.0,
        help="Time spent on administrative pages"
    )

    Informational = st.number_input(
        "Informational Pages",
        min_value=0.0,
        help="Pages like FAQ, About Us, Shipping policies"
    )

    Informational_Duration = st.number_input(
        "Informational Duration (seconds)",
        min_value=0.0,
        help="Time spent reading informational pages"
    )

    ProductRelated = st.number_input(
        "Product Pages Viewed",
        min_value=0.0,
        help="Number of product pages viewed"
    )

with col2:
    ProductRelated_Duration = st.number_input(
        "Product Page Duration (seconds)",
        min_value=0.0,
        help="Time spent viewing product pages"
    )

    BounceRates = st.slider(
        "Bounce Rate",
        0.0, 1.0, 0.05,
        help="Probability that a visitor leaves immediately after opening the page"
    )

    ExitRates = st.slider(
        "Exit Rate",
        0.0, 1.0, 0.10,
        help="Probability that the visitor exits the website from a page"
    )

    PageValues = st.number_input(
        "Page Value",
        min_value=0.0,
        help="Estimated value of the pages viewed by the user"
    )

    SpecialDay = st.slider(
        "Special Day Score",
        0.0, 1.0, 0.0,
        help="Closeness to special shopping days like Black Friday or Christmas"
    )

st.markdown("---")

if st.button("Predict Purchase Probability"):

    input_df = pd.DataFrame([[0]*len(model_columns)], columns=model_columns)

    if "Administrative" in input_df.columns:
        input_df["Administrative"] = Administrative

    if "Administrative_Duration" in input_df.columns:
        input_df["Administrative_Duration"] = Administrative_Duration

    if "Informational" in input_df.columns:
        input_df["Informational"] = Informational

    if "Informational_Duration" in input_df.columns:
        input_df["Informational_Duration"] = Informational_Duration

    if "ProductRelated" in input_df.columns:
        input_df["ProductRelated"] = ProductRelated

    if "ProductRelated_Duration" in input_df.columns:
        input_df["ProductRelated_Duration"] = ProductRelated_Duration

    if "BounceRates" in input_df.columns:
        input_df["BounceRates"] = BounceRates

    if "ExitRates" in input_df.columns:
        input_df["ExitRates"] = ExitRates

    if "PageValues" in input_df.columns:
        input_df["PageValues"] = PageValues

    if "SpecialDay" in input_df.columns:
        input_df["SpecialDay"] = SpecialDay

    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1] * 100

    st.markdown("### Prediction Result")

    if prediction == 1:
        st.success("User is likely to make a purchase")
    else:
        st.error("User is unlikely to purchase")

    st.info(f"Purchase Probability: {probability:.2f}%")
