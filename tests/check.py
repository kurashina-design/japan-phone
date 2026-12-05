"""Run the shared JSON fixtures against all three public APIs."""

from base64 import b64encode
from dataclasses import astuple
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
RESOURCES = ROOT / "java/src/main/resources"
sys.path.insert(0, str(ROOT / "python/src"))
from japan_phone import extract, is_valid, normalize


def main():
    fixtures = json.loads((ROOT / "tests/cases.json").read_text(encoding="utf-8"))
    for case in fixtures:
        value, expected = case["input"], case["expected"]
        result = normalize(value)
        actual = None if result is None else list(astuple(result))
        if actual != expected or is_valid(value) != (expected is not None):
            raise AssertionError(f"{value!r}: expected {expected!r}, got {actual!r}")
    for value in (9012345678, True, {}, []):
        if normalize(value) is not None or is_valid(value):
            raise AssertionError(f"Unexpected acceptance of {value!r}")
    print(f"Python: {len(fixtures)} common cases passed", flush=True)

    extract_fixtures = json.loads((ROOT / "tests/extract-cases.json").read_text(encoding="utf-8"))
    for case in extract_fixtures:
        value, expected = case["input"], case["expected"]
        actual = [list(astuple(result)) for result in extract(value)]
        if actual != expected:
            raise AssertionError(f"extract {value!r}: expected {expected!r}, got {actual!r}")
    for value in (9012345678, True, {}, []):
        if extract(value) != []:
            raise AssertionError(f"Unexpected extraction from {value!r}")
    print(f"Python: {len(extract_fixtures)} extract cases passed", flush=True)

    for name in ("numbers.tsv", "NOTICE", "LICENSE", "sources.json"):
        java = (RESOURCES / "japan-phone" / name).read_bytes()
        node = (ROOT / "nodejs" / name).read_bytes()
        python = (ROOT / "python/src/japan_phone" / name).read_bytes()
        if java != node or node != python:
            raise AssertionError(f"Different bundled {name} across languages")

    subprocess.run([os.environ.get("NODE", "node"), "tests/node.mjs"], cwd=ROOT, check=True)

    lines = []
    for case in fixtures:
        value, expected = case["input"], case["expected"]
        encoded = "-" if value is None else b64encode(value.encode()).decode("ascii")
        fields = [encoded, str(int(expected is not None))]
        if expected is not None:
            fields.extend("-" if field is None else field for field in expected)
        lines.append("\t".join(fields))
    lines.append("EXTRACT")
    for case in extract_fixtures:
        value, expected = case["input"], case["expected"]
        encoded = "-" if value is None else b64encode(value.encode()).decode("ascii")
        serialized = ";".join(",".join("-" if field is None else field for field in result) for result in expected)
        lines.append(encoded + "\t" + (serialized or "="))

    with TemporaryDirectory() as classes:
        java_sources = list((ROOT / "java/src/main/java").rglob("*.java"))
        javac = os.environ.get("JAVAC", "javac")
        java = os.environ.get("JAVA", "java")
        version = subprocess.check_output([javac, "-version"], stderr=subprocess.STDOUT, text=True)
        flags = ["-source", "8", "-target", "8"] if " 1.8." in version else ["--release", "8"]
        subprocess.run(
            [javac, *flags, "-encoding", "UTF-8", "-d", classes, *java_sources, ROOT / "tests/JavaCases.java"],
            check=True,
        )
        subprocess.run(
            [java, "-cp", os.pathsep.join((classes, str(RESOURCES))), "JavaCases"],
            input="\n".join(lines) + "\n", text=True, check=True,
        )


if __name__ == "__main__":
    main()
