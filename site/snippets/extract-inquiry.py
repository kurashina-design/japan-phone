from japan_phone import extract

# A message from a contact form.
message = "お世話になっております。日中は090-1234-5678、夜は自宅の092-513-5612までご連絡ください。"

for number in extract(message):
    print(number.type, number.national)
