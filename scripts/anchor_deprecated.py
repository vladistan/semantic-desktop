"""Repair a generated data dictionary page.

Usage: anchor_deprecated.py <page.md>...
The data dictionary generator marks a deprecated class in its heading. That text
changes the heading's anchor, so links to the class name find no target.
A module without classes gets a class diagram with no line, which the diagram
server refuses; that section is dropped.
The legend names the default fill of a focused class; the theme sets another.
"""

import re
import sys
from pathlib import Path

HEADING = re.compile(r"^(#+ ~~(\w+)~~ _\(deprecated\)_)$", re.MULTILINE)

# The line before `classDiagram` sets the diagram theme.
EMPTY_DIAGRAM = re.compile(
    r"## Class Diagram\n\n```mermaid\n(?:%%\{init:.*\n)?classDiagram\n```\n\n"
)

LEGEND_FILL = ("the class itself has a yellow fill", "the class itself is highlighted")


def anchored(text):
    return HEADING.sub(lambda m: f"{m[1]} {{ #{m[2].lower()} }}", text)


def main(argv):
    # A build step with a plain file list, so no CLI framework dependency.
    for name in argv:
        page = Path(name)
        text = page.read_text(encoding="utf-8")
        text = EMPTY_DIAGRAM.sub("", text).replace(*LEGEND_FILL)
        page.write_text(anchored(text), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
