from japan_phone import extract

# The contact section of a company page. The same number appears twice in different notations.
page = """本社 TEL 03-5253-8111 / FAX 03-5253-8112
From overseas: +81-3-5253-8111
福岡支店 TEL 092-513-5612"""

unique = {number.digits: number for number in extract(page)}
for number in unique.values():
    print(number.national)
