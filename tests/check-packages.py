"""Check that each distributable contains the exact runtime and provenance data."""

from pathlib import Path
import sys
import tarfile
import zipfile


ROOT = Path(__file__).resolve().parents[1]
EXPECTED = ("numbers.tsv", "sources.json", "NOTICE", "LICENSE")


def verify(path):
    if path.name.endswith(".tgz"):
        with tarfile.open(path, "r:gz") as archive:
            for name in EXPECTED + ("numbers.js",):
                with archive.extractfile("package/" + name) as member:
                    assert member.read() == (ROOT / "nodejs" / name).read_bytes(), name
    else:
        # The JAR keeps the data in japan-phone/, the wheel in the japan_phone package.
        folder = "japan-phone/" if path.name.endswith(".jar") else "japan_phone/"
        with zipfile.ZipFile(path) as archive:
            for name in EXPECTED:
                assert archive.read(folder + name) == (ROOT / "nodejs" / name).read_bytes(), name
    print(f"{path.name}: {path.stat().st_size:,} bytes, all bundled data verified")


for artifact in sys.argv[1:]:
    # The javadoc JAR that Maven Central requires holds documentation only.
    if artifact.endswith("-javadoc.jar"):
        continue
    verify(Path(artifact))
