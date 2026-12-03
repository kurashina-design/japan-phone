---
title: "存在しえない番号を断る"
description: "番号計画に反する番号や、総務省の表にない番号は不正と判定します。"
demo: plan-check
category: rules
order: 1
uses: [isValid]
---

## しくみ

moshimoshi は、番号計画と、総務省の市内局番の表に沿って判定します。

- 市内局番は `2`〜`9` で始まります。`03-1234-5678` と `092-123-4567` はこの決まりに反します。
- 固定電話の番号帯は、総務省の表に「使用中」か「未使用」として載っている必要があります。`0123-00-0000` は載っていません。

libphonenumber は、この3つをどれも妥当な固定電話の番号と判定します。2026年12月の比較では、総務省の表にない 27,113 ブロックを妥当と判定し、そのうち 11,749 ブロックは番号計画に反していました。

## 各言語で

::code-group

```js [Node.js]
import { isValid } from "@kurashina-design/moshimoshi";

// A local exchange code never starts with 0 or 1, and every block must be in the MIC tables.
for (const input of ["03-5253-8111", "03-1234-5678", "092-513-5612", "092-123-4567", "0123-00-0000"]) {
  console.log(input, isValid(input) ? "valid" : "invalid");
}
```

```python [Python]
from moshimoshi import is_valid

# A local exchange code never starts with 0 or 1, and every block must be in the MIC tables.
for value in ["03-5253-8111", "03-1234-5678", "092-513-5612", "092-123-4567", "0123-00-0000"]:
    print(value, "valid" if is_valid(value) else "invalid")
```

```java [Java]
import jp.kurashina.moshimoshi.PhoneNumbers;

// A local exchange code never starts with 0 or 1, and every block must be in the MIC tables.
for (String input : new String[] {"03-5253-8111", "03-1234-5678", "092-513-5612", "092-123-4567", "0123-00-0000"}) {
  System.out.println(input + " " + (PhoneNumbers.isValid(input) ? "valid" : "invalid"));
}
```

::

出力:

```text
03-5253-8111 valid
03-1234-5678 invalid
092-513-5612 valid
092-123-4567 invalid
0123-00-0000 invalid
```
