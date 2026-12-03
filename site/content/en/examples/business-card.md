---
title: "Read a business card in kanji digits"
description: "Find numbers written with 〇一二三, as on vertical business cards."
demo: business-card
category: text
order: 2
uses: [extract]
---

## How it works

Vertical text writes numbers with kanji digits: `〇三（五二五三）八一一一`. `extract` reads the single-digit kanji `〇一二三四五六七八九`, full-width digits, and full-width brackets and dashes.

Written numbers with place values, such as `三千` or `十`, are not phone numbers and are not read.

libphonenumber does not read kanji digits; this is one of the differences.

## In each language

::code-group

```js [Node.js]
import { extract } from "@kurashina-design/moshimoshi";

// Text read from a business card printed in vertical writing, with kanji digits.
const card = `株式会社サンプル 営業部
電話 〇三（五二五三）八一一一
携帯 〇九〇－一二三四－五六七八`;

for (const number of extract(card)) console.log(number.national, number.international);
```

```python [Python]
from moshimoshi import extract

# Text read from a business card printed in vertical writing, with kanji digits.
card = """株式会社サンプル 営業部
電話 〇三（五二五三）八一一一
携帯 〇九〇－一二三四－五六七八"""

for number in extract(card):
    print(number.national, number.international)
```

```java [Java]
import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

// Text read from a business card printed in vertical writing, with kanji digits.
String card = "株式会社サンプル 営業部\n"
    + "電話 〇三（五二五三）八一一一\n"
    + "携帯 〇九〇－一二三四－五六七八";

for (NormalizedPhoneNumber number : PhoneNumbers.extract(card)) {
  System.out.println(number.getNational() + " " + number.getInternational().orElse(null));
}
```

::

Output:

```text
03-5253-8111 +81352538111
090-1234-5678 +819012345678
```
