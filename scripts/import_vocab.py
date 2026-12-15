"""Draft a LinkML module from one upstream ontology graph.

Usage: import_vocab.py <source.trig.in> <module>
Exit codes: 0 written, 2 target exists, 3 unmapped construct or unusable
source, 4 reserved module name, 5 module name differs from the namespace.
"""

import copy
import re
import sys
from pathlib import Path

import yaml
from rdflib import RDF, RDFS, XSD, Dataset, Literal, Namespace, URIRef

ROOT = Path(__file__).parent.parent
SCHEMA_DIR = ROOT / "src/semanticdesktop/schema"
INDEX = ROOT / "sources/index.yaml"
JUSTFILE = ROOT / "justfile"
W3ID = "https://w3id.org/semanticdesktop/"
SITE = "https://semanticdesktop.link/"
SOURCEFORGE = "https://oscaf.sourceforge.net/"
NRL = Namespace("http://www.semanticdesktop.org/ontologies/2007/08/15/nrl#")
NAO = Namespace("http://www.semanticdesktop.org/ontologies/2007/08/15/nao#")
PIMO = Namespace("http://www.semanticdesktop.org/ontologies/2007/11/01/pimo#")
PROTEGE = Namespace("http://protege.stanford.edu/system#")
# Upstream published no SourceForge page for these.
UNDOCUMENTED = {"nid3"}
RESERVED = {"base", "latest", "original", "licence", "changelog", "vocabularies", "404"}
LICENSE = (
    "BSD-style terms of the upstream LICENSE (upstream offers BSD-style or "
    f"CC BY-SA 3.0): {SITE}licence/"
)
NO_DESCRIPTION = "The source gives no description."
DEPRECATED = "The source marks this term as deprecated."
TYPES = {
    RDFS.Literal: "string",
    XSD.string: "string",
    XSD.normalizedString: "string",
    XSD.boolean: "boolean",
    XSD.integer: "integer",
    XSD.int: "integer",
    XSD.long: "integer",
    XSD.nonNegativeInteger: "integer",
    XSD.float: "float",
    XSD.double: "double",
    XSD.decimal: "decimal",
    XSD.date: "date",
    XSD.dateTime: "datetime",
    XSD.time: "time",
    XSD.anyURI: "uri",
    XSD.duration: "xsdDuration",
}
# Predicates kept as an annotation named after them.
NOTES = (PROTEGE.role, PIMO.classRole, NAO.userVisible)
TERM = {RDF.type, RDFS.label, RDFS.comment, NAO.deprecated, *NOTES}
FLAGS = {NRL.TransitiveProperty: "transitive", NRL.SymmetricProperty: "symmetric"}
NOTED_TYPES = {
    NRL.DefiningProperty,
    NRL.NonDefiningProperty,
    NRL.FunctionalProperty,
    NRL.InverseFunctionalProperty,
}
CLASS = TERM | {RDFS.subClassOf}
PROPERTY = TERM | {
    RDFS.subPropertyOf,
    RDFS.domain,
    RDFS.range,
    NRL.cardinality,
    NRL.minCardinality,
    NRL.maxCardinality,
    NRL.inverseProperty,
}


class Unmapped(Exception):
    """Constructs of the source that no mapping rule covers."""


def local_name(uri):
    return re.split(r"[#/]", str(uri))[-1]


class Misnamed(Exception):
    """A module name that is not the last segment of the namespace."""


def joined(values):
    """Return several values as one string; an annotation takes no list."""
    return " ".join(values)


class Draft:
    """One module built from the ontology graph of one source."""

    def __init__(self, graph, module, modelled):
        self.graph = graph
        self.module = module
        self.namespace = str(graph.identifier)
        self.modelled = modelled
        self.problems = []
        self.classes, self.slots, self.enums = {}, {}, {}
        found = sorted(set(graph.subjects()), key=str)
        self.skipped = [str(s) for s in found if self.foreign(s)]
        subjects = [s for s in found if not self.foreign(s)]
        self.kinds = {subject: self.kind(subject) for subject in subjects}

    def problem(self, subject, text):
        self.problems.append(f"{subject}: {text}")

    def own(self, uri):
        return str(uri).startswith(self.namespace)

    def foreign(self, subject):
        return isinstance(subject, URIRef) and not self.own(subject)

    def address(self, uri):
        """Return the w3id address of a modelled term, or the source URI."""
        for namespace, module in self.modelled.items():
            if str(uri).startswith(namespace):
                return f"{W3ID}{module}#{str(uri).removeprefix(namespace)}"
        return str(uri)

    def kind(self, subject):
        types = set(self.graph.objects(subject, RDF.type))
        if not isinstance(subject, URIRef) or not self.own(subject):
            return None
        if RDFS.Class in types:
            return "class"
        if RDF.Property in types:
            return "property"
        return "individual" if types else None

    def check_types(self, subject, kind):
        allowed = {
            "class": {RDFS.Class},
            "property": {RDF.Property, *FLAGS, *NOTED_TYPES},
        }.get(kind)
        if allowed is not None:
            for extra in set(self.graph.objects(subject, RDF.type)) - allowed:
                self.problem(subject, f"no rule for the extra type {extra}")

    def one(self, subject, predicate):
        values = sorted(self.graph.objects(subject, predicate), key=str)
        if len(values) > 1:
            self.problem(subject, f"several values of {local_name(predicate)}")
        return values[0] if values else None

    def label(self, subject):
        """Return the English or untagged label, else the label of another language."""
        labels = list(self.graph.objects(subject, RDFS.label))
        english = [x for x in labels if (x.language or "en").startswith("en")]
        values = sorted(english or labels, key=str)
        if len(values) > 1:
            self.problem(subject, "several values of label")
        return values[0] if values else None

    def notes(self, subject):
        """Return the annotations that keep source-only predicates."""
        found = {}
        for predicate in NOTES:
            values = sorted(map(str, self.graph.objects(subject, predicate)))
            if values:
                found[local_name(predicate)] = joined(values)
        return found

    def element(self, subject):
        """Return the fields that every element takes from its source."""
        label = self.label(subject)
        comments = sorted(str(c) for c in self.graph.objects(subject, RDFS.comment))
        fields = {"title": str(label)} if label is not None else {}
        fields["description"] = "\n".join(comments) or NO_DESCRIPTION
        for flag in self.graph.objects(subject, NAO.deprecated):
            value = flag.toPython() if isinstance(flag, Literal) else None
            if value is True:
                fields["deprecated"] = DEPRECATED
            elif value is not False:
                self.problem(subject, f"deprecated is not a boolean: {flag}")
        return fields

    def add(self, elements, subject, fields):
        name = local_name(subject)
        if name in elements:
            self.problem(subject, f"a second term is named {name}")
        elements[name] = fields

    def uris(self, subject, key):
        name = local_name(subject)
        return {
            key: f"{self.module}:{name}",
            "exact_mappings": [f"legacy_{self.module}:{name}"],
        }

    def parents(self, subject, predicate, kind):
        """Split parents into own names and addresses in other vocabularies."""
        own, other = [], []
        for parent in self.graph.objects(subject, predicate):
            if parent == RDFS.Resource:
                continue
            if not isinstance(parent, URIRef) or parent == subject:
                self.problem(subject, f"parent is not another term: {parent}")
            elif not self.own(parent):
                other.append(self.address(parent))
            elif self.kinds.get(parent) == kind:
                own.append(local_name(parent))
            else:
                self.problem(subject, f"parent is not a {kind}: {parent}")
        return sorted(own), sorted(other)

    def add_class(self, subject):
        own, other = self.parents(subject, RDFS.subClassOf, "class")
        fields = self.element(subject) | self.uris(subject, "class_uri")
        fields["is_a"] = own[0] if own else "Resource"
        if own[1:]:
            fields["mixins"] = own[1:]
        if other:
            fields["broad_mappings"] = other
        if notes := self.notes(subject):
            fields["annotations"] = notes
        self.add(self.classes, subject, fields)

    def add_domain(self, subject, fields, annotations):
        domain = self.one(subject, RDFS.domain)
        if domain is None:
            annotations["domain_declared"] = "false"
        elif not isinstance(domain, URIRef):
            self.problem(subject, f"domain is not a term: {domain}")
        elif not self.own(domain):
            annotations["domain_term"] = self.address(domain)
        elif self.kinds.get(domain) == "class":
            fields["domain"] = local_name(domain)
            cls = self.classes[fields["domain"]]
            cls.setdefault("slots", []).append(local_name(subject))
        else:
            self.problem(subject, f"domain is not a class: {domain}")

    def add_range(self, subject, fields, annotations):
        targets = sorted(self.graph.objects(subject, RDFS.range), key=str)
        fields["range"] = "Resource"
        if len(targets) > 1:
            if not all(isinstance(t, URIRef) for t in targets):
                self.problem(subject, "range is not a term")
            annotations["range_term"] = joined(self.address(t) for t in targets)
            print(f"warning: {subject}: several ranges, review", file=sys.stderr)
            return
        target = targets[0] if targets else None
        if target is None:
            annotations["range_declared"] = "false"
        elif not isinstance(target, URIRef):
            self.problem(subject, f"range is not a term: {target}")
        elif target in TYPES:
            fields["range"] = TYPES[target]
        elif self.own(target) and self.kinds.get(target) == "class":
            fields["range"] = local_name(target)
        elif self.own(target) or str(target).startswith(str(XSD)):
            self.problem(subject, f"range has no rule: {target}")
        elif target != RDFS.Resource:
            annotations["range_term"] = self.address(target)

    def bound(self, subject, predicate):
        value = self.one(subject, predicate)
        if value is None:
            return None
        try:
            return int(value)
        except (TypeError, ValueError):
            self.problem(subject, f"{local_name(predicate)} is not a number: {value}")
            return None

    def add_slot(self, subject):
        fields = self.element(subject) | self.uris(subject, "slot_uri")
        annotations = self.notes(subject)
        types = set(self.graph.objects(subject, RDF.type))
        for kind, flag in FLAGS.items():
            if kind in types:
                fields[flag] = True
        if noted := sorted(map(str, types & NOTED_TYPES)):
            annotations["source_property_type"] = joined(noted)
        self.add_domain(subject, fields, annotations)
        self.add_range(subject, fields, annotations)
        exact = self.bound(subject, NRL.cardinality)
        maximum = self.bound(subject, NRL.maxCardinality)
        minimum = self.bound(subject, NRL.minCardinality)
        fields["multivalued"] = 1 not in (exact, maximum)
        fields["required"] = max(exact or 0, minimum or 0) >= 1
        own, other = self.parents(subject, RDFS.subPropertyOf, "property")
        if own:
            fields["is_a"] = own[0]
        if own[1:]:
            fields["mixins"] = own[1:]
        if other:
            fields["broad_mappings"] = other
        inverse = self.one(subject, NRL.inverseProperty)
        if inverse is not None:
            if self.kinds.get(inverse) == "property":
                fields["inverse"] = local_name(inverse)
            else:
                self.problem(subject, f"inverse is not in this module: {inverse}")
        if annotations:
            fields["annotations"] = annotations
        self.add(self.slots, subject, fields)

    def add_individual(self, subject):
        name = local_name(subject)
        value = self.element(subject)
        value["meaning"] = f"{self.module}:{name}"
        value["exact_mappings"] = [f"legacy_{self.module}:{name}"]
        if notes := self.notes(subject):
            value["annotations"] = notes
        for cls in sorted(self.graph.objects(subject, RDF.type), key=str):
            enum_name = f"{local_name(cls)}Enum"
            uri = self.address(cls)
            if self.own(cls):
                uri = f"{W3ID}{self.module}#{local_name(cls)}"
            enum = self.enums.setdefault(
                enum_name,
                {
                    "description": f"Individuals of the class {local_name(cls)}.",
                    "annotations": {"instances_of": uri},
                    "permissible_values": {},
                },
            )
            if enum["annotations"]["instances_of"] != uri:
                self.problem(cls, f"two classes share the name {enum_name}")
            self.add(enum["permissible_values"], subject, copy.deepcopy(value))

    def check_predicates(self, subject, kind):
        allowed = {"class": CLASS, "property": PROPERTY, "individual": TERM}[kind]
        for predicate in sorted(set(self.graph.predicates(subject)), key=str):
            if predicate not in allowed:
                self.problem(subject, f"no rule for {predicate}")

    def build(self):
        """Map every subject; raise Unmapped when a rule is missing."""
        for subject, kind in self.kinds.items():
            if kind is None:
                what = "without a type" if self.own(subject) else "of another namespace"
                self.problem(subject, f"no rule for a subject {what}")
            else:
                self.check_types(subject, kind)
                self.check_predicates(subject, kind)
        add = {
            "class": self.add_class,
            "property": self.add_slot,
            "individual": self.add_individual,
        }
        # Classes come first: a slot is listed on its domain class.
        for kind, method in add.items():
            for subject, found in self.kinds.items():
                if found == kind:
                    method(subject)
        if self.problems:
            raise Unmapped("\n".join(sorted(set(self.problems))))


def ontology_graph(source):
    """Return the graph that the source's metadata graph describes."""
    dataset = Dataset()
    dataset.parse(source, format="trig")
    targets = {o for _, p, o, _ in dataset.quads() if p == NRL.coreGraphMetadataFor}
    if len(targets) != 1:
        raise ValueError("expected one graph described by a metadata graph")
    graph = dataset.graph(targets.pop())
    if not len(graph):
        raise ValueError("the ontology graph is empty")
    return graph


def modelled_namespaces(records, module):
    """Return the legacy namespace of each module in the list."""
    listed = re.search(
        r'^modules := "(.*)"$', JUSTFILE.read_text(encoding="utf-8"), re.MULTILINE
    )
    by_path = {record["path"]: record for record in records}
    return {
        by_path[f"v011_{name}.trig.in"]["legacy_namespace"]: name
        for name in listed.group(1).split()
        if name != module
    }


def header(module, record):
    base = yaml.safe_load((SCHEMA_DIR / "base.yaml").read_text(encoding="utf-8"))
    return {
        "id": f"{W3ID}{module}",
        "name": module,
        "title": f"{module.upper()} vocabulary",
        "description": f"The {module.upper()} vocabulary, adapted from its upstream source.",
        "version": base["version"],
        "license": LICENSE,
        "source": record["upstream_url"],
        "annotations": {
            "source_file": f"sources/{record['path']}",
            "upstream_package": record["package"],
            "upstream_version": record["version"],
        },
        "see_also": [
            f"{SOURCEFORGE}{module}.html",
            f"{SITE}original/oscaf/{module}.html",
        ],
        "prefixes": {
            "linkml": "https://w3id.org/linkml/",
            module: f"{W3ID}{module}#",
            f"legacy_{module}": record["legacy_namespace"],
        },
        "default_prefix": module,
        "default_range": "string",
        "imports": ["linkml:types", "base"],
    }


def draft(source, module):
    """Return the module mapping for one archived source."""
    records = yaml.safe_load(INDEX.read_text(encoding="utf-8"))
    by_path = {record["path"]: record for record in records}
    record = by_path.get(Path(source).name)
    if record is None:
        raise ValueError("no record in the source index")
    graph = ontology_graph(source)
    namespace = str(graph.identifier)
    if record["legacy_namespace"] != namespace:
        raise ValueError(f"the index namespace differs from the graph {namespace}")
    if local_name(namespace.rstrip("#/")) != module:
        raise Misnamed(f"module {module} does not name the namespace {namespace}")
    modelled = modelled_namespaces(records, module)
    built = Draft(graph, module, modelled)
    built.build()
    schema = header(module, record)
    if module in UNDOCUMENTED:
        del schema["see_also"]
    if built.skipped:
        schema["annotations"]["skipped_subjects"] = joined(built.skipped)
        for subject in built.skipped:
            print(f"warning: {subject}: other namespace, no element", file=sys.stderr)
    for key in ("classes", "slots", "enums"):
        elements = getattr(built, key)
        if elements:
            schema[key] = dict(sorted(elements.items()))
    return schema


def main(argv):
    source, module = argv
    if module in RESERVED or not re.fullmatch(r"[a-z][a-z0-9]*", module):
        print(f"reserved module name: {module}", file=sys.stderr)
        return 4
    target = SCHEMA_DIR / f"{module}.yaml"
    if target.exists():
        print(f"target exists: {target}", file=sys.stderr)
        return 2
    try:
        schema = draft(source, module)
    except Misnamed as error:
        print(error, file=sys.stderr)
        return 5
    except Unmapped as error:
        print(error, file=sys.stderr)
        return 3
    except Exception as error:  # rdflib raises many types on bad TriG
        print(f"{source}: {error}", file=sys.stderr)
        return 3
    target.write_text(
        yaml.safe_dump(schema, sort_keys=False, allow_unicode=True, width=88),
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
