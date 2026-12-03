---
title: "会社のページの番号を一覧にする"
description: "TEL と FAX の番号を拾い、表記の違う重複を除きます。"
demo: company-page
category: text
order: 3
uses: [extract, digits]
---

## しくみ

ページには、同じ番号が国内向けと国際形式で2回書かれていることがよくあります。`digits` をキーにすると、1つの番号を1回だけ残せます。

`extract` は TEL と FAX を区別しません。区別が必要なら、番号の直前の言葉を自分のコードで読みます。

## 各言語で

::code-group

```js [Node.js]
import { extract } from "@kurashina-design/moshimoshi";

// The contact section of a company page. The same number appears twice in different notations.
const page = `本社 TEL 03-5253-8111 / FAX 03-5253-8112
From overseas: +81-3-5253-8111
福岡支店 TEL 092-513-5612`;

const unique = new Map();
for (const number of extract(page)) unique.set(number.digits, number);
for (const number of unique.values()) console.log(number.national);
```

```python [Python]
from moshimoshi import extract

# The contact section of a company page. The same number appears twice in different notations.
page = """本社 TEL 03-5253-8111 / FAX 03-5253-8112
From overseas: +81-3-5253-8111
福岡支店 TEL 092-513-5612"""

unique = {number.digits: number for number in extract(page)}
for number in unique.values():
    print(number.national)
```

```java [Java]
import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;
import java.util.LinkedHashMap;
import java.util.Map;

// The contact section of a company page. The same number appears twice in different notations.
String page = "本社 TEL 03-5253-8111 / FAX 03-5253-8112\n"
    + "From overseas: +81-3-5253-8111\n"
    + "福岡支店 TEL 092-513-5612";

Map<String, NormalizedPhoneNumber> unique = new LinkedHashMap<>();
for (NormalizedPhoneNumber number : PhoneNumbers.extract(page)) unique.put(number.getDigits(), number);
for (NormalizedPhoneNumber number : unique.values()) System.out.println(number.getNational());
```

::

出力:

```text
03-5253-8111
03-5253-8112
092-513-5612
```
