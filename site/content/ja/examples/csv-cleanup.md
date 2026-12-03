---
title: "CSV の列を整える"
description: "電話番号の列を1つの表記にそろえ、人の確認が要る行に印を付けます。"
demo: csv-cleanup
category: data
order: 3
uses: [normalize]
---

## しくみ

何も失わずに、まとめて整えます。整えられる行は正規化した番号に置き換え、そうでない行は元の値のまま `check` の印を付けます。

moshimoshi は推測しないので、`03-1234-5678` のような行は、実在する番号のように保存されずに印が付きます。

## 各言語で

::code-group

```js [Node.js]
import { normalize } from "@kurashina-design/moshimoshi";

// Rows of a CSV file with a phone column. Rows that cannot be cleaned keep their value and are flagged.
const rows = [["1", "03(5253)8111"], ["2", "090 1234 5678"], ["3", "03-1234-5678"], ["4", "TEL:092-513-5612"]];

console.log("id,phone,status");
for (const [id, phone] of rows) {
  const number = normalize(phone);
  console.log([id, number ? number.national : phone, number ? "ok" : "check"].join(","));
}
```

```python [Python]
from moshimoshi import normalize

# Rows of a CSV file with a phone column. Rows that cannot be cleaned keep their value and are flagged.
rows = [["1", "03(5253)8111"], ["2", "090 1234 5678"], ["3", "03-1234-5678"], ["4", "TEL:092-513-5612"]]

print("id,phone,status")
for row_id, phone in rows:
    number = normalize(phone)
    print(",".join([row_id, number.national if number else phone, "ok" if number else "check"]))
```

```java [Java]
import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;
import java.util.Optional;

// Rows of a CSV file with a phone column. Rows that cannot be cleaned keep their value and are flagged.
String[][] rows = {{"1", "03(5253)8111"}, {"2", "090 1234 5678"}, {"3", "03-1234-5678"}, {"4", "TEL:092-513-5612"}};

System.out.println("id,phone,status");
for (String[] row : rows) {
  Optional<NormalizedPhoneNumber> number = PhoneNumbers.normalize(row[1]);
  String phone = number.map(NormalizedPhoneNumber::getNational).orElse(row[1]);
  System.out.println(row[0] + "," + phone + "," + (number.isPresent() ? "ok" : "check"));
}
```

::

出力:

```text
id,phone,status
1,03-5253-8111,ok
2,090-1234-5678,ok
3,03-1234-5678,check
4,092-513-5612,ok
```
