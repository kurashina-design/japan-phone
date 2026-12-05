"""Check the bundled table rule by rule, then compare Python, Node.js, and Java on generated inputs.

The three packages implement the same parser by hand. The shared fixtures cover the intended behavior;
this script looks for differences the fixtures miss. Inputs come from a fixed seed, so a failure
reproduces exactly. Pass a different seed or count to explore further:

    python3 tests/crosscheck.py [--seed N] [--count N]
"""

import argparse
from base64 import b64encode
import os
from pathlib import Path
import random
import re
import subprocess
import sys
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
RESOURCES = ROOT / "java/src/main/resources"
sys.path.insert(0, str(ROOT / "python/src"))
from japan_phone import extract, normalize


FULLWIDTH = str.maketrans("0123456789", "０１２３４５６７８９")
KANJI = str.maketrans("0123456789", "〇一二三四五六七八九")
HYPHENS = ["-", "－", "‐", "‑", "−", "ー", "―", "–", "—"]
LABELS = ["TEL:", "TEL：", "Tel ", "電話:", "電話：", "電話番号：", "FAX:", "携帯 ", "+1 ", "+999-", "＋", "+", ""]
SUFFIXES = ["（代表）", "（代）", "（直通）", "（内線12）", "(内線３４５)", ""]
WORDS = ["お問い合わせは", "まで", "本社", "支店", "営業時間 9:00〜18:00", "〒100-8926", "2026-12-04",
         "2026年12月4日", "受付番号 12345678", "注文番号: 2026-1204-0001", "第3営業部", "内線 21-214",
         "No.12", "定価 1,980円", "ID 0312345678901", "abc", "\n", "、", "。", " ", "（", "）", "/"]
NOISE = list("0123456789０１２３４５６７８９〇一二三四五六七八九 -()+.　－‐‑−ー―–—（）．＋:：/ABCxyz漢字\n\t") + ["١", "٥", "۳", "७", "𝟎", "𝟗"]


def decimal_zeros():
    """The Unicode 18.0 decimal digit sets of tests/decimal-digits.txt, checked against each package."""
    lines = (ROOT / "tests/decimal-digits.txt").read_text(encoding="ascii").splitlines()
    zeros = [int(line, 16) for line in lines if line and not line.startswith("#")]
    for path, start, end in (("python/src/japan_phone/__init__.py", "_DECIMAL_ZEROS = (", ")"),
                             ("nodejs/core.js", "const decimalZeros = [", "]"),
                             ("java/src/main/java/jp/kurashina/japanphone/JapanPhone.java", "DECIMAL_ZEROS = {", "}")):
        source = (ROOT / path).read_text(encoding="utf-8")
        listed = source[source.index(start) + len(start):]
        listed = [int(value, 16) for value in re.findall(r"0x[0-9a-f]+", listed[:listed.index(end)])]
        if listed != zeros:
            raise AssertionError(f"{path}: the decimal digits differ from tests/decimal-digits.txt")
    return zeros


def rules():
    for line in (ROOT / "nodejs/numbers.tsv").read_text(encoding="ascii").splitlines():
        prefix, length, kind, groups, international = line.split("\t")
        yield prefix, int(length), kind, [int(size) for size in groups.split("-")], international == "1"


def grouped(digits, groups, separator="-"):
    parts, start = [], 0
    for size in groups:
        parts.append(digits[start:start + size])
        start += size
    return separator.join(parts)


def variants(rng, digits, groups, international):
    """Ways people write a valid number, some of them broken on purpose."""
    parts = grouped(digits, groups).split("-")
    hyphen = rng.choice(HYPHENS)
    shapes = [
        digits,
        hyphen.join(parts),
        " ".join(parts),
        f"({parts[0]}){parts[1]}-{parts[2]}",
        f"{parts[0]}({parts[1]}){parts[2]}",
        f"（{parts[0]}）{parts[1]}{hyphen}{parts[2]}",
    ]
    if international:
        shapes += [f"+81-{parts[0][1:]}-{parts[1]}-{parts[2]}", f"+81 (0){parts[0][1:]} {parts[1]} {parts[2]}",
                   f"＋８１{digits[1:]}".translate(FULLWIDTH)]
    text = rng.choice(shapes)
    roll = rng.random()
    if roll < 0.2:
        text = text.translate(FULLWIDTH)
    elif roll < 0.3:
        text = text.translate(KANJI)
    if rng.random() < 0.3:
        text = rng.choice(LABELS) + text + rng.choice(SUFFIXES)
    if rng.random() < 0.25:
        # Break it: drop, repeat, or insert one character.
        index = rng.randrange(len(text) + 1)
        action = rng.randrange(3)
        if action == 0 and index < len(text):
            text = text[:index] + text[index + 1:]
        elif action == 1 and index < len(text):
            text = text[:index] + text[index] + text[index:]
        else:
            text = text[:index] + rng.choice(NOISE) + text[index:]
    return text


def generated_inputs(rng, table, count):
    inputs = []
    for prefix, length, kind, groups, international in table:
        digits = prefix + "".join(rng.choice("0123456789") for _ in range(length - len(prefix)))
        inputs.append(variants(rng, digits, groups, international))
    # Every decimal digit, and the code points just outside each set, next to a number, inside it, and
    # after a "+". The packages fix the digits of Unicode 18.0, so the result must not depend on the
    # Unicode version of the runtime.
    for zero in decimal_zeros():
        for code in range(zero - 1, zero + 11):
            char = chr(code)
            inputs += [char + "09012345678", "090-1234-5678" + char, char + " 090-1234-5678", "+" + char + " 03-5253-8111"]
    for _ in range(count):
        prefix, length, kind, groups, international = rng.choice(table)
        digits = prefix + "".join(rng.choice("0123456789") for _ in range(length - len(prefix)))
        roll = rng.random()
        if roll < 0.4:
            inputs.append(variants(rng, digits, groups, international))
        elif roll < 0.6:
            inputs.append("".join(rng.choice(NOISE) for _ in range(rng.randrange(1, 24))))
        else:
            # Free text with numbers next to dates, postal codes, order numbers, and other digits.
            pieces = [rng.choice(WORDS) for _ in range(rng.randrange(1, 6))]
            for _ in range(rng.randrange(0, 3)):
                p, n, _, g, i = rng.choice(table)
                d = p + "".join(rng.choice("0123456789") for _ in range(n - len(p)))
                pieces.insert(rng.randrange(len(pieces) + 1), variants(rng, d, g, i))
            inputs.append(rng.choice(["", " ", "、"]).join(pieces))
    return inputs


def check_rules(rng, table):
    """Every rule yields a number that is valid, has the rule's shape, and survives a round trip."""
    for prefix, length, kind, groups, international in table:
        digits = prefix + "".join(rng.choice("0123456789") for _ in range(length - len(prefix)))
        result = normalize(digits)
        context = f"rule {prefix} ({digits})"
        if result is None:
            raise AssertionError(f"{context}: rejected")
        if (result.digits, result.type, result.national) != (digits, kind, grouped(digits, groups)):
            raise AssertionError(f"{context}: got {result}")
        if (result.international is not None) != international:
            raise AssertionError(f"{context}: unexpected international {result.international}")
        again = [normalize(result.national)]
        if international:
            again.append(normalize(result.international))
            if result.international != "+81" + digits[1:]:
                raise AssertionError(f"{context}: international {result.international}")
        if any(value != result for value in again) or extract(result.national) != [result]:
            raise AssertionError(f"{context}: round trip changed {result}")
    print(f"Python: all {len(table):,} table rules round-trip", flush=True)


def serialize(value):
    def fields(result):
        return ",".join((result.national, result.digits, result.international or "-", result.type))

    number = normalize(value)
    found = ";".join(fields(result) for result in extract(value))
    return (fields(number) if number else "=") + "\t" + (found or "=")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=20261204)
    parser.add_argument("--count", type=int, default=20000)
    args = parser.parse_args()

    rng = random.Random(args.seed)
    table = list(rules())
    check_rules(rng, table)

    inputs = generated_inputs(rng, table, args.count)
    expected = [serialize(value) for value in inputs]
    stdin = "".join(b64encode(value.encode()).decode("ascii") + "\n" for value in inputs)

    node = subprocess.run([os.environ.get("NODE", "node"), ROOT / "tests/crosscheck.mjs"],
                          input=stdin, capture_output=True, text=True, check=True).stdout.splitlines()
    with TemporaryDirectory() as classes:
        javac = os.environ.get("JAVAC", "javac")
        version = subprocess.check_output([javac, "-version"], stderr=subprocess.STDOUT, text=True)
        flags = ["-source", "8", "-target", "8"] if " 1.8." in version else ["--release", "8"]
        sources = list((ROOT / "java/src/main/java").rglob("*.java"))
        subprocess.run([javac, *flags, "-nowarn", "-encoding", "UTF-8", "-d", classes, *sources, ROOT / "tests/CrossCheck.java"],
                       check=True, capture_output=True)
        java = subprocess.run([os.environ.get("JAVA", "java"), "-cp", os.pathsep.join((classes, str(RESOURCES))), "CrossCheck"],
                              input=stdin, capture_output=True, text=True, check=True).stdout.splitlines()

    differences = 0
    for name, actual in (("Node.js", node), ("Java", java)):
        if len(actual) != len(inputs):
            raise AssertionError(f"{name}: {len(actual)} results for {len(inputs)} inputs")
        for value, want, got in zip(inputs, expected, actual):
            if want != got:
                differences += 1
                if differences <= 10:
                    print(f"{name} differs for {value!r}:\n  Python: {want}\n  {name}: {got}", file=sys.stderr)
    if differences:
        raise AssertionError(f"{differences} differences across languages (seed {args.seed})")
    valid = sum(not line.startswith("=") for line in expected)
    found = sum(not line.endswith("\t=") for line in expected)
    print(f"Python, Node.js, Java: {len(inputs):,} generated inputs agree "
          f"({valid:,} normalize to a number, {found:,} contain numbers; seed {args.seed})")


if __name__ == "__main__":
    main()
