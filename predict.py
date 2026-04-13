import joblib
import numpy as np
from urllib.parse import urlparse
import re
import os
import whois
from datetime import datetime

# Load the 10-feature model
if os.path.exists("phishing_model_optimized.pkl"):
    model = joblib.load("phishing_model_optimized.pkl")
else:
    print("❌ ERROR: 'phishing_model_optimized.pkl' not found.")
    exit()


def extract_features(url):
    features = []
    parsed_url = urlparse(url)

    # 1. IP Address
    ip_pattern = r'(([01]?\d\d?|2[0-4]\d|25[0-5])\.([01]?\d\d?|2[0-4]\d|25[0-5])\.([01]?\d\d?|2[0-4]\d|25[0-5])\.([01]?\d\d?|2[0-4]\d|25[0-5])\/)|'
    features.append(-1 if re.search(ip_pattern, url) else 1)

    # 2. URL Length
    length = len(url)
    features.append(1 if length < 54 else (0 if 54 <= length <= 75 else -1))

    # 3. Shortening Service
    shorteners = r"bit\.ly|goo\.gl|shorte\.st|tinyurl|ow\.ly|t\.co|is\.gd|cli\.gs|yfrog\.com|migre\.me"
    features.append(-1 if re.search(shorteners, url) else 1)

    # 4. @ Symbol
    features.append(-1 if '@' in url else 1)

    # 5. Double Slash Redirect
    features.append(-1 if url.rfind('//') > 7 else 1)

    # 6. Prefix_Suffix (-)
    features.append(-1 if '-' in parsed_url.netloc else 1)

    # 7. Sub Domains
    domain = parsed_url.netloc.replace("www.", "")
    dot_count = domain.count('.')
    features.append(1 if dot_count == 1 else (0 if dot_count == 2 else -1))

    # 8. HTTPS Token
    features.append(-1 if 'https' in parsed_url.netloc else 1)

    # 9. DNS Record & 10. Domain Age (Using whois)
    dns_record = 1
    age_of_domain = 1

    try:
        domain_info = whois.whois(domain)
        if domain_info.domain_name is None:
            dns_record = -1
            age_of_domain = -1
        else:
            creation_date = domain_info.creation_date
            if type(creation_date) is list:
                creation_date = creation_date[0]

            if creation_date:
                age = (datetime.now() - creation_date).days
                age_of_domain = -1 if age < 365 else 1
            else:
                age_of_domain = -1
    except Exception:
        dns_record = -1
        age_of_domain = -1

    features.extend([dns_record, age_of_domain])
    return np.array(features).reshape(1, -1)


def predict_url(url):
    features = extract_features(url)
    prediction = model.predict(features)[0]

    if prediction == 0:
        return "⚠️ PHISHING DETECTED!"
    elif prediction == 1:
        return "✅ SAFE URL"
    else:
        return "❓ SUSPICIOUS URL"