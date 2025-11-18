# DAY 1 – URL Risk Scorer (Version 0.1)
# Using only Python basics: strings, variables, expressions

# URL da analizzare
url = "http://login-paypal-security-check.example.com/update"

# Feature 1: lunghezza
url_length = len(url)

# Feature 2: presenza di parole sospette
keywords = ["login", "verify", "update", "secure", "paypal"]
keyword_hits = 0

for word in keywords:
    if word in url.lower():
        keyword_hits += 1

# Feature 3: presenza di '-' che spesso indica phishing
dash_count = url.count("-")

# Feature 4: protocollo (http è più sospetto)
is_https = url.startswith("https")

# Calcolo punteggio rischi
risk_score = (url_length / 10) + (keyword_hits * 15) + (dash_count * 5)
if not is_https:
    risk_score += 20

# Output finale
print("URL:", url)
print("URL length:", url_length)
print("Suspicious keywords found:", keyword_hits)
print("Number of dashes:", dash_count)
print("Uses HTTPS:", is_https)
print("\n>>> Estimated Risk Score:", risk_score)
