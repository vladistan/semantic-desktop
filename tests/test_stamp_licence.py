"""The stamp step puts the upstream notice on every generated file."""

import json
import os
import subprocess
import sys

import pytest
import stamp_licence
from rdflib import DCTERMS, Graph, Literal, URIRef

TURTLE = """
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix ex: <https://example.org/ex#> .

<https://example.org/ex> a owl:Ontology ;
    dcterms:license "terms as text" .
ex:B a owl:Class ;
    owl:unionOf ( ex:D ex:C ) .
ex:A a owl:Class .
"""
ONTOLOGY = URIRef("https://example.org/ex")
FORMATS = {"ttl": "turtle", "owl": "xml", "jsonld": "json-ld"}


@pytest.fixture
def stamped(tmp_path):
    path = tmp_path / "ex.ttl"
    path.write_text(TURTLE, encoding="utf-8")
    assert stamp_licence.main([str(path)]) == 0
    return path


@pytest.mark.parametrize("suffix", FORMATS)
def test_each_rdf_format_carries_notice_and_licence_link(stamped, suffix):
    graph = Graph().parse(stamped.with_suffix(f".{suffix}"), format=FORMATS[suffix])
    (rights,) = graph.objects(ONTOLOGY, DCTERMS.rights)
    assert "Copyright 2007, NEPOMUK Consortium" in rights
    assert list(graph.objects(ONTOLOGY, DCTERMS.license)) == [
        URIRef(stamp_licence.LICENCE)
    ]
    assert Literal("terms as text") not in set(graph.objects())


@pytest.mark.parametrize(("suffix", "mark"), [("ttl", "# "), ("owl", "<!--")])
def test_comment_header(stamped, suffix, mark):
    text = stamped.with_suffix(f".{suffix}").read_text(encoding="utf-8")
    head = text[:900]
    assert mark in head
    assert "Copyright 2007, NEPOMUK Consortium" in head
    assert stamp_licence.LICENCE in head


def test_jsonld_is_valid_json(stamped):
    json.loads(stamped.with_suffix(".jsonld").read_text(encoding="utf-8"))


def test_second_stamp_changes_no_byte(stamped):
    def contents():
        return [stamped.with_suffix(f".{s}").read_bytes() for s in FORMATS]

    before = contents()
    assert stamp_licence.main([str(stamped)]) == 0
    assert contents() == before


def test_python_header_is_added_once(tmp_path):
    path = tmp_path / "model.py"
    path.write_text("x = 1\n", encoding="utf-8")
    stamp_licence.main([str(path)])
    once = path.read_text(encoding="utf-8")
    stamp_licence.main([str(path)])
    assert path.read_text(encoding="utf-8") == once
    assert once.startswith("# Copyright 2007, NEPOMUK Consortium\n")
    assert f"# Licence: {stamp_licence.LICENCE}\n" in once
    assert once.endswith("\n\nx = 1\n")


def test_unknown_file_type_exits_2(tmp_path, capsys):
    assert stamp_licence.main([str(tmp_path / "a.txt")]) == 2
    assert "a.txt" in capsys.readouterr().err


def test_bytes_do_not_depend_on_the_hash_seed(tmp_path):
    written = []
    for seed in ("1", "2"):
        path = tmp_path / seed / "ex.ttl"
        path.parent.mkdir()
        classes = "".join(f"ex:C{n} a owl:Class .\n" for n in range(30))
        path.write_text(TURTLE + classes, encoding="utf-8")
        subprocess.run(
            [sys.executable, stamp_licence.__file__, str(path)],
            env={**os.environ, "PYTHONHASHSEED": seed},
            check=True,
        )
        written.append([path.with_suffix(f".{s}").read_bytes() for s in FORMATS])
    assert written[0] == written[1]
