"""Published text names no internal document, plan, requirement or work unit.

Covers docs/*.md, README.md, CHANGELOG.md and every docstring under src.
"""

import ast
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent

INTERNAL = {
    "requirement id": r"\b(?:AC|FR|NFR|D)-\d+\b",
    "plan phase": r"(?i)\bphase \d+\b|\bplan phases?\b",
    "work lane": r"(?i)\bwork lanes?\b|\blane [a-z0-9]\b",
    "release gate": r"(?i)\brelease gates?\b",
    "design document": r"\bSPARC\b|(?i:\bdesign doc(?:ument)?s?\b)",
    "hard-coded count": r"(?i)\b\d+ (?:classes|slots|enums)\b",
}


def docstrings(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    kinds = (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
    found = [ast.get_docstring(n) for n in ast.walk(tree) if isinstance(n, kinds)]
    return "\n".join(text for text in found if text)


def published():
    pages = [*sorted((ROOT / "docs").glob("*.md")), ROOT / "README.md"]
    pages.append(ROOT / "CHANGELOG.md")
    texts = {str(p.relative_to(ROOT)): p.read_text(encoding="utf-8") for p in pages}
    for path in sorted((ROOT / "src").rglob("*.py")):
        texts[str(path.relative_to(ROOT))] = docstrings(path)
    return texts


@pytest.mark.parametrize("kind", INTERNAL)
def test_no_internal_wording(kind):
    pattern = re.compile(INTERNAL[kind])
    hits = [
        f"{name}: {match.group(0)}"
        for name, text in published().items()
        for match in pattern.finditer(text)
    ]
    assert hits == []
