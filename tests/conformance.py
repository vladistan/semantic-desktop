"""Compare a module with its source graph; each finding names an element and a field.

The rules are read from the graph here, apart from the importer that drafts modules.
"""

import re
from pathlib import Path

from rdflib import RDF, RDFS, XSD, Dataset, Namespace

W3ID = "https://w3id.org/semanticdesktop/"
SITE = "https://semanticdesktop.link/"
NRL = Namespace("http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#")
NAO = Namespace("http://www.semanticdesktop.org/ontologies/2007/08/15/nao#")
PIMO = Namespace("http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#")
PROTEGE = Namespace("http://protege.stanford.edu/system#")
XSD_TYPES = {
    "string": "string",
    "normalizedString": "string",
    "boolean": "boolean",
    "integer": "integer",
    "int": "integer",
    "long": "integer",
    "nonNegativeInteger": "integer",
    "float": "float",
    "double": "double",
    "decimal": "decimal",
    "date": "date",
    "dateTime": "datetime",
    "time": "time",
    "anyURI": "uri",
    "duration": "xsdDuration",
}
FLAGS = {"transitive": NRL.TransitiveProperty, "symmetric": NRL.SymmetricProperty}
NOTED = (
    NRL.DefiningProperty,
    NRL.NonDefiningProperty,
    NRL.FunctionalProperty,
    NRL.InverseFunctionalProperty,
)
NOTES = (PROTEGE.role, PIMO.classRole, NAO.userVisible)


def local(uri):
    return re.split(r"[#/]", str(uri))[-1]


def graph_of(source):
    """The metadata graph of the file names the graph that holds the terms."""
    dataset = Dataset()
    dataset.parse(Path(source), format="trig")
    (name,) = {o for _, p, o, _ in dataset.quads() if p == NRL.coreGraphMetadataFor}
    return dataset.graph(name)


class Source:
    """The terms of one source graph, and the vocabularies that are modelled."""

    def __init__(self, graph, module, modelled):
        self.graph = graph
        self.module = module
        self.namespace = str(graph.identifier)
        self.modelled = modelled
        subjects = set(graph.subjects())
        self.foreign = sorted(str(s) for s in subjects if not self.own(s))
        own = [s for s in subjects if self.own(s)]
        self.classes = {local(s): s for s in own if self.typed(s, RDFS.Class)}
        self.properties = {local(s): s for s in own if self.typed(s, RDF.Property)}
        named = set(self.classes.values()) | set(self.properties.values())
        self.individuals = {local(s): s for s in own if s not in named}

    def own(self, uri):
        return str(uri).startswith(self.namespace)

    def typed(self, subject, kind):
        return (subject, RDF.type, kind) in self.graph

    def objects(self, subject, predicate):
        return sorted(self.graph.objects(subject, predicate), key=str)

    def address(self, uri):
        """Return the w3id address of a modelled term, or the source URI."""
        namespaces = {self.namespace: self.module, **self.modelled}
        for namespace, module in namespaces.items():
            if str(uri).startswith(namespace):
                return f"{W3ID}{module}#{str(uri)[len(namespace) :]}"
        return str(uri)


def expand(schema, value):
    prefix, _, name = value.partition(":")
    base = schema["prefixes"].get(prefix)
    return f"{base}{name}" if base else value


def annotation(element, key):
    return (element.get("annotations") or {}).get(key)


def expect(found, element, field, actual, wanted):
    if actual != wanted:
        found.append(f"{element}.{field}: {actual!r}, source gives {wanted!r}")


def individuals_of(schema):
    for enum in schema.get("enums", {}).values():
        yield from enum["permissible_values"].items()


def check_names(schema, source):
    found = []
    expect(
        found,
        "classes",
        "names",
        sorted(schema.get("classes", {})),
        sorted(source.classes),
    )
    expect(
        found,
        "slots",
        "names",
        sorted(schema.get("slots", {})),
        sorted(source.properties),
    )
    values = sorted({name for name, _ in individuals_of(schema)})
    expect(found, "enums", "names", values, sorted(source.individuals))
    skipped = (annotation(schema, "skipped_subjects") or "").split()
    expect(found, "header", "skipped_subjects", skipped, source.foreign)
    return found


def elements(schema):
    for name, element in schema.get("classes", {}).items():
        yield name, element, element.get("class_uri")
    for name, element in schema.get("slots", {}).items():
        yield name, element, element.get("slot_uri")
    for name, element in individuals_of(schema):
        yield name, element, element.get("meaning")


def check_uris(schema, source):
    found = []
    for name, element, uri in elements(schema):
        expect(
            found,
            name,
            "uri",
            expand(schema, uri or ""),
            f"{W3ID}{source.module}#{name}",
        )
        exact = [expand(schema, x) for x in element.get("exact_mappings", [])]
        expect(found, name, "exact_mappings", exact, [source.namespace + name])
    return found


def check_deprecated(schema, source):
    marked = {
        local(s)
        for s, o in source.graph.subject_objects(NAO.deprecated)
        if o.toPython() is True
    }
    actual = {name for name, element, _ in elements(schema) if "deprecated" in element}
    found = []
    expect(found, "module", "deprecated", sorted(actual), sorted(marked))
    return found


def split_parents(source, subject, predicate):
    """Return same-module parent names and the addresses of all other parents."""
    own, other = [], []
    for parent in source.objects(subject, predicate):
        if parent == RDFS.Resource:
            continue
        if source.own(parent) and local(parent) != local(subject):
            own.append(local(parent))
        else:
            other.append(source.address(parent))
    return sorted(own), sorted(other)


def check_parents(found, name, element, parents, root):
    own, other = parents
    actual = [element["is_a"]] if "is_a" in element else []
    actual += element.get("mixins", [])
    expect(found, name, "is_a and mixins", sorted(actual), own or root)
    expect(
        found,
        name,
        "broad_mappings",
        sorted(element.get("broad_mappings", [])),
        other,
    )


def check_classes(schema, source):
    found = []
    for name, subject in source.classes.items():
        parents = split_parents(source, subject, RDFS.subClassOf)
        check_parents(found, name, schema["classes"][name], parents, ["Resource"])
    return found


def check_domains(schema, source):
    found = []
    for name, subject in source.properties.items():
        slot = schema["slots"][name]
        domains = source.objects(subject, RDFS.domain)
        own = [local(d) for d in domains if source.own(d)]
        other = [source.address(d) for d in domains if not source.own(d)]
        expect(found, name, "domain", slot.get("domain"), own[0] if own else None)
        expect(
            found,
            name,
            "domain_term",
            annotation(slot, "domain_term"),
            other[0] if other else None,
        )
        expect(
            found,
            name,
            "domain_declared",
            annotation(slot, "domain_declared"),
            None if domains else "false",
        )
    for cls, element in schema.get("classes", {}).items():
        listed = sorted(element.get("slots", []))
        wanted = sorted(
            name
            for name, subject in source.properties.items()
            if source.classes.get(cls) in source.objects(subject, RDFS.domain)
        )
        expect(found, cls, "slots", listed, wanted)
    return found


def wanted_range(source, targets):
    """Return the range, `range_term` and `range_declared` that the source gives."""
    if not targets:
        return "Resource", None, "false"
    if len(targets) > 1:
        return "Resource", " ".join(source.address(t) for t in targets), None
    (target,) = targets
    if target == RDFS.Literal:
        return "string", None, None
    if str(target).startswith(str(XSD)):
        return XSD_TYPES[local(target)], None, None
    if source.own(target) and local(target) in source.classes:
        return local(target), None, None
    term = None if target == RDFS.Resource else source.address(target)
    return "Resource", term, None


def check_ranges(schema, source):
    found = []
    for name, subject in source.properties.items():
        slot = schema["slots"][name]
        targets = source.objects(subject, RDFS.range)
        kind, term, declared = wanted_range(source, targets)
        expect(found, name, "range", slot.get("range"), kind)
        expect(found, name, "range_term", annotation(slot, "range_term"), term)
        expect(
            found,
            name,
            "range_declared",
            annotation(slot, "range_declared"),
            declared,
        )
    return found


def counts(source, subject, *predicates):
    return {
        int(value)
        for predicate in predicates
        for value in source.graph.objects(subject, predicate)
    }


def check_cardinality(schema, source):
    found = []
    for name, subject in source.properties.items():
        slot = schema["slots"][name]
        upper = counts(source, subject, NRL.cardinality, NRL.maxCardinality)
        lower = counts(source, subject, NRL.cardinality, NRL.minCardinality)
        expect(found, name, "multivalued", slot.get("multivalued"), 1 not in upper)
        required = any(n >= 1 for n in lower)
        expect(found, name, "required", slot.get("required"), required)
    return found


def check_properties(schema, source):
    """Check super-properties, property types and inverses."""
    found = []
    for name, subject in source.properties.items():
        slot = schema["slots"][name]
        parents = split_parents(source, subject, RDFS.subPropertyOf)
        check_parents(found, name, slot, parents, [])
        types = set(source.graph.objects(subject, RDF.type))
        for flag, kind in FLAGS.items():
            expect(found, name, flag, slot.get(flag, False), kind in types)
        noted = " ".join(sorted(str(t) for t in types if t in NOTED)) or None
        actual = annotation(slot, "source_property_type")
        expect(found, name, "source_property_type", actual, noted)
        inverses = [local(i) for i in source.objects(subject, NRL.inverseProperty)]
        wanted = inverses[0] if inverses else None
        expect(found, name, "inverse", slot.get("inverse"), wanted)
    return found


def check_notes(schema, source):
    """Check the annotations that keep source-only predicates."""
    found = []
    subjects = {**source.classes, **source.properties, **source.individuals}
    for name, element, _ in elements(schema):
        for predicate in NOTES:
            values = " ".join(map(str, source.objects(subjects[name], predicate)))
            actual = annotation(element, local(predicate))
            expect(found, name, local(predicate), actual, values or None)
    return found


def check_individuals(schema, source):
    found = []
    actual = {
        (enum_name, value)
        for enum_name, enum in schema.get("enums", {}).items()
        for value in enum["permissible_values"]
    }
    wanted = set()
    for name, subject in source.individuals.items():
        for cls in source.objects(subject, RDF.type):
            enum_name = f"{local(cls)}Enum"
            wanted.add((enum_name, name))
            enum = schema.get("enums", {}).get(enum_name, {})
            uri = annotation(enum, "instances_of")
            expect(found, enum_name, "instances_of", uri, source.address(cls))
    expect(found, "enums", "members", sorted(actual), sorted(wanted))
    return found


def check_header(schema, source, record):
    """Check provenance, licence, version and documentation links."""
    found = []
    module = source.module
    for key, wanted in (
        ("source_file", f"sources/{record['path']}"),
        ("upstream_package", "shared-desktop-ontologies"),
        ("upstream_version", "0.11.0-1"),
    ):
        expect(found, "header", key, annotation(schema, key), wanted)
    expect(found, "header", "source", schema.get("source"), record["upstream_url"])
    licence = schema.get("license", "")
    if not licence.startswith("BSD-style terms of the upstream LICENSE"):
        found.append(f"header.license: {licence!r} does not take the BSD-style terms")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(schema.get("version", ""))):
        found.append(f"header.version: {schema.get('version')!r} is not semver")
    links = [
        f"https://oscaf.sourceforge.net/{module}.html",
        f"{SITE}original/oscaf/{module}.html",
    ]
    if module == "nid3":  # upstream published no page
        links = None
    expect(found, "header", "see_also", schema.get("see_also"), links)
    expect(found, "header", "id", schema.get("id"), f"{W3ID}{module}")
    imports = schema.get("imports")
    expect(found, "header", "imports", imports, ["linkml:types", "base"])
    return found


CHECKS = {
    "names": check_names,
    "uris": check_uris,
    "classes": check_classes,
    "domains": check_domains,
    "ranges": check_ranges,
    "cardinality": check_cardinality,
    "properties": check_properties,
    "individuals": check_individuals,
    "notes": check_notes,
    "deprecated": check_deprecated,
}
