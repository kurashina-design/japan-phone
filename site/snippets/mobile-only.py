from japan_phone import normalize

# An SMS sign-in form accepts voice mobile numbers only.
for value in ["090-1234-5678", "070-1000-0000", "03-5253-8111", "050-1234-5678", "0120-123-456"]:
    number = normalize(value)
    verdict = "send a code by SMS" if number and number.type == "mobile" else "ask for a mobile number"
    print(f"{value} ({number.type}): {verdict}")
