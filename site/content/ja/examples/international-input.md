---
title: "海外向けの表記を読む"
description: "海外からかけられる種別について、括弧付きの (0) を含む +81 の表記を受け付けます。"
demo: international-input
category: rules
order: 2
uses: [normalize]
---

## しくみ

英語のページでは、番号が `+81-(0)50-3818-1250` や `+81 90-1234-5678` のように書かれます。`normalize` は、固定電話、携帯、050 について `+81` を受け付け、括弧付きの国内用の `0` を除きます。

- 着信課金と 0570 は海外からかけられないので、`+81 120 123 456` は断ります。
- 括弧なしで `0` を残した `+810352538111` は、崩れた表記として断ります。

## 各言語で

::code-group

```js [Node.js]
import { normalize } from "@kurashina-design/moshimoshi";

// Numbers written for callers abroad.
const inputs = ["+81-(0)50-3818-1250", "+81 90-1234-5678", "+81-3-5253-8111", "+81 120 123 456", "+810352538111"];
for (const input of inputs) console.log(input, "->", normalize(input)?.national ?? "rejected");
```

```python [Python]
from moshimoshi import normalize

# Numbers written for callers abroad.
inputs = ["+81-(0)50-3818-1250", "+81 90-1234-5678", "+81-3-5253-8111", "+81 120 123 456", "+810352538111"]
for value in inputs:
    number = normalize(value)
    print(value, "->", number.national if number else "rejected")
```

```java [Java]
import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

// Numbers written for callers abroad.
String[] inputs = {"+81-(0)50-3818-1250", "+81 90-1234-5678", "+81-3-5253-8111", "+81 120 123 456", "+810352538111"};
for (String input : inputs) {
  System.out.println(input + " -> " + PhoneNumbers.normalize(input).map(NormalizedPhoneNumber::getNational).orElse("rejected"));
}
```

::

出力:

```text
+81-(0)50-3818-1250 -> 050-3818-1250
+81 90-1234-5678 -> 090-1234-5678
+81-3-5253-8111 -> 03-5253-8111
+81 120 123 456 -> rejected
+810352538111 -> rejected
```
