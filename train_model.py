import pandas as pd
import numpy as np
import os
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.metrics import accuracy_score
from xgboost import XGBClassifier
import joblib

# 1. LOCATE THE FILE
if os.path.exists("../data/phishing.csv"):
    file_path = "../data/phishing.csv"
elif os.path.exists("data/phishing.csv"):
    file_path = "data/phishing.csv"
elif os.path.exists("phishing.csv"):
    file_path = "phishing.csv"
else:
    print("❌ ERROR: 'phishing.csv' file not found!")
    exit()

print(f"✅ File found: {file_path}")
df = pd.read_csv(file_path)
df.columns = df.columns.str.strip()

# 2. FEATURE SELECTION (10 Features)
https_col = 'HTTPS_token' if 'HTTPS_token' in df.columns else 'SSLfinal_State'
age_col = 'age_of_domain' if 'age_of_domain' in df.columns else 'Domain_registeration_length'

selected_columns = [
    'having_IP_Address',
    'URL_Length',
    'Shortining_Service',
    'having_At_Symbol',
    'double_slash_redirecting',
    'Prefix_Suffix',
    'having_Sub_Domain',
    https_col,
    'DNSRecord',
    age_col,
    'Result'
]

try:
    df = df[selected_columns]
except KeyError as e:
    print(f"❌ ERROR: Column mismatch in CSV: {e}")
    print("Available columns:", df.columns.tolist())
    exit()

print(f"✅ Filtered Data Shape (10 features + 1 target): {df.shape}")

X = df.drop(columns=['Result'])
y = df['Result']

# Convert targets (-1 to 0 for XGBoost)
unique_targets = y.unique()
if -1 in unique_targets:
    y = y.replace(-1, 0)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. MODEL TRAINING
param_grid = {
    'n_estimators': [50, 100, 200],
    'learning_rate': [0.01, 0.1, 0.2],
    'max_depth': [3, 5, 7],
    'subsample': [0.8, 1.0],
    'colsample_bytree': [0.8, 1.0]
}

print("⚙️  Searching for best parameters (GridSearchCV)...")
xgb = XGBClassifier(random_state=42, eval_metric='logloss')
grid_search = GridSearchCV(estimator=xgb, param_grid=param_grid, cv=3, n_jobs=-1, verbose=2)
grid_search.fit(X_train, y_train)

# 4. RESULTS & SAVING
best_model = grid_search.best_estimator_
y_pred = best_model.predict(X_test)
acc = accuracy_score(y_test, y_pred)

print("\n" + "="*40)
print(f"🏆 BEST PARAMETERS FOUND: {grid_search.best_params_}")
print(f"✅ Test Set Accuracy: {acc*100:.2f}%")
print("="*40 + "\n")

joblib.dump(best_model, "phishing_model_optimized.pkl")
print("💾 Best model saved: phishing_model_optimized.pkl")