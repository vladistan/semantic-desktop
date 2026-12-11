"""The importer writes one draft module per source graph, by fixed mapping rules."""

import shutil
import subprocess
import sys
from pathlib import Path

import check_closure
import import_vocab
import pytest
import yaml
from linkml.generators.owlgen import OwlSchemaGenerator

ROOT = Path(__file__).parent.parent
FIXTURE = Path(__file__).parent / "data" / "importer"
W3ID = "https://w3id.org/semanticdesktop/"
SOURCE_NS = "http://www.semanticdesktop.org/ontologies/test/"


@pytest.fixture
def project(tmp_path, monkeypatch):
    """A project with one modelled vocabulary, `mod`, and no module files."""
    monkeypatch.setattr(import_vocab, "INDEX", FIXTURE / "index.yaml")
    monkeypatch.setattr(import_vocab, "JUSTFILE", FIXTURE / "justfile")
    monkeypatch.setattr(import_vocab, "SCHEMA_DIR", tmp_path)
    shutil.copy(ROOT / "src/semanticdesktop/schema/base.yaml", tmp_path)
    return tmp_path


def run(source=FIXTURE / "ex.trig.in", module="ex"):
    return import_vocab.main([str(source), module])


@pytest.fixture
def draft(project):
    assert run() == 0
    return yaml.safe_load((project / "ex.yaml").read_text(encoding="utf-8"))


def test_draft_equals_the_recorded_module(project):
    assert run() == 0
    expected = (FIXTURE / "expected.yaml").read_text(encoding="utf-8")
    assert (project / "ex.yaml").read_text(encoding="utf-8") == expected


def test_superclasses(draft):
    both = draft["classes"]["Both"]
    assert both["is_a"] == "Aside"
    assert both["mixins"] == ["Base"]
    assert both["broad_mappings"] == [f"{SOURCE_NS}far#Thing", f"{W3ID}mod#Thing"]
    assert draft["classes"]["Base"]["is_a"] == "Resource"
    assert "deprecated" in draft["classes"]["Old"]


def test_properties(draft):
    slots = draft["slots"]
    assert slots["when"]["range"] == "datetime"
    assert slots["when"]["multivalued"] is False
    assert slots["when"]["required"] is False
    assert (slots["name"]["multivalued"], slots["name"]["required"]) == (False, True)
    assert slots["nick"]["required"] is True
    assert slots["nick"]["is_a"] == "name"
    assert slots["nick"]["annotations"] == {
        "domain_term": f"{W3ID}mod#Thing",
        "range_term": f"{SOURCE_NS}far#Thing",
    }
    assert "domain" not in slots["nick"]
    assert slots["items"]["range"] == "Resource"
    assert slots["any"]["range"] == "Resource"
    assert "annotations" not in slots["any"]
    assert slots["loose"]["annotations"] == {
        "domain_declared": "false",
        "range_declared": "false",
    }
    assert slots["partOf"]["inverse"] == "hasPart"
    assert "when" in draft["classes"]["Base"]["slots"]


def test_individuals(draft):
    enums = draft["enums"]
    assert set(enums) == {"AsideEnum", "BaseEnum", "ThingEnum"}
    assert enums["ThingEnum"]["annotations"] == {"instances_of": f"{W3ID}mod#Thing"}
    value = enums["ThingEnum"]["permissible_values"]["one"]
    assert value["meaning"] == "ex:one"
    assert value["exact_mappings"] == ["legacy_ex:one"]
    assert "deprecated" in value


def test_draft_is_a_valid_schema(project, draft):
    module = str(project / "ex.yaml")
    assert check_closure.main([module]) == 0
    assert OwlSchemaGenerator(module).serialize()
    linter = Path(sys.executable).parent / "linkml-lint"
    result = subprocess.run(
        [linter, "-c", ROOT / ".linkmllint.yaml", module],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout


def test_existing_target_exits_2(project, capsys):
    (project / "ex.yaml").write_text("kept", encoding="utf-8")
    assert run() == 2
    assert (project / "ex.yaml").read_text(encoding="utf-8") == "kept"
    assert "ex.yaml" in capsys.readouterr().err


@pytest.mark.parametrize(
    "name",
    [
        "base",
        "latest",
        "original",
        "licence",
        "changelog",
        "vocabularies",
        "404",
        "A-b",
    ],
)
def test_reserved_name_exits_4(project, name, capsys):
    before = sorted(project.iterdir())
    assert run(module=name) == 4
    assert sorted(project.iterdir()) == before
    assert name in capsys.readouterr().err


@pytest.mark.parametrize(
    ("addition", "named"),
    [
        ("ex:Base ex:unheardOf ex:Old .", "ex#Base"),
        ("ex:when a nrl:TransitiveProperty .", "ex#when"),
        ("ex:untyped rdfs:label 'x' .", "ex#untyped"),
        ("far:alien a rdf:Property .", "far#alien"),
        ("ex:when rdfs:domain ex:Aside .", "ex#when"),
        ("ex:when rdfs:range xsd:gYear .", "ex#when"),
        ("ex:any rdfs:subPropertyOf ex:name, ex:when .", "ex#any"),
        ("ex:Thing a rdfs:Class . ex:two a ex:Thing, mod:Thing .", "ThingEnum"),
        (
            "<http://www.semanticdesktop.org/ontologies/test/ex#v2/Base> a rdfs:Class .",
            "v2/Base",
        ),
        (
            "<http://www.semanticdesktop.org/ontologies/test/ex#v2/red> a ex:Base .",
            "v2/red",
        ),
        ("ex:Base nao:deprecated 'true' .", "ex#Base"),
        ("ex:any nrl:inverseProperty mod:other .", "ex#any"),
        ("ex:any nrl:inverseProperty ex:typo .", "ex#any"),
        ("ex:Aside rdfs:subClassOf 'ex:Base' .", "ex#Aside"),
        ("ex:Aside rdfs:subClassOf [] .", "ex#Aside"),
        ("ex:Aside rdfs:subClassOf ex:Aside .", "ex#Aside"),
        ("ex:loose rdfs:domain 'x' .", "ex#loose"),
        ("ex:loose rdfs:range 'x' .", "ex#loose"),
        ("ex:any nrl:maxCardinality 'one' .", "ex#any"),
    ],
)
def test_unmapped_construct_exits_3(project, tmp_path, addition, named, capsys):
    text = (FIXTURE / "ex.trig.in").read_text(encoding="utf-8")
    source = tmp_path / "ex.trig.in"
    source.write_text(text.replace("ex: {\n", f"ex: {{\n{addition}\n"), "utf-8")
    assert run(source) == 3
    assert named in capsys.readouterr().err
    assert not (project / "ex.yaml").exists()


@pytest.mark.parametrize(
    ("name", "text"),
    [("ex.trig.in", "not trig {"), ("ex.trig.in", ""), ("stray.trig.in", "")],
)
def test_unusable_source_exits_3(project, tmp_path, name, text, capsys):
    source = tmp_path / name
    source.write_text(text, encoding="utf-8")
    assert run(source) == 3
    assert name in capsys.readouterr().err


def test_module_name_must_match_the_source_namespace(project, capsys):
    assert run(module="zzz") == 3
    assert "zzz" in capsys.readouterr().err
    assert not (project / "zzz.yaml").exists()


def test_index_namespace_must_match_the_graph(project, tmp_path, capsys):
    source = tmp_path / "ex.trig.in"
    text = (FIXTURE / "ex.trig.in").read_text(encoding="utf-8")
    source.write_text(text.replace("test/ex#", "other/ex#"), encoding="utf-8")
    assert run(source) == 3
    assert "namespace" in capsys.readouterr().err
