from japan_phone import is_valid

# Every fixed-line block must be in the MIC tables of local exchange codes.
for value in ["03-5253-8111", "03-1234-5678", "092-513-5612", "092-123-4567", "0123-00-0000"]:
    print(value, "valid" if is_valid(value) else "invalid")
