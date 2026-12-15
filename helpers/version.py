from pathlib import Path
import re


DOCKERFILE = Path("Dockerfile").resolve()

# IMAGE_VERSION names the image when it differs from the Plone release
# (a hotfix build, 5.2.14.1); otherwise the image is PLONE_VERSION.
PATTERNS = (r"ENV IMAGE_VERSION=([^\n]*)", r"ENV PLONE_VERSION=([^\n]*)")


def extract_version(path: Path) -> str:
    """Extract version from Dockerfile."""
    data = open(path, "r").read()
    for pattern in PATTERNS:
        match = re.search(pattern, data)
        if match:
            return match.groups()[0]
    raise SystemExit(f"No version found in {path}")

print(extract_version(DOCKERFILE))
