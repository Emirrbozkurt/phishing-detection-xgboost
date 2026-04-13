import streamlit as st
import pandas as pd
import time
from predict import predict_url, extract_features

st.set_page_config(page_title="Phishing URL Detector", page_icon="🛡️", layout="centered")

st.image("https://cdn-icons-png.flaticon.com/512/2092/2092663.png", width=80)
st.title("🛡️ Phishing URL Detection System")
st.markdown(
    "This system uses Machine Learning (**XGBoost**) and real-time **WHOIS** analysis to detect phishing threats.")
st.markdown("---")

with st.sidebar:
    st.header("ℹ️ About the Project")
    st.info("Developed for Senior Capstone Project.")
    st.write("**Model:** XGBoost Classifier")
    st.write("**Features:** Static URL Analysis + Dynamic DNS/Age Analysis")
    st.markdown("---")
    st.warning("⚠️ For educational purposes only.")

url_input = st.text_input("Enter URL to Analyze:", placeholder="google.com")

if st.button("🚀 Analyze URL", type="primary"):
    if not url_input:
        st.warning("Please enter a URL to proceed!")
    else:
        target_url = "http://" + url_input if not url_input.startswith(("http://", "https://")) else url_input

        with st.spinner("🤖 AI and WHOIS are analyzing the URL..."):
            time.sleep(1)
            try:
                result_text = predict_url(target_url)

                if "SAFE" in result_text:
                    st.success(f"## {result_text}")
                    st.balloons()
                elif "PHISHING" in result_text:
                    st.error(f"## {result_text}")
                else:
                    st.warning(f"## {result_text}")

                st.markdown("---")
                st.subheader("🔍 Feature Analysis Breakdown")

                features = extract_features(target_url)[0]

                # 10 Columns matching the backend
                columns = [
                    'Has IP Address?', 'URL Length', 'Shortening Service?',
                    '@ Symbol?', 'Double Slash Redirect?', 'Hyphen (-) in Domain?',
                    'Subdomain Count', 'HTTPS in Domain?',
                    'Valid DNS Record?', 'Domain Age > 1 Year?'
                ]

                df_features = pd.DataFrame([features], columns=columns)
                st.dataframe(df_features)
                st.caption("*Values: 1 (Safe), 0 (Suspicious), -1 (Phishing)*")

            except Exception as e:
                st.error("An error occurred during analysis!")
                st.code(e)