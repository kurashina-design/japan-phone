---
title: "存在しえない番号を断る"
description: "番号計画や総務省の表にない番号は不正と判定します。"
demo: plan-check
category: rules
order: 1
uses: [isValid]
---

## しくみ

moshimoshi は、番号計画と、総務省の市内局番の表に沿って判定します。

- 固定電話の番号帯は、総務省の表に「使用中」か「未使用」として載っている必要があります。
- `03-1234-5678`、`092-123-4567`、`0123-00-0000` の番号帯は、どれも表に載っていません。表には、市外局番の直後が `0` や `1` の番号帯が1つもありません。

libphonenumber は、この3つをどれも妥当な固定電話の番号と判定します。2026年12月の比較では、総務省の表にない 27,113 ブロックを妥当と判定し、そのうち 11,749 ブロックは、市外局番の直後が `0` か `1` でした。

## 各言語で

::code-group

```js [Node.js]
import { isValid } from "@kurashina-design/moshimoshi";

// Every fixed-line block must be in the MIC tables of local exchange codes.
for (const input of ["03-5253-8111", "03-1234-5678", "092-513-5612", "092-123-4567", "0123-00-0000"]) {
  console.log(input, isValid(input) ? "valid" : "invalid");
}
```

```python [Python]
from moshimoshi import is_valid

# Every fixed-line block must be in the MIC tables of local exchange codes.
for value in ["03-5253-8111", "03-1234-5678", "092-513-5612", "092-123-4567", "0123-00-0000"]:
    print(value, "valid" if is_valid(value) else "invalid")
```

```java [Java]
import jp.kurashina.moshimoshi.PhoneNumbers;

// Every fixed-line block must be in the MIC tables of local exchange codes.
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
