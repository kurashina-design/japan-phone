from japan_phone import normalize

# Values typed into a phone number field.
for value in ["03-5253-8111", "０３（５２５３）８１１１", "090--1234-5678", "03-1234-5678"]:
    number = normalize(value)
    print(f"ok: {number.national}" if number else f"error: {value}")
