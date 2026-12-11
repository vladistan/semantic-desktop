"""A deprecated class keeps the anchor of its name."""

import anchor_deprecated


def test_struck_heading_gets_the_name_anchor_once(tmp_path):
    page = tmp_path / "index.md"
    page.write_text("### ~~OldThing~~ _(deprecated)_\n\n### Thing\n", encoding="utf-8")
    for _ in range(2):
        assert anchor_deprecated.main([str(page)]) == 0
    assert page.read_text(encoding="utf-8") == (
        "### ~~OldThing~~ _(deprecated)_ { #oldthing }\n\n### Thing\n"
    )
