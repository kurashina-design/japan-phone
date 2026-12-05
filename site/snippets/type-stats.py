from japan_phone import normalize

numbers = [
    "090-1234-5678", "080-1000-0000", "03-5253-8111", "092-513-5612", "050-3818-1250",
    "0120-123-456", "0800-123-4567", "0570-123-456", "03-1234-5678",
]

counts = {}
for value in numbers:
    number = normalize(value)
    kind = number.type if number else "invalid"
    counts[kind] = counts.get(kind, 0) + 1
for kind in sorted(counts):
    print(kind, counts[kind])
