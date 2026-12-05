from japan_phone import normalize

# SMS gateways and CRMs usually expect E.164. libphonenumber reads the same form.
for value in ["090-1234-5678", "03-5253-8111", "050-3818-1250", "0120-123-456"]:
    print(value, "->", normalize(value).international or "(domestic only)")
