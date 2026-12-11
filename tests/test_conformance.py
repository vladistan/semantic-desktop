"""Each vocabulary module matches its source graph."""

import copy
import re
from pathlib import Path

import conformance
import import_vocab
import pytest
import yaml

ROOT = Path(__file__).parent.parent
SCHEMAS = ROOT / "src/semanticdesktop/schema"
FIXTURE = Path(__file__).parent / "data" / "importer"


def listed_modules():
    text = (ROOT / "justfile").read_text(encoding="utf-8")
    return re.search(r'^modules := "(.*)"$', text, re.MULTILINE).group(1).split()


def load(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def source_file(module):
    return f"v011_{module}.trig.in"


def records():
    return {r["path"]: r for r in load(ROOT / "sources/index.yaml")}


MODULES = {name: load(SCHEMAS / f"{name}.yaml") for name in listed_modules()}
MODELLED = {s["prefixes"][f"legacy_{m}"]: m for m, s in MODULES.items()}


@pytest.fixture(scope="module")
def sources():
    return {
        m: conformance.Source(
            conformance.graph_of(ROOT / "sources" / source_file(m)), m, MODELLED
        )
        for m in MODULES
    }


def test_module_list_equals_module_files():
    files = sorted(p.stem for p in SCHEMAS.glob("*.yaml") if p.stem != "base")
    assert sorted(listed_modules()) == files


@pytest.mark.parametrize("module", MODULES)
@pytest.mark.parametrize("check", conformance.CHECKS)
def test_module_matches_source(sources, module, check):
    assert conformance.CHECKS[check](MODULES[module], sources[module]) == []


@pytest.mark.parametrize("module", MODULES)
def test_module_header(sources, module):
    record = records()[source_file(module)]
    assert record["module"] == module
    found = conformance.check_header(MODULES[module], sources[module], record)
    assert found == []


def test_nco_holds_three_deprecated_elements():
    nco = MODULES["nco"]
    found = [n for n, e, _ in conformance.elements(nco) if "deprecated" in e]
    assert len(found) == 3


def test_reference_into_a_modelled_vocabulary_uses_its_w3id_address():
    task = MODULES["tmo"]["classes"]["Task"]
    assert task["is_a"] == "Resource"
    assert task["broad_mappings"] == [f"{conformance.W3ID}pimo#Task"]


@pytest.mark.parametrize("module", MODULES)
def test_no_reference_keeps_the_source_address_of_a_modelled_term(module):
    schema = MODULES[module]
    stale = []
    for name, element, _ in conformance.elements(schema):
        referred = list(element.get("broad_mappings", []))
        for key in ("domain_term", "range_term", "instances_of"):
            referred += (conformance.annotation(element, key) or "").split()
        stale += [
            f"{name}: {value}"
            for value in referred
            if conformance.expand(schema, value).startswith(tuple(MODELLED))
        ]
    assert stale == []


@pytest.fixture
def fixture_module(tmp_path, monkeypatch):
    """Import the graph that holds one construct per mapping rule."""
    monkeypatch.setattr(import_vocab, "INDEX", FIXTURE / "index.yaml")
    monkeypatch.setattr(import_vocab, "JUSTFILE", FIXTURE / "justfile")
    monkeypatch.setattr(import_vocab, "SCHEMA_DIR", tmp_path)
    (tmp_path / "base.yaml").write_bytes((SCHEMAS / "base.yaml").read_bytes())
    assert import_vocab.main([str(FIXTURE / "ex.trig.in"), "ex"]) == 0
    schema = load(tmp_path / "ex.yaml")
    modelled = {"http://www.semanticdesktop.org/ontologies/test/mod#": "mod"}
    graph = conformance.graph_of(FIXTURE / "ex.trig.in")
    return schema, conformance.Source(graph, "ex", modelled)


@pytest.mark.parametrize("check", conformance.CHECKS)
def test_imported_fixture_passes(fixture_module, check):
    assert conformance.CHECKS[check](*fixture_module) == []


@pytest.mark.parametrize(
    ("check", "path", "value", "finding"),
    [
        ("uris", ("slots", "name", "exact_mappings"), [], "name.exact_mappings"),
        ("classes", ("classes", "Both", "mixins"), [], "Both.is_a and mixins"),
        ("domains", ("classes", "Base", "slots"), [], "Base.slots"),
        ("ranges", ("slots", "when", "range"), "string", "when.range"),
        ("cardinality", ("slots", "name", "required"), False, "name.required"),
        ("properties", ("slots", "nick", "is_a"), "when", "nick.is_a"),
        ("deprecated", ("classes", "Base", "deprecated"), "x", "module.deprecated"),
    ],
)
def test_difference_names_the_element_and_field(
    fixture_module, check, path, value, finding
):
    schema, source = fixture_module
    edited = copy.deepcopy(schema)
    section, name, field = path
    edited[section][name][field] = value
    (found,) = conformance.CHECKS[check](edited, source)
    assert found.startswith(finding)
