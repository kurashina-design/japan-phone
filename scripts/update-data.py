"""Refresh the checked-in runtime tables from MIC's published originals."""

import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import re
import string
from urllib.parse import urljoin, urlsplit
from urllib.request import urlopen

import xlrd


ROOT = Path(__file__).resolve().parents[1]
BASE = "https://www.soumu.go.jp"
INDEX = BASE + "/main_sosiki/joho_tsusin/top/tel_number/"
DESIGNATIONS = INDEX + "number_shitei.html"
HEADER = ["番号区画コード", "番号", "市外局番", "市内局番", "事業者", "使用状況", "備考"]
TARGETS = (
    "java/src/main/resources/japan-phone",
    "nodejs",
    "python/src/japan_phone",
)


def digest(content):
    return hashlib.sha256(content).hexdigest()


def read_source(url, local):
    if local is not None:
        return (local / Path(urlsplit(url).path).name).read_bytes()
    with urlopen(url, timeout=45) as response:
        return response.read()


def source_url(path):
    if not re.fullmatch(r"/main_content/[0-9]+\.(?:pdf|xls)", path):
        raise ValueError(f"Unexpected MIC source path: {path}")
    return urljoin(BASE, path)


def fixed_rows(content, leading_digit, url):
    book = xlrd.open_workbook(file_contents=content)
    if book.sheet_names() != ["公開データ"]:
        raise ValueError(f"{url}: unexpected sheets")
    sheet = book.sheet_by_index(0)
    if sheet.row_values(1) != HEADER:
        raise ValueError(f"{url}: unexpected column headers")
    as_of = sheet.cell_value(0, 6)
    if not isinstance(as_of, str) or not re.fullmatch(r"\(令和[０-９0-9]+年[０-９0-9]+月[０-９0-9]+日現在\)", as_of):
        raise ValueError(f"{url}: unexpected snapshot date: {as_of!r}")

    rows = {}
    for number in range(2, sheet.nrows):
        area_id, prefix, area_code, exchange, _, usage, _ = sheet.row_values(number)
        if (
            not all(isinstance(value, str) for value in (area_id, prefix, area_code, exchange))
            or not area_id
            or not re.fullmatch(f"0{leading_digit}[0-9]{{4}}", prefix)
            or not re.fullmatch(r"0[1-9][0-9]{0,3}", area_code)
            or not re.fullmatch(r"[2-9][0-9]*", exchange)
            or prefix != area_code + exchange
            or usage not in ("使用中", "未使用")
            or prefix in rows
        ):
            raise ValueError(f"{url}: invalid or duplicate numbering row {number + 1}")
        rows[prefix] = ("fixed_line", (len(area_code), len(exchange), 4), True)
    return rows, as_of


def designations_as_of(page):
    """The date the MIC page gives for all its tables, as YYYY-MM-DD (README and the site quote it)."""
    dates = re.findall(r"指定状況は、令和([0-9]+)年([0-9]+)月([0-9]+)日時点のものです。", page)
    if len(dates) != 1:
        raise ValueError("Expected one snapshot date on the MIC designation page")
    year, month, day = (int(part) for part in dates[0])
    return f"{2018 + year:04d}-{month:02d}-{day:02d}"


def compress_fixed(rows):
    """Merge a prefix only when all ten children have the same formatting rule."""
    compressed = rows.copy()
    for width in range(6, 3, -1):
        children = defaultdict(list)
        for prefix in compressed:
            if len(prefix) == width:
                children[prefix[:-1]].append(prefix)
        for parent, keys in children.items():
            if len(keys) == 10 and len({compressed[key] for key in keys}) == 1:
                compressed[parent] = compressed[keys[0]]
                for key in keys:
                    del compressed[key]
    expanded = {}
    for prefix, rule in compressed.items():
        for i in range(10 ** (6 - len(prefix))):
            key = prefix if len(prefix) == 6 else prefix + str(i).zfill(6 - len(prefix))
            if key in expanded:
                raise ValueError(f"Duplicate expanded fixed-line prefix: {key}")
            expanded[key] = rule
    if expanded != rows:
        raise ValueError("Fixed-line compression changed the numbering table")
    return compressed


def render(fixed, plan):
    rules = {(10, prefix): rule for prefix, rule in compress_fixed(fixed).items()}
    for item in plan["rules"]:
        length = sum(item["groups"])
        for start in item["prefixes"]:
            for digit in item.get("nextDigit", [""]):
                prefix = start + digit
                if any(
                    width == length and (other.startswith(prefix) or prefix.startswith(other))
                    for width, other in rules
                ):
                    raise ValueError(f"Overlapping rules at length {length}: {prefix}")
                rules[length, prefix] = item["type"], item["groups"], item["international"]
    return "".join(
        f"{prefix}\t{length}\t{kind}\t{'-'.join(map(str, groups))}\t{int(international)}\n"
        for (length, prefix), (kind, groups, international) in sorted(rules.items())
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-dir", type=Path, help="Read downloaded originals from this directory")
    args = parser.parse_args()
    plan = json.loads((ROOT / "data/number-plan.json").read_text(encoding="utf-8"))

    index = read_source(INDEX + "index.html", args.from_dir).decode("cp932")
    links = re.findall(r'href="([^"]+\.pdf)"[^>]*>電気通信番号計画\s*[（(]', index)
    if len(links) != 1 or source_url(links[0]) != plan["url"]:
        raise ValueError("MIC changed the number-plan link. Review the notice before updating the rules.")
    if digest(read_source(plan["url"], args.from_dir)) != plan["sha256"]:
        raise ValueError("MIC changed the number-plan PDF. Review the notice before updating the rules.")

    page = read_source(DESIGNATIONS, args.from_dir).decode("cp932")
    page_as_of = designations_as_of(page)
    links = re.findall(r'<li>\s*([1-9])から始まる市外局番([^\r\n]*?)</li>', page)
    if [digit for digit, _ in links] != list(string.digits[1:]):
        raise ValueError("Expected nine fixed-line spreadsheet links on the MIC page")
    previous = ROOT / "data/sources.json"
    counts = {}
    if previous.exists():
        counts = {
            row["leadingDigit"]: row["rows"]
            for row in json.loads(previous.read_text(encoding="utf-8"))["fixedLine"]["files"]
        }

    fixed = {}
    sources = []
    for digit, markup in links:
        paths = set(re.findall(r'href="([^"]+\.xls)"', markup))
        if len(paths) != 1:
            raise ValueError(f"Expected one XLS for fixed numbers starting with 0{digit}")
        url = source_url(paths.pop())
        content = read_source(url, args.from_dir)
        rows, as_of = fixed_rows(content, digit, url)
        if len(rows) < 1000 or len(rows) < counts.get(digit, 0) * 0.95:
            raise ValueError(f"{url}: unexpected loss of numbering rows")
        fixed.update(rows)
        sources.append({
            "leadingDigit": digit, "url": url, "asOf": as_of,
            "sha256": digest(content), "rows": len(rows),
        })

    metadata = {
        "numberPlan": {"url": plan["url"], "sha256": plan["sha256"]},
        "fixedLine": {"url": DESIGNATIONS, "asOf": page_as_of, "files": sources},
    }
    rendered = render(fixed, plan)
    notice = (ROOT / "NOTICE").read_bytes()
    license_text = (ROOT / "LICENSE").read_bytes()
    (ROOT / "data/sources.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    for target in TARGETS:
        directory = ROOT / target
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "numbers.tsv").write_text(rendered, encoding="ascii", newline="\n")
        (directory / "NOTICE").write_bytes(notice)
        (directory / "LICENSE").write_bytes(license_text)
        (directory / "sources.json").write_bytes(previous.read_bytes())
    (ROOT / "nodejs/numbers.js").write_text(numbers_module(rendered), encoding="ascii", newline="\n")
    print(f"{len(fixed):,} fixed-line blocks; {len(rendered.splitlines()):,} runtime rules")


def numbers_module(table):
    """The same table as an ES module, so the Node.js package loads it without file access."""
    return (
        "// Generated by scripts/update-data.py from numbers.tsv. Do not edit.\n"
        f"export default {json.dumps(table)};\n"
    )


if __name__ == "__main__":
    main()
