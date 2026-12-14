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
from linkml.generators.pydanticgen import PydanticGenerator
from linkml.generators.pythongen import PythonGenerator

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
        ("ex:when a nrl:AsymmetricProperty .", "ex#when"),
        ("ex:Base a nrl:TransitiveProperty .", "ex#Base"),
        ("ex:untyped rdfs:label 'x' .", "ex#untyped"),
        ("ex:when rdfs:domain ex:Aside .", "ex#when"),
        ("ex:loose rdfs:range xsd:gYear .", "ex#loose"),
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


def test_module_name_that_differs_from_the_namespace_exits_5(project, capsys):
    assert run(module="zzz") == 5
    assert "zzz" in capsys.readouterr().err
    assert not (project / "zzz.yaml").exists()


def test_index_namespace_must_match_the_graph(project, tmp_path, capsys):
    source = tmp_path / "ex.trig.in"
    text = (FIXTURE / "ex.trig.in").read_text(encoding="utf-8")
    source.write_text(text.replace("test/ex#", "other/ex#"), encoding="utf-8")
    assert run(source) == 3
    assert "namespace" in capsys.readouterr().err


PREFIXES = (
    "@prefix system: <http://protege.stanford.edu/system#> .\n"
    "@prefix pimo: <http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#> .\n"
)
NRL_URI = "http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#"
XSD_URI = "http://www.w3.org/2001/XMLSchema#"


@pytest.fixture
def imported(project, tmp_path):
    """Import the fixture graph with extra triples, and return the draft."""

    def build(addition):
        text = (FIXTURE / "ex.trig.in").read_text(encoding="utf-8")
        text = text.replace("ex: {\n", f"ex: {{\n{addition}\n")
        source = tmp_path / "ex.trig.in"
        source.write_text(PREFIXES + text, encoding="utf-8")
        (project / "ex.yaml").unlink(missing_ok=True)
        assert run(source) == 0
        module = str(project / "ex.yaml")
        assert check_closure.main([module]) == 0
        assert OwlSchemaGenerator(module).serialize()
        return yaml.safe_load((project / "ex.yaml").read_text(encoding="utf-8"))

    return build


def test_property_characteristics(imported):
    slots = imported(
        "ex:partOf a nrl:TransitiveProperty . ex:hasPart a nrl:SymmetricProperty ."
    )["slots"]
    assert slots["partOf"]["transitive"] is True
    assert slots["hasPart"]["symmetric"] is True


@pytest.mark.parametrize(
    "kind",
    [
        "DefiningProperty",
        "NonDefiningProperty",
        "FunctionalProperty",
        "InverseFunctionalProperty",
    ],
)
def test_other_property_types_are_annotated(imported, kind):
    slot = imported(f"ex:any a nrl:{kind} .")["slots"]["any"]
    assert slot["annotations"] == {"source_property_type": f"{NRL_URI}{kind}"}


def test_two_property_types_are_listed(imported):
    slot = imported("ex:any a nrl:FunctionalProperty, nrl:DefiningProperty .")
    assert slot["slots"]["any"]["annotations"]["source_property_type"] == (
        f"{NRL_URI}DefiningProperty {NRL_URI}FunctionalProperty"
    )


@pytest.mark.parametrize(
    ("triple", "kind", "element", "tag", "value"),
    [
        ("ex:Base system:role 'abstract' .", "classes", "Base", "role", "abstract"),
        (
            "ex:Base pimo:classRole ex:red .",
            "classes",
            "Base",
            "classRole",
            f"{SOURCE_NS}ex#red",
        ),
        ("ex:any nao:userVisible 'false' .", "slots", "any", "userVisible", "false"),
    ],
)
def test_source_predicate_is_annotated(imported, triple, kind, element, tag, value):
    assert imported(triple)[kind][element]["annotations"][tag] == value


def test_several_super_properties(imported):
    slot = imported("ex:any rdfs:subPropertyOf ex:when, ex:name .")["slots"]["any"]
    assert slot["is_a"] == "name"
    assert slot["mixins"] == ["when"]


def test_duration_range(imported, project):
    draft = imported("ex:loose rdfs:range xsd:duration .")
    assert draft["slots"]["loose"]["range"] == "xsdDuration"
    base = yaml.safe_load((project / "base.yaml").read_text(encoding="utf-8"))
    assert base["types"]["xsdDuration"]["uri"] == "xsd:duration"
    assert base["types"]["xsdDuration"]["typeof"] == "string"


def test_long_range_is_integer(imported):
    draft = imported("ex:loose rdfs:range xsd:long .")
    assert draft["slots"]["loose"]["range"] == "integer"


def test_two_ranges_warn_and_keep_both(imported, capsys):
    slot = imported("ex:loose rdfs:range xsd:string, mod:Thing .")["slots"]["loose"]
    assert slot["range"] == "Resource"
    assert slot["annotations"]["range_term"] == f"{W3ID}mod#Thing {XSD_URI}string"
    assert "ex#loose" in capsys.readouterr().err


def test_foreign_subjects_are_skipped_and_recorded(imported, capsys):
    draft = imported("far:alien a rdf:Property . rdfs:Class rdfs:label 'c' .")
    assert draft["annotations"]["skipped_subjects"].split() == [
        f"{SOURCE_NS}far#alien",
        "http://www.w3.org/2000/01/rdf-schema#Class",
    ]
    assert "alien" not in draft["slots"]
    assert "far#alien" in capsys.readouterr().err


@pytest.mark.parametrize(
    ("labels", "title"),
    [
        ('"Zeit"@de, "Time"@en', "Time"),
        ('"Zeit"@de, "plain"', "plain"),
        ('"Zeit"@de', "Zeit"),
    ],
)
def test_title_prefers_english_or_untagged(imported, labels, title):
    draft = imported(f"ex:Aside rdfs:label {labels} .")
    assert draft["classes"]["Aside"]["title"] == title


def test_no_label_no_title(imported):
    assert "title" not in imported("")["classes"]["Aside"]


@pytest.mark.parametrize(
    "vocab",
    [
        "nco",
        "pimo",
        "tmo",
        "ncal",
        "nie",
        "nao",
        "nrl",
        "nfo",
        "nuao",
        "nso",
        "ndo",
        "nmm",
        "nmo",
    ],
)
def test_every_archived_source_imports(tmp_path, monkeypatch, capsys, vocab):
    monkeypatch.setattr(import_vocab, "SCHEMA_DIR", tmp_path)
    shutil.copy(ROOT / "src/semanticdesktop/schema/base.yaml", tmp_path)
    assert run(ROOT / f"sources/v011_{vocab}.trig.in", vocab) == 0
    module = tmp_path / f"{vocab}.yaml"
    capsys.readouterr()
    # The ncal slot `date` has the name of a LinkML type.
    clashes = ["date"] if vocab == "ncal" else []
    assert check_closure.main([str(module)]) == len(clashes)
    report = capsys.readouterr().err.splitlines()
    assert [line.split(":")[0] for line in report] == clashes
    assert OwlSchemaGenerator(str(module)).serialize()
    linter = Path(sys.executable).parent / "linkml-lint"
    result = subprocess.run(
        [linter, "-c", ROOT / ".linkmllint.yaml", module],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout
    for generator in (PydanticGenerator, PythonGenerator):
        code = generator(str(module)).serialize()
        compile(code, vocab, "exec")
