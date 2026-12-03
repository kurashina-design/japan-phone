---
title: "Validate a phone number field"
description: "Accept full-width input, reject numbers that do not exist, and save one notation."
demo: validate-input
category: forms
order: 1
uses: [normalize]
---

## How it works

`normalize` returns the number with its hyphens, or an empty result when the input is not a phone number in use in Japan.

- Full-width digits and brackets are accepted, so users can type in either mode of their keyboard.
- Broken input such as `090--1234-5678` is rejected instead of guessed. The form can then ask the user to check it.
- `03-1234-5678` is rejected too. A local exchange code never starts with `0` or `1` in the numbering plan.
- Save `national` (or `digits`) so that every record uses the same notation.

## In each language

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

Output:

```text
ok: 03-5253-8111
ok: 03-5253-8111
error: 090--1234-5678
error: 03-1234-5678
```
