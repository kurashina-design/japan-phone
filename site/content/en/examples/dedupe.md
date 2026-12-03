---
title: "Find duplicates written differently"
description: "Group entries that are the same number in different notations."
demo: dedupe
category: data
order: 2
uses: [normalize]
---

## How it works

`03-5253-8111`, `０３－５２５３－８１１１`, `(03)5253-8111`, and `+81-3-5253-8111` are one number. Group by the normalized value to find duplicate customers or contacts.

Entries that are not valid keep their original text as the key, so they stay visible for a person to check.

## In each language

::code-group

```js [Node.js]
import { normalize } from "@kurashina-design/moshimoshi";

// A customer list where the same numbers were typed in different ways.
const entries = ["03-5253-8111", "０３－５２５３－８１１１", "(03)5253-8111", "+81-3-5253-8111", "090-1234-5678", "09012345678"];

const counts = new Map();
for (const entry of entries) {
  const key = normalize(entry)?.national ?? entry;
  counts.set(key, (counts.get(key) ?? 0) + 1);
}
for (const [number, count] of counts) console.log(`${number}: ${count}`);
```

```python [Python]
from moshimoshi import normalize

# A customer list where the same numbers were typed in different ways.
entries = ["03-5253-8111", "０３－５２５３－８１１１", "(03)5253-8111", "+81-3-5253-8111", "090-1234-5678", "09012345678"]

counts = {}
for entry in entries:
    number = normalize(entry)
    key = number.national if number else entry
    counts[key] = counts.get(key, 0) + 1
for number, count in counts.items():
    print(f"{number}: {count}")
```

```java [Java]
import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;
import java.util.LinkedHashMap;
import java.util.Map;

// A customer list where the same numbers were typed in different ways.
String[] entries = {"03-5253-8111", "０３－５２５３－８１１１", "(03)5253-8111", "+81-3-5253-8111", "090-1234-5678", "09012345678"};

Map<String, Integer> counts = new LinkedHashMap<>();
for (String entry : entries) {
  String key = PhoneNumbers.normalize(entry).map(NormalizedPhoneNumber::getNational).orElse(entry);
  counts.put(key, counts.getOrDefault(key, 0) + 1);
}
for (Map.Entry<String, Integer> count : counts.entrySet()) {
  System.out.println(count.getKey() + ": " + count.getValue());
}
```

::

Output:

```text
03-5253-8111: 4
090-1234-5678: 2
```
