---
title: "問い合わせ文から番号を拾う"
description: "文章に出てくる電話番号を、出てきた順にすべて拾います。"
demo: extract-inquiry
category: text
order: 1
uses: [extract]
---

## しくみ

`extract` は文章の中を探し、見つかった番号を順に1件ずつ返します。各結果は `normalize` と同じ項目を持ちます。

- 番号の前後には、日本語、句読点、名前、改行など、どんな文字があってもかまいません。
- 日付のように、番号計画や総務省の表に合わない数字の並びは返しません。注文番号などでも、電話番号と同じ桁数でたまたま妥当な番号帯に入るものは拾います。
- 同じ番号が2回書かれていれば、2件返します。重複の除き方は「会社のページ」の例にあります。

## 各言語で

::code-group

```js [Node.js]
import { extract } from "@kurashina-design/moshimoshi";

// A message from a contact form.
const message = "お世話になっております。日中は090-1234-5678、夜は自宅の092-513-5612までご連絡ください。";

for (const number of extract(message)) console.log(number.type, number.national);
```

```python [Python]
from moshimoshi import extract

# A message from a contact form.
message = "お世話になっております。日中は090-1234-5678、夜は自宅の092-513-5612までご連絡ください。"

for number in extract(message):
    print(number.type, number.national)
```

```java [Java]
import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

// A message from a contact form.
String message = "お世話になっております。日中は090-1234-5678、夜は自宅の092-513-5612までご連絡ください。";

for (NormalizedPhoneNumber number : PhoneNumbers.extract(message)) {
  System.out.println(number.getType() + " " + number.getNational());
}
```

::

出力:

```text
mobile 090-1234-5678
fixed_line 092-513-5612
```
