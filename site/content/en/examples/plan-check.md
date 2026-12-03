---
title: "Reject numbers that cannot exist"
description: "Numbers that break the numbering plan or are missing from the MIC tables are invalid."
demo: plan-check
category: rules
order: 1
uses: [isValid]
---

## How it works

moshimoshi validates against the numbering plan and the MIC tables of local exchange codes.

- A local exchange code starts with `2` to `9`. `03-1234-5678` and `092-123-4567` break this rule.
- A fixed-line block must be listed in the MIC tables, as in use or unused. `0123-00-0000` is not.

libphonenumber accepts all three as valid fixed-line numbers. In our December 2026 comparison it accepted 27,113 blocks that are not in the MIC tables, 11,749 of which break the numbering plan.

## In each language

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

Output:

```text
03-5253-8111 valid
03-1234-5678 invalid
092-513-5612 valid
092-123-4567 invalid
0123-00-0000 invalid
```
