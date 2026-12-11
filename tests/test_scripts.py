"""The refactor-safety and site checks."""

import check_comments
import check_paths
import check_site
import check_usage
import induced_slots


def test_case_collisions():
    assert check_paths.collisions(["a/Role.md", "a/role.md", "b"]) == [
        ["a/Role.md", "a/role.md"]
    ]
    assert "justfile" in check_paths.project_paths()


def test_slot_usage_descriptions():
    schema = {"classes": {"A": {"slot_usage": {"x": {"description": "d"}}}, "B": None}}
    assert check_usage.usage_descriptions(schema) == ["A.x"]


def test_induced_slot_differences(tmp_path):
    schema = tmp_path / "s.yaml"
    schema.write_text(
        "id: https://example.org/s\nname: s\nprefixes: {linkml: 'https://w3id.org/linkml/'}\n"
        "imports: [linkml:types]\ndefault_range: string\n"
        "slots: {x: {annotations: {k: v}}}\nclasses: {A: {slots: [x]}}\n",
        encoding="utf-8",
    )
    before = induced_slots.snapshot(str(schema))
    assert induced_slots.compare(before, before) == []
    after = {"A": {"x": {**before["A"]["x"], "required": True}, "y": {}}, "B": {}}
    assert induced_slots.compare(before, after) == [
        "A.x.required: None -> True",
        "A.y: slot added",
        "B: class added",
    ]
    assert induced_slots.compare(after, before)[1] == "A.y: slot removed"
    assert induced_slots.plain([1, object]) == [1, str(object)]


def test_comment_stripping():
    sql = "select 1 -- c\n/* d */ , 'a''b', $q$ x $q$"
    assert check_comments.strip_sql(sql) == "select 1\n , 'a''b', $q$ x $q$"
    shell = 'echo "\\" #k" \'#k\' \\# # gone\n#!keep'
    assert check_comments.strip_shell(shell) == 'echo "\\" #k" \'#k\' \\#\n#!keep'
    assert check_comments.strip_python('def f():\n    """d"""') == (
        check_comments.strip_python("def f():\n    pass  # c")
    )
    assert check_comments.first_difference("a\nb", "a\nc") == 2


def test_comment_check_against_head(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    check_comments.git("init", "-q")
    path = tmp_path / "m.py"
    path.write_text("x = 1\n", encoding="utf-8")
    assert check_comments.check("m.py") == "skipped: not in HEAD"
    check_comments.git("add", "m.py")
    check_comments.git(
        "-c", "user.name=t", "-c", "user.email=t@example.org", "commit", "-qm", "m"
    )
    path.write_text("x = 1  # c\n", encoding="utf-8")
    assert check_comments.check("m.py") == "ok"
    path.write_text("x = 2\n", encoding="utf-8")
    assert check_comments.check("m.py").startswith("CHANGED: code differs")
    path.write_text("x = (\n", encoding="utf-8")
    assert check_comments.check("m.py").startswith("CHANGED: does not parse")


def test_site_images(tmp_path, monkeypatch):
    (tmp_path / "a.svg").write_text("<svg/>", encoding="utf-8")
    (tmp_path / "index.html").write_text(
        '<img src="a.svg"><img src="/a.svg?v=1"><img src="https://example.org/x">'
        '<img src="gone.svg"><img src="data:,">',
        encoding="utf-8",
    )
    monkeypatch.setattr(check_site, "SITE", tmp_path)
    assert check_site.check_images() == (5, 1, 1)
