# japan-phone

Validate, format, and find Japanese phone numbers offline, using only the numbering plan and the fixed-line assignment tables published by the Ministry of Internal Affairs and Communications (MIC). Runs in Node.js 22+ and, through a bundler such as Vite or webpack, in browsers. No runtime dependencies.

```js
import { normalize, isValid, extract } from "@kurashina-design/japan-phone";

normalize("〇九〇－一二三四－五六七八");
// { national: "090-1234-5678", digits: "09012345678",
//   international: "+819012345678", type: "mobile" }
normalize("03-1234-5678"); // null: the MIC tables have no 03-1234 block
isValid("090-ABCD-5678"); // false

extract("本社 03-5253-8111／携帯 〇九〇－一二三四－五六七八まで");
// [ { national: "03-5253-8111", ... }, { national: "090-1234-5678", ... } ]
```

- `normalize` reads one value written the way people write numbers in Japan: full-width digits, kanji digits, brackets, `+81`, labels such as `TEL:`, and extensions written with `内線`. It returns `null` for anything invalid or unsupported, and never repairs malformed input such as `090--1234-5678`.
- `extract` finds numbers in free text, in the order written, with the same strict validation.
- `type` is `fixed_line`, `mobile`, `ip_phone`, `toll_free`, or `unified_number`. `international` (E.164) is `null` for toll-free and unified numbers.
- The functions are plain and framework-independent. In Vue, React, or another UI framework, call them where you derive a value from the input. The table is bundled as a JavaScript module, about 14 KB gzipped.

The bundled data reflects the assignment status that the MIC page states as of November 1, 2026 (Reiwa 8). `sources.json` in this package records the URL, SHA-256, and date of each source file. The same library is available for Java and Python with the same results.

Documentation and examples in Node.js, Python, and Java: https://japan-phone.kurashina.jp/

MIT License. The numbering data is processed from MIC documents; see `NOTICE`.
