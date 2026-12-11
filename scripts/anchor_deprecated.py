"""Give each struck-through heading the anchor that links to its class use.

Usage: anchor_deprecated.py <page.md>...
The data dictionary generator marks a deprecated class in its heading. That text
changes the heading's anchor, so links to the class name find no target.
"""

import re
import sys
from pathlib import Path

HEADING = re.compile(r"^(#+ ~~(\w+)~~ _\(deprecated\)_)$", re.MULTILINE)


def anchored(text):
    return HEADING.sub(lambda m: f"{m[1]} {{ #{m[2].lower()} }}", text)


def main(argv):
    # A build step with a plain file list, so no CLI framework dependency.
    for name in argv:
        page = Path(name)
        page.write_text(anchored(page.read_text(encoding="utf-8")), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
