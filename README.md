# moshimoshi

[日本語](README.ja.md)

Japanese phone numbers, made simple. An offline library by Kurashina Design for Java 8+, Node.js 22+ (ES modules with TypeScript definitions), and Python 3.11+. Each package bundles the same numbering table and has no runtime dependencies.

```js
import { normalize, isValid } from "@kurashina-design/moshimoshi";

normalize("〇九〇－一二三四－五六七八");
// { national: "090-1234-5678", digits: "09012345678",
//   international: "+819012345678", type: "mobile" }
isValid("090-ABCD-5678"); // false
```

For Java, use `jp.kurashina.moshimoshi.PhoneNumbers.normalize` and `isValid` (Maven coordinates `jp.kurashina:moshimoshi:0.1.0`). For Python, use `moshimoshi.normalize` and `is_valid`. Normalization returns an empty result for invalid or unsupported input.

The supported types are fixed-line, voice mobile, 050 IP phone, toll-free (0120/0800), and unified number (0570). Only fixed-line, voice mobile, and 050 accept and return international notation. The fixed-line rules include blocks marked unused in the MIC source tables. Validity checks the supported numbering structure and range. Subscriber assignment and reachability require separate verification.

Accepted variants include fullwidth digits, individual Japanese kanji digits (〇 through 九), parenthesized local exchanges or whole numbers, and international notation such as `+81-(0)50-3818-1250`. Recognized labels and explicit extension annotations are accepted. The result contains the main number. See the [Japanese README](README.ja.md) for the exact input rules and build commands.

The MIC source files and snapshot dates are recorded in [sources.json](data/sources.json). See [NOTICE](NOTICE) for the data terms and [LICENSE](LICENSE) for the code. The scheduled [data refresh](.github/workflows/update-data.yml) generates a review pull request after tests pass. A change to the official number-plan PDF requires review of the encoded rules.
