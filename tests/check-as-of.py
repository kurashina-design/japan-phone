"""Check that the READMEs and the website quote the source metadata in data/sources.json.

The README and the "Data and sources" pages state the MIC snapshot date, and the pages list each
MIC file with its date, row count, and URL. scripts/update-data.py records all of these in
data/sources.json. When the data changes, this check fails until the documents are updated.
"""

from datetime import date
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
          "October", "November", "December"]


def reiwa(day):
    return f"令和{day.year - 2018}年{day.month}月{day.day}日"


def english(day):
    return f"{MONTHS[day.month - 1]} {day.day}, {day.year}"


def file_date(as_of):
    """'(令和６年９月１日現在)' -> '令和６年９月１日現在', as the table quotes the file."""
    return as_of.strip("()")


def main():
    sources = json.loads((ROOT / "data/sources.json").read_text(encoding="utf-8"))
    day = date.fromisoformat(sources["fixedLine"]["asOf"])
    files = sources["fixedLine"]["files"]
    blocks = f"{sum(entry['rows'] for entry in files):,}"
    problems = []

    def expect(path, pattern, wanted, minimum=1):
        """Every match of pattern in path must capture wanted, and there must be at least minimum matches."""
        text = (ROOT / path).read_text(encoding="utf-8")
        found = re.findall(pattern, text)
        if len(found) < minimum:
            problems.append(f"{path}: expected {minimum} or more matches of {pattern!r}, found {len(found)}")
        for value in found:
            if value != wanted:
                problems.append(f"{path}: found {value!r}, expected {wanted!r}")

    # The snapshot date of the MIC page.
    for path in ("README.ja.md", "site/content/ja/docs/5.data-and-sources.md"):
        expect(path, r"(令和[0-9]+年[0-9]+月[0-9]+日)(?:\*\*)? ?時点", reiwa(day), minimum=2)
    for path in ("README.md", "nodejs/README.md", "python/README.md"):
        expect(path, r"as of ([A-Z][a-z]+ [0-9]{1,2}, [0-9]{4}) \(Reiwa", english(day))
        expect(path, r"\(Reiwa ([0-9]+)\)", str(day.year - 2018))
    expect("site/content/en/docs/5.data-and-sources.md", r"as of \*\*([A-Z][a-z]+ [0-9]{1,2}, [0-9]{4})\*\*", english(day))

    for language in ("ja", "en"):
        path = f"site/content/{language}/docs/5.data-and-sources.md"
        text = (ROOT / path).read_text(encoding="utf-8")
        # The source list: the numbering plan URL and the total number of blocks.
        expect(path, r"\]\((https://www\.soumu\.go\.jp/main_content/[0-9]+\.pdf)\)", sources["numberPlan"]["url"])
        expect(path, r"[(（]([0-9,]+) (?:ブロック|blocks)[)）]", blocks)
        # The table: one row per MIC file, in order.
        rows = re.findall(r"^\| `0([1-9])…` \| ([^|]+?) \| ([0-9,]+) \| \[XLS\]\(([^)]+)\) \|$", text, re.MULTILINE)
        wanted = [(entry["leadingDigit"], file_date(entry["asOf"]), f"{entry['rows']:,}", entry["url"]) for entry in files]
        if rows != wanted:
            problems.append(f"{path}: the file table differs from data/sources.json\n  found:    {rows}\n  expected: {wanted}")

    if problems:
        print("The documents do not match data/sources.json:", *problems, sep="\n- ", file=sys.stderr)
        sys.exit(1)
    print(f"README and website quote data/sources.json: as of {day}, {len(files)} files, {blocks} blocks")


if __name__ == "__main__":
    main()
