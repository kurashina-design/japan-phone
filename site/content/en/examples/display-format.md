---
title: "Store digits, show hyphens"
description: "Format stored digits with the groups from the numbering table."
demo: display-format
category: data
order: 1
uses: [normalize, national]
---

## How it works

Many systems store numbers as digits only. To show them, call `normalize` on the digits and use `national`.

You cannot place the hyphens by counting digits. `0499823111` is `04998-2-3111` and `0942210000` is `0942-21-0000`: the length of the area code depends on the number. moshimoshi reads it from the MIC tables.

## In each language

::code-group

```js [Node.js]
import { normalize } from "@kurashina-design/moshimoshi";

// Store only the digits, and add the hyphens when you show the number.
// The groups come from the numbering table: you cannot place them by counting digits.
for (const digits of ["0352538111", "0499823111", "0942210000", "0570123456", "0120950178"]) {
  console.log(digits, "->", normalize(digits).national);
}
```

```python [Python]
from moshimoshi import normalize

# Store only the digits, and add the hyphens when you show the number.
# The groups come from the numbering table: you cannot place them by counting digits.
for digits in ["0352538111", "0499823111", "0942210000", "0570123456", "0120950178"]:
    print(digits, "->", normalize(digits).national)
```

```java [Java]
import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

// Store only the digits, and add the hyphens when you show the number.
// The groups come from the numbering table: you cannot place them by counting digits.
for (String digits : new String[] {"0352538111", "0499823111", "0942210000", "0570123456", "0120950178"}) {
  System.out.println(digits + " -> " + PhoneNumbers.normalize(digits).get().getNational());
}
```

::

Output:

```text
0352538111 -> 03-5253-8111
0499823111 -> 04998-2-3111
0942210000 -> 0942-21-0000
0570123456 -> 0570-123-456
0120950178 -> 0120-950-178
```
