import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(page_title="UPI Fraud Detection", page_icon=":shield:")

# ==========================
# Load model and feature list
# ==========================
MODEL_PATH = "models/random_forest_model.pkl"
FEATURES_PATH = "models/feature_names.pkl"

if not os.path.exists(MODEL_PATH):
    st.error("Model not found. Run 'python src/train_model.py' first to create models/random_forest_model.pkl")
    st.stop()

model = joblib.load(MODEL_PATH)
feature_names = joblib.load(FEATURES_PATH)

st.title("UPI Fraud Detection")
st.write("Enter a transaction below to check whether the model flags it as fraud.")

# ==========================
# Load real V1-V28 patterns from the dataset
# The anonymized V columns carry most of the model's fraud signal, so instead
# of zeroing them out, we sample a real row's pattern (normal or fraud) and
# layer the user's chosen amount/city/app/merchant on top of it.
# ==========================
DATA_PATH = "data/processed/upi_transactions_v2.csv"
v_columns = [f"V{i}" for i in range(1, 29)]

@st.cache_data
def load_v_patterns():
    if not os.path.exists(DATA_PATH):
        return None, None
    df = pd.read_csv(DATA_PATH, usecols=v_columns + ["Class"])
    normal_samples = df[df["Class"] == 0][v_columns]
    fraud_samples = df[df["Class"] == 1][v_columns]
    return normal_samples, fraud_samples

normal_samples, fraud_samples = load_v_patterns()

st.write("---")
pattern_choice = st.radio(
    "Underlying transaction pattern to test",
    ["Typical normal transaction", "Known fraud pattern"],
    help="V1-V28 are anonymized signal columns from the original dataset that carry most of the model's fraud signal. "
         "This picks a real example pattern to combine with the details you enter below.",
)

# ==========================
# User inputs (realistic, human-enterable fields)
# ==========================
col1, col2 = st.columns(2)

with col1:
    amount = st.number_input("Transaction amount (Rs.)", min_value=0.0, value=500.0, step=10.0)
    upi_app = st.selectbox("UPI app", ["PhonePe", "Google Pay", "Paytm", "BHIM", "Amazon Pay"])
    city = st.selectbox("City", ["Mumbai", "Pune", "Delhi", "Bangalore", "Hyderabad", "Chennai"])

with col2:
    merchant = st.selectbox("Merchant", ["Swiggy", "Zomato", "Amazon", "Flipkart", "Myntra", "IRCTC", "BigBasket", "Blinkit"])
    hour = st.slider("Hour of day (0-23)", 0, 23, 14)
    risk_score = st.slider("Risk score (1-100)", 1, 100, 20)

night_transaction = 1 if (hour >= 0 and hour <= 5) else 0

# ==========================
# Build a row matching the model's expected input
# ==========================
def build_input_row():
    if normal_samples is not None:
        source = fraud_samples if pattern_choice == "Known fraud pattern" else normal_samples
        v_row = source.sample(1).iloc[0].to_dict()
    else:
        # Fallback if data/processed/upi_transactions_v2.csv isn't found
        v_row = {col: 0.0 for col in v_columns}

    row = dict(v_row)
    row["Time"] = 0.0
    row["Amount"] = amount
    row["Hour"] = hour
    row["Risk_Score"] = risk_score
    row["Night_Transaction"] = night_transaction
    row["UPI_App"] = upi_app
    row["City"] = city
    row["Merchant"] = merchant

    df = pd.DataFrame([row])
    df = pd.get_dummies(df, columns=["UPI_App", "City", "Merchant"])

    # Add any missing one-hot columns the model expects, then align column order
    for col in feature_names:
        if col not in df.columns:
            df[col] = 0
    df = df[feature_names]
    return df

# ==========================
# Predict
# ==========================
if st.button("Check transaction"):
    input_row = build_input_row()
    prediction = model.predict(input_row)[0]
    probability = model.predict_proba(input_row)[0][1]

    if prediction == 1:
        st.error(f"FLAGGED AS FRAUD  (confidence: {probability:.1%})")
    else:
        st.success(f"Looks safe  (fraud probability: {probability:.1%})")

    with st.expander("See what was sent to the model"):
        st.dataframe(input_row)
