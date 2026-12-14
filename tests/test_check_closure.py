"""The closure check and each of its exit codes."""

import functools
import http.server
import threading
from pathlib import Path

import check_closure
import pytest

FIXTURES = Path(__file__).parent / "data" / "closure"
W3ID = "https://w3id.org/semanticdesktop/"


def write(folder, name, body, ident=None):
    path = folder / f"{name}.yaml"
    path.write_text(
        f"id: {ident or W3ID + name}\nname: {name}\n{body}", encoding="utf-8"
    )
    return path


def run(*paths):
    return check_closure.main([str(p) for p in paths])


@pytest.fixture
def base(tmp_path):
    return write(tmp_path, "base", "imports: [linkml:types]\nclasses: {Resource: {}}\n")


def test_clean_closure_exits_0(tmp_path, base, capsys):
    module = write(
        tmp_path,
        "nco",
        "imports: [linkml:types, base]\nclasses: {Contact: {}}\nenums: {KindEnum: {}}\n",
    )
    assert run(base, module) == 0
    assert capsys.readouterr().err == ""


def test_duplicate_fixture_exits_1_naming_both_schemas(capsys):
    assert run(FIXTURES / "duplicate_a.yaml") == 1
    lines = capsys.readouterr().err.splitlines()
    for name in ("Task", "creator"):
        (line,) = [ln for ln in lines if ln.startswith(f"{name}:")]
        assert "duplicate_a.yaml" in line
        assert "duplicate_b.yaml" in line


def test_one_name_in_two_categories_exits_1(tmp_path, capsys):
    path = write(tmp_path, "nco", "classes: {role: {}}\nslots: {role: {}}\n")
    assert run(path) == 1
    assert capsys.readouterr().err.startswith("role:")


def test_slot_with_the_name_of_a_linkml_type_exits_0(tmp_path, capsys):
    path = write(tmp_path, "ncal", "slots: {date: {}, time: {}}\n")
    assert run(path) == 0
    assert capsys.readouterr().err == ""


@pytest.mark.parametrize(
    "body",
    [
        "classes: {date: {}}\n",
        "enums: {date: {}}\n",
        "types: {date: {typeof: string}}\n",
        "slots: {date: {}}\nclasses: {date: {}}\n",
    ],
)
def test_other_element_with_the_name_of_a_linkml_type_exits_1(tmp_path, body, capsys):
    path = write(tmp_path, "ncal", body)
    assert run(path) == 1
    err = capsys.readouterr().err
    assert err.startswith("date:")
    assert "linkml:types" in err


def test_unreadable_linkml_types_exits_3(tmp_path, base, monkeypatch, capsys):
    monkeypatch.setattr(check_closure, "LINKML_SCHEMAS", tmp_path / "absent")
    assert run(base) == 3
    assert "types.yaml" in capsys.readouterr().err


def test_module_importing_a_module_exits_2(tmp_path, base, capsys):
    write(tmp_path, "pimo", "imports: [base]\n")
    module = write(tmp_path, "tmo", "imports: [base, pimo]\n")
    assert run(module) == 2
    assert "tmo.yaml imports pimo" in capsys.readouterr().err


@pytest.mark.parametrize(
    ("imports", "message"),
    [
        ("[absent]", "absent.yaml"),
        ("[linkml:absent]", "absent.yaml"),
        ("[unknown:thing]", "unknown prefix in import unknown:thing"),
    ],
)
def test_unresolvable_import_exits_3(tmp_path, imports, message, capsys):
    path = write(tmp_path, "nco", f"imports: {imports}\n")
    assert run(path) == 3
    assert message in capsys.readouterr().err


def test_missing_file_exits_3(tmp_path, capsys):
    assert run(tmp_path / "absent.yaml") == 3
    assert "absent.yaml" in capsys.readouterr().err


def test_unparsable_file_exits_3(tmp_path, capsys):
    path = tmp_path / "broken.yaml"
    path.write_text("classes: [", encoding="utf-8")
    assert run(path) == 3
    assert "broken.yaml" in capsys.readouterr().err


@pytest.fixture
def served(tmp_path):
    handler = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(tmp_path)
    )
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()
    server.server_close()


def test_url_import_is_walked(tmp_path, served, capsys):
    write(tmp_path, "base", "classes: {Resource: {}}\n")
    write(tmp_path, "nco", "imports: [base]\nclasses: {Task: {}}\n")
    consumer = write(
        tmp_path,
        "consumer",
        f"imports: ['{served}/nco']\nclasses: {{Task: {{}}}}\n",
        ident="https://example.org/consumer",
    )
    assert run(consumer) == 1
    assert f"{served}/nco" in capsys.readouterr().err


def test_unreachable_url_exits_3(tmp_path, served, capsys):
    consumer = write(tmp_path, "consumer", f"imports: ['{served}/absent']\n")
    assert run(consumer) == 3
    assert "absent" in capsys.readouterr().err


@pytest.mark.parametrize(
    "body",
    [
        "classes: {Task: {}, Task: {}}\n",
        "classes: {Task: {}}\nclasses: {Other: {}}\nslots: {Task: {}}\n",
    ],
)
def test_name_repeated_within_a_file_exits_1(tmp_path, body, capsys):
    assert run(write(tmp_path, "nco", body)) == 1
    assert capsys.readouterr().err.startswith("Task:")


def test_boolean_looking_name_is_a_name(tmp_path):
    assert run(write(tmp_path, "nco", "slots: {on: {}, 2: {}}\n")) == 0


@pytest.mark.parametrize("body", ["imports: [1]\n", "classes: 5\n"])
def test_malformed_schema_exits_3(tmp_path, body, capsys):
    assert run(write(tmp_path, "nco", body)) == 3
    assert "nco.yaml" in capsys.readouterr().err


def test_no_arguments_exits_3(capsys):
    assert run() == 3
    assert "no schema" in capsys.readouterr().err


def test_scalar_import_is_followed(tmp_path, base):
    assert run(write(tmp_path, "nco", "imports: base\n")) == 0


def test_linkml_types_by_address_is_counted_once(tmp_path):
    path = write(tmp_path, "nco", "imports: ['https://w3id.org/linkml/types']\n")
    assert run(path) == 0


def test_one_schema_reached_two_ways_is_counted_once(tmp_path, base, served):
    write(tmp_path, "mid", "imports: [base]\n", ident="https://example.org/mid")
    consumer = write(
        tmp_path,
        "consumer",
        f"prefixes: {{here: '{served}/'}}\nimports: [mid, 'here:base']\n",
        ident="https://example.org/consumer",
    )
    assert run(consumer) == 0


def test_module_reached_through_a_helper_exits_2(tmp_path, capsys):
    write(tmp_path, "pimo", "classes: {Task: {}}\n")
    write(tmp_path, "helper", "imports: [pimo]\n", ident="https://example.org/h")
    module = write(tmp_path, "tmo", "imports: [helper]\nclasses: {Task: {}}\n")
    assert run(module) == 2
    assert "tmo.yaml imports helper" in capsys.readouterr().err
