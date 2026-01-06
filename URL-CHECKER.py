import re

def check_url_safety(url):
    score = 0
    reasons = []

    # Rule 1: HTTPS check
    if url.startswith("https://"):
        score += 1
    else:
        reasons.append("URL does not use HTTPS")

    # Rule 2: IP address in URL
    if re.search(r"\d+\.\d+\.\d+\.\d+", url):
        reasons.append("URL contains an IP address")

    # Rule 3: Suspicious keywords
    suspicious_words = ["login", "verify", "update", "secure", "bank", "free"]
    for word in suspicious_words:
        if word in url.lower():
            reasons.append(f"Suspicious keyword found: '{word}'")
            break

    # Rule 4: URL length
    if len(url) > 75:
        reasons.append("URL is unusually long")

    return score, reasons


url = input("Enter a URL to check: ")
score, issues = check_url_safety(url)

print("\n--- URL Safety Report ---")

if score >= 1 and len(issues) == 0:
    print("✅ This URL appears to be safe.")
else:
    print("⚠️ This URL may be suspicious.")
    for issue in issues:
        print("-", issue)
