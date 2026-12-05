# moshimoshi

Validate, format, and find Japanese phone numbers offline, using only the numbering plan and the fixed-line assignment tables published by the Ministry of Internal Affairs and Communications (MIC). For Python 3.11+. No runtime dependencies.

```sh
pip install japan-phone
```

The package is named `japan-phone` on PyPI and is imported as `moshimoshi`, the name of the library in all its languages.

```python
from moshimoshi import normalize, is_valid, extract

normalize("〇九〇－一二三四－五六七八")
# NormalizedPhoneNumber(national='090-1234-5678', digits='09012345678',
#                       international='+819012345678', type='mobile')
normalize("03-1234-5678")  # None: the MIC tables have no 03-1234 block
is_valid("090-ABCD-5678")  # False

extract("本社 03-5253-8111／携帯 〇九〇－一二三四－五六七八まで")
# [NormalizedPhoneNumber(national='03-5253-8111', ...), NormalizedPhoneNumber(national='090-1234-5678', ...)]
```

- `normalize` reads one value written the way people write numbers in Japan: full-width digits, kanji digits, brackets, `+81`, labels such as `TEL:`, and extensions written with `内線`. It returns `None` for anything invalid or unsupported, and never repairs malformed input such as `090--1234-5678`.
- `extract` finds numbers in free text, in the order written, with the same strict validation.
- `type` is `fixed_line`, `mobile`, `ip_phone`, `toll_free`, or `unified_number`. `international` (E.164) is `None` for toll-free and unified numbers.

The bundled data reflects the assignment status that the MIC page states as of November 1, 2026 (Reiwa 8). `sources.json` in this package records the URL, SHA-256, and date of each source file. The same library is available for Java and Node.js with the same results.

MIT License. The numbering data is processed from MIC documents; see `NOTICE`.
