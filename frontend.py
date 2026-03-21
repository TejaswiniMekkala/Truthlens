import streamlit as st
import requests

# Backend API URL
API_URL = "https://truthlens-api-owob.onrender.com/verify_claim"

st.set_page_config(page_title="TruthLens", layout="centered")

st.title("TruthLens — Reality Verification System")

# Session state for history
if "history" not in st.session_state:
    st.session_state.history = []

# Input box
claim = st.text_area("Enter a claim to verify:")

# Analyze button
if st.button("Analyze"):
    if claim.strip() == "":
        st.warning("Please enter a claim.")
    else:
        with st.spinner("Analyzing..."):
            try:
                response = requests.post(API_URL, json={"claim": claim})
                data = response.json()

                # Save history
                st.session_state.history.append({
                    "claim": claim,
                    "result": data
                })

                # Display results
                st.subheader("📊 Result")

                # Truth Score
                st.write("### Truth Score")
                st.progress(data["truth_score"])

                st.write(f"Score: **{data['truth_score']}**")

                # Risk Level
                st.write("### Risk Level")
                st.success(data["risk_level"].upper())

                # Explanation
                st.write("### Explanation")
                st.info(data["explanation"])

                # Signals
                st.write("### Signals")

                col1, col2, col3 = st.columns(3)

                col1.metric("Evidence", data["signals"]["evidence_score"])
                col2.metric("Source Trust", data["signals"]["source_trust"])
                col3.metric("Language", data["signals"]["language_pattern"])

            except Exception as e:
                st.error("Error connecting to backend")

# History section
st.write("---")
st.subheader("History")

for item in reversed(st.session_state.history):
    st.write(f"**Claim:** {item['claim']}")
    st.write(f"→ Score: {item['result']['truth_score']} | Risk: {item['result']['risk_level']}")
    st.write("---")