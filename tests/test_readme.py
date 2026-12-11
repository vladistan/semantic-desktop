"""The README states the adaptation terms and the origin of each saved copy."""

from pathlib import Path

import pytest

README = (Path(__file__).parent.parent / "README.md").read_text(encoding="utf-8")


def section(title):
    return README.split(f"\n## {title}\n", 1)[1].split("\n## ", 1)[0]


def licence_row(files):
    rows = section("Licences").splitlines()
    (row,) = [line for line in rows if line.startswith("|") and files in line]
    return row


@pytest.mark.parametrize(
    "statement",
    ["attributed adaptation", "BSD-style terms", "no endorsement"],
)
def test_adaptation_statement(statement):
    assert statement in " ".join(README.split())


@pytest.mark.parametrize(
    ("files", "origin"),
    [
        (
            "`sources/https___oscaf.sourceforge.net_*.html`",
            "https://oscaf.sourceforge.net/",
        ),
        ("`sources/http___web.archive.org_*`", "https://web.archive.org/"),
        (
            "`sources/https___sources.debian.org_src_*`",
            "https://sources.debian.org/src/",
        ),
    ],
)
def test_saved_copy_row(files, origin):
    row = licence_row(files)
    assert origin in row
    assert "BSD-style or CC BY-SA 3.0" in row
    assert "removed on request" in row
