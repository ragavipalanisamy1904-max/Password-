import re

email = input("Enter email content: ").lower()

risk_score = 0
warnings = []

urgent_words = ["urgent", "immediately", "act now", "suspended", "blocked"]
sensitive_words = ["password", "otp", "bank details", "credit card"]
link_pattern = r"https?://\S+|www\.\S+"

if any(word in email for word in urgent_words):
    warnings.append("Urgent language detected")
    risk_score += 1

if any(word in email for word in sensitive_words):
    warnings.append("Sensitive information request detected")
    risk_score += 1

if re.search(link_pattern, email):
    warnings.append("Email contains a link")
    risk_score += 1

print("\n--- Email Risk Analysis ---")

if warnings:
    for warning in warnings:
        print("-", warning)
else:
    print("No suspicious patterns detected.")

if risk_score >= 2:
    print("\nRisk Level: HIGH")
elif risk_score == 1:
    print("\nRisk Level: MEDIUM")
else:
    print("\nRisk Level: LOW")

print("Risk Score:", risk_score, "/3")
