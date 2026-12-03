---
title: "tel: リンクを作る"
description: "国際形式でリンクし、国内専用の番号もかけられるようにします。"
demo: tel-link
category: forms
order: 4
uses: [normalize, international]
---

## しくみ

国際形式の `tel:` リンクは、日本の中からでも外からでもかけられます。

- `international` は `+81352538111` のような E.164 形式です。
- 着信課金（0120・0800）と 0570 は海外からかけられないので、`international` は空です。これらは `digits` でリンクします。
- リンクの文字には `national` を使います。

## 各言語で

::code-group

```js [Node.js]
import { normalize } from "@kurashina-design/moshimoshi";

// A tel: link dials the same number from inside and outside Japan when it is in international form.
// Toll-free and 0570 numbers have no international form, so their link keeps the domestic digits.
function telLink(input) {
  const number = normalize(input);
  if (!number) return null;
  return `<a href="tel:${number.international ?? number.digits}">${number.national}</a>`;
}

for (const input of ["03-5253-8111", "090-1234-5678", "0120-123-456"]) console.log(telLink(input));
```

```python [Python]
from moshimoshi import normalize


# A tel: link dials the same number from inside and outside Japan when it is in international form.
# Toll-free and 0570 numbers have no international form, so their link keeps the domestic digits.
def tel_link(value):
    number = normalize(value)
    if number is None:
        return None
    return f'<a href="tel:{number.international or number.digits}">{number.national}</a>'


for value in ["03-5253-8111", "090-1234-5678", "0120-123-456"]:
    print(tel_link(value))
```

```java [Java]
import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

// A tel: link dials the same number from inside and outside Japan when it is in international form.
// Toll-free and 0570 numbers have no international form, so their link keeps the domestic digits.
for (String input : new String[] {"03-5253-8111", "090-1234-5678", "0120-123-456"}) {
  NormalizedPhoneNumber number = PhoneNumbers.normalize(input).get();
  String target = number.getInternational().orElse(number.getDigits());
  System.out.println("<a href=\"tel:" + target + "\">" + number.getNational() + "</a>");
}
```

::

出力:

```text
<a href="tel:+81352538111">03-5253-8111</a>
<a href="tel:+819012345678">090-1234-5678</a>
<a href="tel:0120123456">0120-123-456</a>
```
