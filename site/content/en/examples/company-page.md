---
title: "List the numbers on a company page"
description: "Find TEL and FAX numbers and drop duplicates written in other notations."
demo: company-page
category: text
order: 3
uses: [extract, digits]
---

## How it works

A page often shows the same number twice: once for domestic callers and once in international form. Use `digits` as the key to keep each number once.

`extract` does not tell TEL from FAX. When you need that, read the words just before each number in your own code.

## In each language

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

Output:

```text
03-5253-8111
03-5253-8112
092-513-5612
```
