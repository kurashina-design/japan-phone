---
title: "Find numbers in a message"
description: "Pick every phone number out of a message, in the order it appears."
demo: extract-inquiry
category: text
order: 1
uses: [extract]
---

## How it works

`extract` searches free text and returns one result per number, in the order found. Each result has the same fields as `normalize`.

- Any text may surround a number: Japanese words, punctuation, names, line breaks.
- Digit strings that do not fit the numbering plan or the MIC tables, such as dates, are not returned. Other digit strings, such as order numbers, are returned when they have the length of a phone number and happen to fall in a valid block.
- The same number written twice is returned twice. See the company page example to remove duplicates.

## In each language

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

Output:

```text
mobile 090-1234-5678
fixed_line 092-513-5612
```
