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
# A run longer than this can never be part of a number ("+81" and ten digits is the longest), so
# only its first digits are kept. This keeps long runs of digits linear in time.
_MAX_GROUP = 13
_LOOSE_SEPARATORS = " -().　－‐‑−ー―–—（）．"
# The zero of every set of decimal digits (Unicode category Nd) in Unicode 18.0. Each set is the
# ten code points from its zero. The list is fixed here, not taken from the runtime, so that every
# language and runtime version treats the same characters as digits.
_DECIMAL_ZEROS = (
    0x30, 0x660, 0x6f0, 0x7c0, 0x966, 0x9e6, 0xa66, 0xae6, 0xb66, 0xbe6, 0xc66, 0xce6, 0xd66, 0xde6,
    0xe50, 0xed0, 0xf20, 0x1040, 0x1090, 0x17e0, 0x1810, 0x1946, 0x19d0, 0x1a80, 0x1a90, 0x1b50,
    0x1bb0, 0x1c40, 0x1c50, 0xa620, 0xa8d0, 0xa900, 0xa9d0, 0xa9f0, 0xaa50, 0xabf0, 0xff10, 0x104a0,
    0x10d30, 0x10d40, 0x11066, 0x110f0, 0x11136, 0x111d0, 0x112f0, 0x11450, 0x114d0, 0x11650,
    0x116c0, 0x116d0, 0x116da, 0x11730, 0x118e0, 0x11950, 0x11bf0, 0x11c50, 0x11d50, 0x11da0,
    0x11de0, 0x11f50, 0x16130, 0x16a60, 0x16ac0, 0x16b50, 0x16d70, 0x1ccf0, 0x1d7ce, 0x1d7d8,
    0x1d7e2, 0x1d7ec, 0x1d7f6, 0x1e140, 0x1e2f0, 0x1e4f0, 0x1e5f1, 0x1e950, 0x1fbf0,
)
_DECIMALS = frozenset(chr(zero + offset) for zero in _DECIMAL_ZEROS for offset in range(10))


def _is_digit(char):
    return char in _LOOSE_DIGITS or char in _DECIMALS


def _after_plus(value, start):
    """Whether a "+" comes before start, with at most three separators in between."""
    k = start
    while k > 0 and start - k < 3 and value[k - 1] in _LOOSE_SEPARATORS:
        k -= 1
    return k > 0 and value[k - 1] in "+＋"


def extract(value: str | None) -> list[NormalizedPhoneNumber]:
    if not isinstance(value, str):
        return []
    # A group is a run of digits. Decimal digits of other scripts belong to the run but make
    # it unusable, so a number is never cut out of a longer run of digits.
    groups = []
    gap_start = 0
    i = 0
    while i < len(value):
        if not _is_digit(value[i]):
            i += 1
            continue
        start = i
        digits = ""
        usable = True
        while i < len(value) and _is_digit(value[i]):
            if value[i] not in _LOOSE_DIGITS:
                usable = False
            elif len(digits) < _MAX_GROUP:
                digits += str(_LOOSE_DIGITS.index(value[i]) % 10)
            i += 1
        gap = value[gap_start:start]
        joined = bool(groups) and len(gap) <= 3 and all(char in _LOOSE_SEPARATORS for char in gap)
        groups.append((digits, joined, _after_plus(value, start), usable))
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
