from japan_phone import normalize


# A tel: link dials the same number from inside and outside Japan when it is in international form.
# Toll-free and 0570 numbers have no international form, so their link keeps the domestic digits.
def tel_link(value):
    number = normalize(value)
    if number is None:
        return None
    return f'<a href="tel:{number.international or number.digits}">{number.national}</a>'


for value in ["03-5253-8111", "090-1234-5678", "0120-123-456"]:
    print(tel_link(value))
