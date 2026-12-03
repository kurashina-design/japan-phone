---
title: "Accept pasted labels and notes"
description: "Take the main number from lines like "TEL：03-5253-8111（代表）"."
demo: paste-labels
category: forms
order: 2
uses: [normalize]
---

## How it works

People paste numbers with their surroundings. `normalize` removes what commonly comes with a single number:

- a leading label: `TEL:`, `FAX:`, `電話:`, `電話番号:`, in half or full width;
- a trailing note: `（代表）`, `（代）`, `（直通）`, or an extension written with `内線`.

The result holds the main number only; the extension is not kept. Anything else around the number makes the input invalid. To find numbers in free text, use `extract`.

## In each language

::code-group

```js [Node.js]
import { normalize } from "@kurashina-design/moshimoshi";

// Lines copied from web pages and email signatures.
const pasted = [
  "TEL：03-5253-8111（代表）",
  "電話番号：03-5253-8111（内線２１‐２１４）",
  "Ｔｅｌ： （092（513）5612） （直通）",
];
for (const line of pasted) console.log(normalize(line)?.national);
```

```python [Python]
from moshimoshi import normalize

# Lines copied from web pages and email signatures.
pasted = [
    "TEL：03-5253-8111（代表）",
    "電話番号：03-5253-8111（内線２１‐２１４）",
    "Ｔｅｌ： （092（513）5612） （直通）",
]
for line in pasted:
    print(normalize(line).national)
```

```java [Java]
import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

// Lines copied from web pages and email signatures.
String[] pasted = {
  "TEL：03-5253-8111（代表）",
  "電話番号：03-5253-8111（内線２１‐２１４）",
  "Ｔｅｌ： （092（513）5612） （直通）",
};
for (String line : pasted) {
  System.out.println(PhoneNumbers.normalize(line).map(NormalizedPhoneNumber::getNational).orElse(null));
}
```

::

Output:

```text
03-5253-8111
03-5253-8111
092-513-5612
```
