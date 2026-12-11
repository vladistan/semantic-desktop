"""Put the upstream copyright notice and licence link on generated files.

Usage: stamp_licence.py <file>...
A `.ttl` file is rewritten in sorted Turtle, with `.owl` and `.jsonld` copies
beside it. A `.py` file gets a comment header. Exit 2 on another file type.
"""

import json
import sys
from pathlib import Path

from rdflib import DCTERMS, OWL, RDF, Graph, Literal, URIRef
from rdflib.compare import to_canonical_graph

ROOT = Path(__file__).parent.parent
LICENCE = "https://semanticdesktop.link/licence/"


def notice():
    """Return the copyright lines of LICENSE."""
    text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    return [line for line in text.splitlines() if line.startswith("Copyright")]


def header():
    return [*notice(), f"Licence: {LICENCE}"]


class SortedGraph(Graph):
    """A graph that lists triples in one order, whatever the hash seed."""

    def triples(self, pattern):
        yield from sorted(
            super().triples(pattern), key=lambda t: [x.n3() for x in t[:3]]
        )


def canonical(source):
    """Return the graph with the notice triples, stable labels and sorted triples."""
    graph = Graph().parse(source, format="turtle")
    for ontology in list(graph.subjects(RDF.type, OWL.Ontology)):
        graph.remove((ontology, DCTERMS.license, None))
        graph.add((ontology, DCTERMS.license, URIRef(LICENCE)))
        graph.add((ontology, DCTERMS.rights, Literal("\n".join(notice()))))
    ordered = SortedGraph()
    for prefix, namespace in graph.namespaces():
        ordered.bind(prefix, namespace)
    for triple in to_canonical_graph(graph):
        ordered.add(triple)
    return ordered


def sort_json(value):
    """Sort every JSON-LD array except an RDF list, whose order is data."""
    if isinstance(value, dict):
        return {
            key: item if key == "@list" else sort_json(item)
            for key, item in sorted(value.items())
        }
    if isinstance(value, list):
        return sorted(
            map(sort_json, value), key=lambda x: json.dumps(x, sort_keys=True)
        )
    return value


def stamp_rdf(path):
    graph = canonical(path)
    comment = "".join(f"# {line}\n" for line in header())
    path.write_text(comment + graph.serialize(format="turtle"), encoding="utf-8")
    declaration, body = graph.serialize(format="xml").split("\n", 1)
    comment = "\n".join(["<!--", *header(), "-->"])
    path.with_suffix(".owl").write_text(
        f"{declaration}\n{comment}\n{body}", encoding="utf-8"
    )
    document = sort_json(json.loads(graph.serialize(format="json-ld")))
    path.with_suffix(".jsonld").write_text(
        json.dumps(document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def stamp_python(path):
    comment = "".join(f"# {line}\n" for line in header())
    text = path.read_text(encoding="utf-8")
    if not text.startswith(comment):
        path.write_text(f"{comment}\n{text}", encoding="utf-8")


STAMPS = {".ttl": stamp_rdf, ".py": stamp_python}


def main(argv):
    # A build step with a plain file list, so no CLI framework dependency.
    paths = [Path(name) for name in argv]
    unknown = [str(p) for p in paths if p.suffix not in STAMPS]
    if unknown:
        print(f"no stamp for {', '.join(unknown)}", file=sys.stderr)
        return 2
    for path in paths:
        STAMPS[path.suffix](path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
