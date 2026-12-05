from japan_phone import normalize

# Store only the digits, and add the hyphens when you show the number.
# The groups come from the numbering table: you cannot place them by counting digits.
for digits in ["0352538111", "0499823111", "0942210000", "0570123456", "0120950178"]:
    print(digits, "->", normalize(digits).national)
