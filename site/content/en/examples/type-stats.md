---
title: "Count numbers by type"
description: "See how many entries are mobile, fixed-line, toll-free, or invalid."
demo: type-stats
category: data
order: 4
uses: [normalize, type]
---

## How it works

Counting by `type` shows the make-up of a contact list: for example, how many customers can receive SMS. Invalid entries are counted separately, so you can see how much needs cleaning.

## In each language

::code-group

```js [Node.js]
import { normalize } from "@kurashina-design/moshimoshi";

const numbers = [
  "090-1234-5678", "080-1000-0000", "03-5253-8111", "092-513-5612", "050-3818-1250",
  "0120-123-456", "0800-123-4567", "0570-123-456", "03-1234-5678",
];

const counts = {};
for (const input of numbers) {
  const type = normalize(input)?.type ?? "invalid";
  counts[type] = (counts[type] ?? 0) + 1;
}
for (const type of Object.keys(counts).sort()) console.log(type, counts[type]);
```

```python [Python]
from moshimoshi import normalize

numbers = [
    "090-1234-5678", "080-1000-0000", "03-5253-8111", "092-513-5612", "050-3818-1250",
    "0120-123-456", "0800-123-4567", "0570-123-456", "03-1234-5678",
]

counts = {}
for value in numbers:
    number = normalize(value)
    kind = number.type if number else "invalid"
    counts[kind] = counts.get(kind, 0) + 1
for kind in sorted(counts):
    print(kind, counts[kind])
```

```java [Java]
import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;
import java.util.Map;
import java.util.TreeMap;

String[] numbers = {
  "090-1234-5678", "080-1000-0000", "03-5253-8111", "092-513-5612", "050-3818-1250",
  "0120-123-456", "0800-123-4567", "0570-123-456", "03-1234-5678",
};

Map<String, Integer> counts = new TreeMap<>();
for (String input : numbers) {
  String type = PhoneNumbers.normalize(input).map(number -> number.getType().getValue()).orElse("invalid");
  counts.put(type, counts.getOrDefault(type, 0) + 1);
}
for (Map.Entry<String, Integer> count : counts.entrySet()) {
  System.out.println(count.getKey() + " " + count.getValue());
}
```

::

Output:

```text
fixed_line 2
invalid 1
ip_phone 1
mobile 2
toll_free 2
unified_number 1
```
