---
title: "貼り付けたラベルや注記を受け付ける"
description: "「TEL：03-5253-8111（代表）」のような行から本番号を取り出します。"
demo: paste-labels
category: forms
order: 2
uses: [normalize]
---

## しくみ

利用者は、番号を周りの文字ごと貼り付けます。`normalize` は、1つの番号によく付いてくるものを取り除きます。

- 先頭のラベル：`TEL:`、`FAX:`、`電話:`、`電話番号:`（半角・全角）
- 末尾の注記：`（代表）`、`（代）`、`（直通）`、`内線` で書いた内線番号

結果には本番号だけが入り、内線番号は残りません。それ以外の文字が番号の周りにあると、不正な入力になります。文章から番号を探すときは `extract` を使います。

## 各言語で

::code-group

```js [Node.js]
import { normalize } from "@kurashina-design/moshimoshi";

// Lines copied from web pages and email signatures.
const pasted = [
  "TEL：03-5253-8111（代表）",
  "電話番号：03-5253-8111（内線２１‐２１４）",
  "Ｔｅｌ： （092（513）5612） （直通）",
];
for (const line of pasted) console.log(normalize(line)?.national);
```

```python [Python]
from moshimoshi import normalize

# Lines copied from web pages and email signatures.
pasted = [
    "TEL：03-5253-8111（代表）",
    "電話番号：03-5253-8111（内線２１‐２１４）",
    "Ｔｅｌ： （092（513）5612） （直通）",
]
for line in pasted:
    print(normalize(line).national)
```

```java [Java]
import jp.kurashina.moshimoshi.NormalizedPhoneNumber;
import jp.kurashina.moshimoshi.PhoneNumbers;

// Lines copied from web pages and email signatures.
String[] pasted = {
  "TEL：03-5253-8111（代表）",
  "電話番号：03-5253-8111（内線２１‐２１４）",
  "Ｔｅｌ： （092（513）5612） （直通）",
};
for (String line : pasted) {
  System.out.println(PhoneNumbers.normalize(line).map(NormalizedPhoneNumber::getNational).orElse(null));
}
```

::

出力:

```text
03-5253-8111
03-5253-8111
092-513-5612
```
