---
title: "携帯番号だけを受け付ける"
description: "種別を見て、SMS を受け取れる番号かを判断します。"
demo: mobile-only
category: forms
order: 3
uses: [normalize, type]
---

## しくみ

結果には必ず `type` があります。`fixed_line`（固定電話）、`mobile`（携帯）、`ip_phone`（050）、`toll_free`（0120・0800）、`unified_number`（0570）のどれかです。

SMS で本人を確かめるフォームなら、`mobile` だけを受け付けます。060・070・080・090 で始まる音声携帯の番号です。先頭の数字を自分で比べずに、`normalize` の後で種別を確かめます。

## 各言語で

::code-group

```js [Node.js]
import { normalize } from "@kurashina-design/moshimoshi";

// An SMS sign-in form accepts voice mobile numbers only.
for (const input of ["090-1234-5678", "070-1000-0000", "03-5253-8111", "050-1234-5678", "0120-123-456"]) {
  const number = normalize(input);
  const verdict = number?.type === "mobile" ? "send a code by SMS" : "ask for a mobile number";
  console.log(`${input} (${number?.type}): ${verdict}`);
}
```

```python [Python]
from moshimoshi import normalize

# An SMS sign-in form accepts voice mobile numbers only.
for value in ["090-1234-5678", "070-1000-0000", "03-5253-8111", "050-1234-5678", "0120-123-456"]:
    number = normalize(value)
    verdict = "send a code by SMS" if number and number.type == "mobile" else "ask for a mobile number"
    print(f"{value} ({number.type}): {verdict}")
```

```java [Java]
import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumberType;
import jp.kurashina.moshimoshi.PhoneNumbers;

// An SMS sign-in form accepts voice mobile numbers only.
for (String input : new String[] {"090-1234-5678", "070-1000-0000", "03-5253-8111", "050-1234-5678", "0120-123-456"}) {
  PhoneNumberType type = PhoneNumbers.normalize(input).map(NormalizedPhoneNumber::getType).orElse(null);
  String verdict = type == PhoneNumberType.MOBILE ? "send a code by SMS" : "ask for a mobile number";
  System.out.println(input + " (" + type + "): " + verdict);
}
```

::

出力:

```text
090-1234-5678 (mobile): send a code by SMS
070-1000-0000 (mobile): send a code by SMS
03-5253-8111 (fixed_line): ask for a mobile number
050-1234-5678 (ip_phone): ask for a mobile number
0120-123-456 (toll_free): ask for a mobile number
```
