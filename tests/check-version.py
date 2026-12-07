"""Check that the three packages and the documents state the same version.

    python3 tests/check-version.py [VERSION]

With VERSION (for example from a release tag such as v1.0.0), the version must also equal it.
"""

import json
from pathlib import Path
import re
import sys
import tomllib


ROOT = Path(__file__).resolve().parents[1]


def main():
    pom = (ROOT / "java/pom.xml").read_text(encoding="utf-8")
    versions = {
        "java/pom.xml": re.search(r"<artifactId>japan-phone</artifactId>\s*<version>([^<]+)</version>", pom).group(1),
        "nodejs/package.json": json.loads((ROOT / "nodejs/package.json").read_text(encoding="utf-8"))["version"],
        "python/pyproject.toml": tomllib.loads((ROOT / "python/pyproject.toml").read_text(encoding="utf-8"))["project"]["version"],
    }
    wanted = sys.argv[1].removeprefix("v") if len(sys.argv) > 1 else versions["nodejs/package.json"]
    problems = [f"{path}: {version}, expected {wanted}" for path, version in versions.items() if version != wanted]
    # The Maven snippets in the README and on the website quote the version.
    quoted = {
        "README.md": r"jp\.kurashina:japan-phone:([0-9][^`]*)`",
        "README.ja.md": r"jp\.kurashina:japan-phone:([0-9][^`]*)`",
        "site/content/en/docs/1.getting-started.md": r"<version>([^<]+)</version>",
        "site/content/ja/docs/1.getting-started.md": r"<version>([^<]+)</version>",
        "site/app/pages/index.vue": r"<version>([^<]+)</version>",
    }
    for path, pattern in quoted.items():
        found = re.findall(pattern, (ROOT / path).read_text(encoding="utf-8"))
        if not found:
            problems.append(f"{path}: no version found")
        problems += [f"{path}: {version}, expected {wanted}" for version in found if version != wanted]
    if problems:
        print("Versions differ:", *problems, sep="\n- ", file=sys.stderr)
        sys.exit(1)
    print(f"Packages and documents state version {wanted}")


if __name__ == "__main__":
    main()
