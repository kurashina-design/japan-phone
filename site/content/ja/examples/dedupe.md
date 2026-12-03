---
title: "表記の違う重複を見つける"
description: "表記は違っても同じ番号の記録をまとめます。"
demo: dedupe
category: data
order: 2
uses: [normalize]
---

## しくみ

`03-5253-8111`、`０３－５２５３－８１１１`、`(03)5253-8111`、`+81-3-5253-8111` は、どれも同じ番号です。正規化した値でまとめると、重複した顧客や連絡先が見つかります。

不正な記録は、元の文字をそのままキーにします。人が確かめられるように残すためです。

## 各言語で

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

出力:

```text
03-5253-8111: 4
090-1234-5678: 2
```
