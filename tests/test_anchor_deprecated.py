"""A deprecated class keeps the anchor of its name."""

import anchor_deprecated
import pytest


def test_struck_heading_gets_the_name_anchor_once(tmp_path):
    page = tmp_path / "index.md"
    page.write_text("### ~~OldThing~~ _(deprecated)_\n\n### Thing\n", encoding="utf-8")
    for _ in range(2):
        assert anchor_deprecated.main([str(page)]) == 0
    assert page.read_text(encoding="utf-8") == (
        "### ~~OldThing~~ _(deprecated)_ { #oldthing }\n\n### Thing\n"
    )


@pytest.mark.parametrize("theme", ["", '%%{init: {"theme": "base"}}%%\n'])
def test_empty_class_diagram_section_is_dropped(tmp_path, theme):
    page = tmp_path / "index.md"
    empty = f"## Class Diagram\n\n```mermaid\n{theme}classDiagram\n```\n\n"
    drawn = "```mermaid\nclassDiagram\n    A <|-- B\n```\n"
    page.write_text(f"# NSO\n\n{empty}## ERD Diagram\n\n{drawn}", encoding="utf-8")
    assert anchor_deprecated.main([str(page)]) == 0
    assert page.read_text(encoding="utf-8") == f"# NSO\n\n## ERD Diagram\n\n{drawn}"


def test_legend_does_not_name_a_fill_colour(tmp_path):
    page = tmp_path / "index.md"
    page.write_text("there, the class itself has a yellow fill.\n", encoding="utf-8")
    assert anchor_deprecated.main([str(page)]) == 0
    assert (
        page.read_text(encoding="utf-8") == "there, the class itself is highlighted.\n"
    )
