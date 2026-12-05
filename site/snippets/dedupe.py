from japan_phone import normalize

# A customer list where the same numbers were typed in different ways.
entries = ["03-5253-8111", "０３－５２５３－８１１１", "(03)5253-8111", "+81-3-5253-8111", "090-1234-5678", "09012345678"]

counts = {}
for entry in entries:
    number = normalize(entry)
    key = number.national if number else entry
    counts[key] = counts.get(key, 0) + 1
for number, count in counts.items():
    print(f"{number}: {count}")
