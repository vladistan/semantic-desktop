"""Keep a field named like a date type from hiding that type.

Usage: unshadow_types.py <model.py>...
In a Pydantic class, `date: Optional[date]` reads `date` as the field itself, so
the field accepts any value. The annotations use an alias of the type instead.
"""

import re
import sys
from pathlib import Path

TYPES = ("date", "time")
ANNOTATION = re.compile(r"^(    \w+: )(.*?)( = Field\()", re.MULTILINE)


def unshadowed(text):
    hidden = [n for n in TYPES if re.search(rf"^    {n}: ", text, re.MULTILINE)]
    if not hidden:
        return text
    names = "|".join(hidden)
    text = ANNOTATION.sub(
        lambda m: m[1] + re.sub(rf"\b({names})\b", r"\1_type", m[2]) + m[3], text
    )
    aliases = ", ".join(f"{n} as {n}_type" for n in hidden)
    start = text.index("from datetime import")
    return f"{text[:start]}from datetime import {aliases}\n{text[start:]}"


def main(argv):
    # A build step with a plain file list, so no CLI framework dependency.
    for name in argv:
        model = Path(name)
        model.write_text(
            unshadowed(model.read_text(encoding="utf-8")), encoding="utf-8"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
