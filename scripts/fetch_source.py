"""Fetch upstream ontology sources byte for byte into sources/.

Usage: fetch_source.py <vocab>/<file>.trig.in...
A file is written only when its SHA-256 equals the one Debsources lists.
"""

import hashlib
import http.client
import json
import sys
import urllib.request
from pathlib import Path

DEBSOURCES = "https://sources.debian.org/"
VERSION = "shared-desktop-ontologies/0.11.0-1"
INFO_URL = f"{DEBSOURCES}api/src/{VERSION}/"
RAW_URL = f"{DEBSOURCES}data/main/s/{VERSION}/"
SOURCES = Path(__file__).parent.parent / "sources"


def get(url):
    with urllib.request.urlopen(url, timeout=60) as response:  # noqa: S310
        return response.read()


def fetch(upstream_path):
    """Store one file under its flat name; raise ValueError when it cannot."""
    expected = json.loads(get(f"{INFO_URL}{upstream_path}/"))["checksum"]
    body = get(f"{RAW_URL}{upstream_path}")
    if hashlib.sha256(body).hexdigest() != expected:
        raise ValueError("checksum differs from the published one")
    target = SOURCES / f"v011_{Path(upstream_path).name}"
    if target.exists() and target.read_bytes() != body:
        raise ValueError(f"{target.name} differs and stays as archived")
    target.write_bytes(body)


def main(paths):
    failed = False
    for path in paths:
        try:
            fetch(path)
        except (OSError, ValueError, KeyError, http.client.HTTPException) as error:
            print(f"{path}: {error}", file=sys.stderr)
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
