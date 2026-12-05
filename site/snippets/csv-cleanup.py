from japan_phone import normalize

# Rows of a CSV file with a phone column. Rows that cannot be cleaned keep their value and are flagged.
rows = [["1", "03(5253)8111"], ["2", "090 1234 5678"], ["3", "03-1234-5678"], ["4", "TEL:092-513-5612"]]

print("id,phone,status")
for row_id, phone in rows:
    number = normalize(phone)
    print(",".join([row_id, number.national if number else phone, "ok" if number else "check"]))
