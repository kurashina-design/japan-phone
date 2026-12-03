---
title: "電話番号の入力欄を検査する"
description: "全角の入力を受け付け、存在しない番号を断り、1つの表記で保存します。"
demo: validate-input
category: forms
order: 1
uses: [normalize]
---

## しくみ

`normalize` は、ハイフンで区切った番号を返します。日本で使われている電話番号でなければ、空の結果を返します。

- 全角の数字や括弧も受け付けます。利用者は入力モードを気にせずに入力できます。
- `090--1234-5678` のような崩れた入力は、推測で直さずに断ります。フォームは利用者に確認を求められます。
- `03-1234-5678` も断ります。番号計画では、市内局番は `0` や `1` で始まりません。
- `national`（または `digits`）を保存すると、すべての記録が同じ表記になります。

## 各言語で

::code-group

```js [Node.js]
import { normalize } from "@kurashina-design/moshimoshi";

// Values typed into a phone number field.
for (const input of ["03-5253-8111", "０３（５２５３）８１１１", "090--1234-5678", "03-1234-5678"]) {
  const number = normalize(input);
  console.log(number ? `ok: ${number.national}` : `error: ${input}`);
}
```

```python [Python]
from moshimoshi import normalize

# Values typed into a phone number field.
for value in ["03-5253-8111", "０３（５２５３）８１１１", "090--1234-5678", "03-1234-5678"]:
    number = normalize(value)
    print(f"ok: {number.national}" if number else f"error: {value}")
```

```java [Java]
import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;
import java.util.Optional;

// Values typed into a phone number field.
for (String input : new String[] {"03-5253-8111", "０３（５２５３）８１１１", "090--1234-5678", "03-1234-5678"}) {
  Optional<NormalizedPhoneNumber> number = PhoneNumbers.normalize(input);
  System.out.println(number.isPresent() ? "ok: " + number.get().getNational() : "error: " + input);
}
```

::

出力:

```text
ok: 03-5253-8111
ok: 03-5253-8111
error: 090--1234-5678
error: 03-1234-5678
```
