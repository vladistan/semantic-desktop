"""Fail when two paths in the project differ only by letter case.

Such paths collide on a case-insensitive file system. Git then shows changes that do not exist.
"""

import collections
import subprocess
import sys
from pathlib import Path


def project_paths():
    out = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "."],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    return [line for line in out.splitlines() if line]


def built_paths(site):
    """Return the files of a built site; a missing folder holds none."""
    return [p.as_posix() for p in Path(site).rglob("*") if p.is_file()]


def collisions(paths):
    """Return the groups of file and folder names that match when case is ignored."""
    names = set()
    for path in paths:
        parts = path.split("/")
        for i in range(1, len(parts) + 1):
            names.add("/".join(parts[:i]))
    groups = collections.defaultdict(list)
    for name in names:
        groups[name.casefold()].append(name)
    return sorted(sorted(g) for g in groups.values() if len(g) > 1)


if __name__ == "__main__":
    found = collisions(project_paths() + built_paths("tmp/site"))
    print(f"case collisions={len(found)}")
    for group in found:
        print("  " + "  <->  ".join(group))
    sys.exit(1 if found else 0)
