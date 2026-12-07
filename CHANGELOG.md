# Changelog

[日本語](CHANGELOG.ja.md)

All notable changes to Japan Phone are recorded here. The Java, Node.js, and
Python packages are released together under the same version number.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and versions follow [Semantic Versioning](https://semver.org/):

- **Major** — changes that break the API, or that change which inputs are
  accepted or how results are written for reasons other than the MIC data.
- **Minor** — new features and updates of the bundled MIC numbering data.
  Data updates state the new as-of date and what changed.
- **Patch** — bug fixes in code, packaging, or documentation that do not change
  the bundled numbering data.

## [1.0.0] - 2026-12-07

The first stable release. The code and the bundled data are the same as
0.9.0, which was tested as installed from npm, PyPI, and Maven Central.

### Changed

- The Python package is classified as `Development Status :: 5 -
  Production/Stable`.

## [0.9.0] - 2026-12-06

The first release, published for testing before 1.0.0.

### Added

- Libraries for Java 8+ (`jp.kurashina:japan-phone`), Node.js 22+ and browsers
  (`@kurashina-design/japan-phone`), and Python 3.11+ (`japan-phone`) with the
  same API and results in each language.
- `normalize`: read one phone number written the way people write numbers in
  Japan (full-width and kanji digits, various hyphens and brackets, `+81`,
  labels such as `TEL:`) and return the national and E.164 forms and the
  type. Malformed input is not silently repaired.
- `isValid` (`is_valid` in Python): check a number against the numbering plan
  and the MIC fixed-line assignment tables.
- `extract`: find phone numbers in free text, in the order written.
- Numbering data from the MIC assignment tables as stated on the MIC page as of
  2026-11-01, bundled in each package for offline use with no runtime
  dependencies. `sources.json` records the URL, SHA-256, and date of each
  source file.
- A website with English and Japanese documentation and examples at
  <https://japan-phone.kurashina.jp/>.

[1.0.0]: https://github.com/kurashina-design/japan-phone/releases/tag/v1.0.0
[0.9.0]: https://github.com/kurashina-design/japan-phone/releases/tag/v0.9.0
