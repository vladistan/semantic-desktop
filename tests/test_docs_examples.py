"""Every python code block in docs/*.md runs."""

import re
import textwrap
from pathlib import Path

import pytest

DOCS = Path(__file__).parent.parent / "docs"
BLOCK = re.compile(r"^[ \t]*```python\n(.*?)^[ \t]*```", re.DOTALL | re.MULTILINE)
PAGES = sorted(DOCS.glob("*.md"))


@pytest.mark.parametrize("page", PAGES, ids=lambda page: page.name)
def test_python_blocks_run(page):
    # The blocks of one page share a namespace, in page order.
    namespace = {}
    for block in BLOCK.findall(page.read_text(encoding="utf-8")):
        code = compile(textwrap.dedent(block), str(page), "exec")
        exec(code, namespace)  # noqa: S102
