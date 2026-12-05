from japan_phone import extract

# Text read from a business card printed in vertical writing, with kanji digits.
card = """株式会社サンプル 営業部
電話 〇三（五二五三）八一一一
携帯 〇九〇－一二三四－五六七八"""

for number in extract(card):
    print(number.national, number.international)
