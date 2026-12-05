"""Normalize Japanese phone numbers offline."""

from dataclasses import dataclass
from importlib.resources import files
import re

__all__ = ["NormalizedPhoneNumber", "normalize", "is_valid", "extract"]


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

    return _lookup(digits, international_input)


def _lookup(digits, international_input):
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


_LOOSE_DIGITS = "0123456789０１２３４５６７８９〇一二三四五六七八九"
_LOOSE_SEPARATORS = " -().　－‐‑−ー―–—（）．"


def extract(value: str | None) -> list[NormalizedPhoneNumber]:
    if not isinstance(value, str):
        return []
    # A group is a run of digits. Decimal digits of other scripts belong to the run but make
    # it unusable, so a number is never cut out of a longer run of digits.
    groups = []
    gap_start = 0
    i = 0
    while i < len(value):
        if value[i] not in _LOOSE_DIGITS and not value[i].isdecimal():
            i += 1
            continue
        start = i
        digits = ""
        usable = True
        while i < len(value) and (value[i] in _LOOSE_DIGITS or value[i].isdecimal()):
            if value[i] in _LOOSE_DIGITS:
                digits += str(_LOOSE_DIGITS.index(value[i]) % 10)
            else:
                usable = False
            i += 1
        gap = value[gap_start:start]
        joined = bool(groups) and len(gap) <= 3 and all(char in _LOOSE_SEPARATORS for char in gap)
        groups.append((digits, joined, start > 0 and value[start - 1] in "+＋", usable))
        gap_start = i

    found = []
    i = 0
    while i < len(groups):
        best = None
        end = i
        first, _, plus, usable = groups[i]
        international = plus and first.startswith("81")
        collected = first[2:] if international else first
        j = i
        while usable and (international or not plus):
            candidate = "0" + collected if international else collected
            if len(candidate) > 11:
                break
            if len(candidate) >= 10:
                result = _lookup(candidate, international)
                if result is not None:
                    best, end = result, j
            j += 1
            if j >= len(groups) or not groups[j][1] or not groups[j][3]:
                break
            if not (international and j == i + 1 and first == "81" and groups[j][0] == "0"):
                collected += groups[j][0]
        if best is not None:
            found.append(best)
            i = end + 1
        elif plus:
            # A number written with "+" that is not a Japanese number, such as +1 or +999: skip
            # its digits, so no Japanese number is made from the rest of a foreign one.
            i += 1
            while i < len(groups) and groups[i][1]:
                i += 1
        else:
            i += 1
    return found


def is_valid(value: str | None) -> bool:
    return normalize(value) is not None
