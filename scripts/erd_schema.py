"""Copy a module and its base for the data dictionary, without `tree_root`.

LinkML draws a module ERD from the tree root alone, and the root `Resource`
references no class, so the diagram would hold one box.

Usage: erd_schema.py <module> <schema dir> <target dir>
"""

import sys
from pathlib import Path


def copy_without_root(module, schemas, target):
    """Return the path of the module copy in `target`."""
    target.mkdir(parents=True, exist_ok=True)
    for name in ("base", module):
        lines = (schemas / f"{name}.yaml").read_text(encoding="utf-8").splitlines(True)
        kept = [line for line in lines if line.strip() != "tree_root: true"]
        (target / f"{name}.yaml").write_text("".join(kept), encoding="utf-8")
    return target / f"{module}.yaml"


def main(argv):
    module, schemas, target = argv
    copy_without_root(module, Path(schemas), Path(target))


if __name__ == "__main__":
    main(sys.argv[1:])
