"""Normalize Japanese phone numbers offline."""

from dataclasses import dataclass
from importlib.resources import files
import re

__all__ = ["NormalizedPhoneNumber", "normalize", "is_valid"]


@dataclass(frozen=True)
class NormalizedPhoneNumber:
    national: str
    digits: str
    international: str | None
    type: str


def _load_table():
    table = {}
    for row in files(__package__).joinpath("numbers.tsv").read_text(encoding="ascii").splitlines():
        prefix, length, kind, groups, international = row.split("\t")
        table[int(length), prefix] = kind, tuple(map(int, groups.split("-"))), international == "1"
    return table


_TABLE = _load_table()
_TRANSLATE = str.maketrans("０１２３４５６７８９〇一二三四五六七八九＋－（）　：‐‑−", "01234567890123456789+-() :---")
_LABEL = re.compile(r"(?:TEL|ＴＥＬ|FAX|ＦＡＸ|電話(?:番号)?) *: *", re.IGNORECASE)
_ANNOTATION = re.compile(r" *(?:\((?:代表|代|直通|内線 *[0-9]+(?:-[0-9]+)*)\)|内線 *(?:[0-9]+(?:-[0-9]+)*|\([0-9]+(?:-[0-9]+)*\)))$")
_TRUNK_MARKER = re.compile(r"^\+81 *-? *\(0\) *-? *(?=[1-9(])")
_SYNTAX = re.compile(r"\+?(?:[0-9]+(?:(?: *- *| +)[0-9]+)*(?: *-? *\([0-9]+\)(?: *-? *[0-9]+(?:(?: *- *| +)[0-9]+)*)?)?|\([0-9]+\)(?: *-? *[0-9]+(?:(?: *- *| +)[0-9]+)*)?)")
_SEPARATORS = str.maketrans("", "", " ()-")


def normalize(value: str | None) -> NormalizedPhoneNumber | None:
    if not isinstance(value, str) or len(value) > 128 or any(char in value for char in "\r\n\t\u2028\u2029"):
        return None
    value = value.translate(_TRANSLATE).strip(" ")
    label = _LABEL.match(value)
    if label:
        value = value[label.end():]
    value = _ANNOTATION.sub("", value)
    if value.startswith("(") and value.endswith(")"):
        value = value[1:-1].strip(" ")
    value = _TRUNK_MARKER.sub("+81 ", value)
    if value.count("(") > 1 or not _SYNTAX.fullmatch(value):
        return None

    international_input = value.startswith("+")
    if international_input and not re.match(r"\+81[ -]*[1-9(]", value):
        return None
    compact = value.translate(_SEPARATORS)
    if international_input and not re.match(r"\+81[1-9]", compact):
        return None
    digits = "0" + compact[3:] if international_input else compact

    for width in range(min(6, len(digits)), 2, -1):
        rule = _TABLE.get((len(digits), digits[:width]))
        if rule is None:
            continue
        kind, sizes, international = rule
        if international_input and not international:
            return None
        parts = []
        offset = 0
        for size in sizes:
            parts.append(digits[offset:offset + size])
            offset += size
        return NormalizedPhoneNumber(
            "-".join(parts), digits, "+81" + digits[1:] if international else None, kind
        )
    return None


def is_valid(value: str | None) -> bool:
    return normalize(value) is not None
