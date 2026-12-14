"""One query per competency question, compared with a recorded answer."""

from pathlib import Path

import conformance
import pytest
import yaml
from linkml_runtime import SchemaView

ROOT = Path(__file__).parent.parent
ANSWERS = Path(__file__).parent / "data" / "cq"
MODULES = (
    "nrl",
    "nao",
    "nie",
    "nco",
    "pimo",
    "tmo",
    "nfo",
    "nuao",
    "nso",
    "ndo",
    "nmm",
    "nmo",
    "ncal",
    "nexif",
    "nid3",
)
VIEWS = {
    m: SchemaView(str(ROOT / f"src/semanticdesktop/schema/{m}.yaml")) for m in MODULES
}


def answers(question):
    return yaml.safe_load((ANSWERS / f"{question}.yaml").read_text(encoding="utf-8"))


def cases(question):
    return pytest.mark.parametrize(
        ("asked", "answer"),
        list(answers(question).items()),
        ids=list(answers(question)),
    )


def terms(module):
    """Yield the name, element and URI of each term the module defines."""
    schema = VIEWS[module].schema
    for name, cls in schema.classes.items():
        if cls.class_uri and name != "Resource":
            yield name, cls, cls.class_uri
    for name, slot in schema.slots.items():
        if slot.slot_uri and name != "id":
            yield name, slot, slot.slot_uri
    for enum in schema.enums.values():
        for name, value in enum.permissible_values.items():
            yield name, value, value.meaning


def names(module):
    return {name for name, _, _ in terms(module)}


def note(element, key):
    found = element.annotations
    return found[key].value if found and key in found else None


def replacements(legacy):
    """Return the w3id terms that map exactly to a legacy URI."""
    return sorted(
        {
            view.expand_curie(uri)
            for module, view in VIEWS.items()
            for _, element, uri in terms(module)
            if legacy in map(view.expand_curie, element.exact_mappings)
        }
    )


def signature(term):
    """Return the domain, range and cardinality of a property."""
    module, name = term.split(":")
    slot = VIEWS[module].schema.slots[name]
    domain = slot.domain or note(slot, "domain_term")
    declared = note(slot, "range_declared") != "false"
    return {
        "domain": domain or "none declared",
        "range": (note(slot, "range_term") or slot.range)
        if declared
        else "none declared",
        "multivalued": bool(slot.multivalued),
        "required": bool(slot.required),
    }


def superclasses(term):
    module, name = term.split(":")
    cls = VIEWS[module].schema.classes[name]
    parents = [cls.is_a, *cls.mixins, *cls.broad_mappings]
    return sorted(str(p) for p in parents if p)


def missing_names(module):
    """Return the source terms that the module lacks under their own name."""
    source = conformance.Source(
        conformance.graph_of(ROOT / f"sources/v011_{module}.trig.in"), module, {}
    )
    wanted = {*source.classes, *source.properties, *source.individuals}
    return sorted(wanted - names(module))


@cases("cq1")
def test_cq1_replacement_for_a_legacy_uri(asked, answer):
    assert replacements(asked) == answer


@cases("cq2")
def test_cq2_classes_and_properties(asked, answer):
    schema = VIEWS[asked].schema
    assert sorted(set(schema.classes) - {"Resource"}) == answer["classes"]
    assert sorted(set(schema.slots) - {"id"}) == answer["properties"]


@cases("cq3")
def test_cq3_domain_range_and_cardinality(asked, answer):
    assert signature(asked) == answer


def test_cq3_address_location():
    assert signature("nco:addressLocation")["range"].endswith("wgs84_pos#Point")


@cases("cq4")
def test_cq4_superclasses(asked, answer):
    assert superclasses(asked) == answer


@cases("cq5")
def test_cq5_original_names_are_present(asked, answer):
    assert missing_names(asked) == answer["missing"]
    assert set(answer["present"]) <= names(asked)


@cases("cq6")
def test_cq6_provenance_and_licence(asked, answer):
    schema = VIEWS[asked].schema
    assert {
        "source_file": note(schema, "source_file"),
        "package": note(schema, "upstream_package"),
        "version": note(schema, "upstream_version"),
        "license": schema.license,
    } == answer


@cases("cq7")
def test_cq7_deprecated_terms(asked, answer):
    marked = sorted(name for name, element, _ in terms(asked) if element.deprecated)
    assert marked == answer["deprecated"]
    assert not set(answer["not_deprecated"]) & set(marked)
    assert set(answer["not_deprecated"]) <= names(asked)


@cases("cq8")
def test_cq8_module_version(asked, answer):
    assert VIEWS[asked].schema.version == answer


@cases("cq9")
def test_cq9_original_documentation(asked, answer):
    assert list(VIEWS[asked].schema.see_also) == answer
