from japan_phone import normalize

# Numbers written for callers abroad.
inputs = ["+81-(0)50-3818-1250", "+81 90-1234-5678", "+81-3-5253-8111", "+81 120 123 456", "+810352538111"]
for value in inputs:
    number = normalize(value)
    print(value, "->", number.national if number else "rejected")
