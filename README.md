# 🛡️ Real-Time Phishing URL Detection System using XGBoost & WHOIS

![Python](https://img.shields.io/badge/Python-3.13-blue.svg)
![XGBoost](https://img.shields.io/badge/Machine%20Learning-XGBoost-orange)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B.svg)
![Status](https://img.shields.io/badge/Status-Completed-success.svg)

## 📌 Project Overview
This repository contains the source code for my Senior Capstone Project: **A Real-Time Phishing Detection System**. 

The primary goal of this project is to overcome the limitations of traditional, static blacklist-based security systems by utilizing Machine Learning to analyze and predict the legitimacy of a URL in real-time. By transitioning from a static 30-feature dataset to a highly optimized 10-feature real-time extraction engine, the system successfully bridges the gap between theoretical accuracy and practical, real-world deployment.

## ✨ Key Features
* **Advanced Machine Learning Engine:** Utilizes the **XGBoost Classifier**, optimized via `GridSearchCV`, achieving a high test accuracy of **~97%**.
* **Dynamic Feature Extraction:** Moves beyond static string analysis by integrating the `python-whois` library to fetch real-time network data (DNS Record Validity and Domain Age).
* **Engineering Optimization:** Reduced a heavy 30-feature offline dataset down to **10 critical features** (8 static + 2 dynamic) to enable lightning-fast live URL predictions without sacrificing accuracy.
* **Interactive Dashboard:** Features a clean, responsive, and user-friendly web interface built with **Streamlit**.

## 🏗️ System Architecture
The application is built on a decoupled architecture for maximum efficiency:
1. **Frontend (`app.py`):** Streamlit UI where the user inputs the target URL.
2. **Prediction Logic (`predict.py`):** The backend engine that instantly parses 8 static lexical features (e.g., URL length, @ symbol, subdomains) and executes network requests for 2 dynamic features (Domain Age & DNS).
3. **ML Model (`train_model.py`):** The offline training script that handles data ingestion, XGBoost hyperparameter tuning, and model serialization (`.pkl`).

## 🚀 Installation & Usage

### Prerequisites
Ensure you have Python 3.8+ installed on your machine.

### 1. Clone the Repository
```bash
git clone [https://github.com/your-username/real-time-phishing-detector.git](https://github.com/your-username/real-time-phishing-detector.git)
cd real-time-phishing-detector
2. Install Dependencies
It is recommended to use a virtual environment. Install the required libraries:

Bash
pip install pandas numpy scikit-learn xgboost streamlit python-whois joblib
3. Train the Model (Crucial First Step)
Before running the web app, you must train the XGBoost model on your local machine to generate the .pkl file.

Bash
cd src
python train_model.py
Wait for the script to finish and display "Best model saved: phishing_model_optimized.pkl".

4. Run the Web Application
Once the model is trained and saved, launch the Streamlit interface:

Bash
streamlit run app.py
The application will open automatically in your default web browser at http://localhost:8501.

📁 Project Structure
Plaintext
real-time-phishing-detector/
│
├── data/
│   └── phishing.csv                     # The raw dataset
│
├── src/
│   ├── train_model.py                   # Model training and optimization script
│   ├── predict.py                       # Feature extraction (Regex + WHOIS) script
│   ├── app.py                           # Streamlit Web UI
│   └── phishing_model_optimized.pkl     # Serialized XGBoost model (generated after training)
│
└── README.md                            # Project documentation
🔬 The Engineering Trade-off (30 vs. 10 Features)
A major challenge in this project was balancing model accuracy with real-time processing speed. The original dataset contained 30 features, which would require heavy HTML scraping and cause severe latency in a live environment.

To solve this, I engineered a highly curated subset of 10 critical features:

8 Static Features: Instantly parsed via string manipulation.

2 Dynamic Features: Fetched via real-time WHOIS queries. Since phishing domains are typically short-lived, penalizing domains younger than 365 days or those lacking DNS records allowed the XGBoost model to maintain a ~97% accuracy rate while analyzing URLs in under 2 seconds.

👨‍💻 Author
Emir Bozkurt * Senior Computer Engineering Student, Istinye University

Capstone Project II

Disclaimer: This project was developed for educational and academic purposes only.
