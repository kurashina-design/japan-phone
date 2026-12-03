---
title: "漢数字の名刺を読む"
description: "縦書きの名刺のように、〇一二三で書かれた番号を拾います。"
demo: business-card
category: text
order: 2
uses: [extract]
---

## しくみ

縦書きでは、番号を `〇三（五二五三）八一一一` のように漢数字で書きます。`extract` は、1桁ずつの漢数字 `〇一二三四五六七八九`、全角の数字、全角の括弧やハイフンを読みます。

`三千` や `十` のように位取りを含む書き方は、電話番号ではないので読みません。

libphonenumber は漢数字を読みません。違いの1つです。

## 各言語で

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

出力:

```text
03-5253-8111 +81352538111
090-1234-5678 +819012345678
```
