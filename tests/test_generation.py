"""The committed generated files: notices, namespaces, imports and stable bytes."""

import functools
import hashlib
import http.server
import importlib
import re
import shutil
import subprocess
import threading
from pathlib import Path

import pytest
import stamp_licence
from linkml_runtime import SchemaView
from rdflib import OWL, RDF, RDFS, SKOS, Graph, URIRef
from rdflib.compare import isomorphic

ROOT = Path(__file__).parent.parent
SCHEMAS = ROOT / "src/semanticdesktop/schema"
W3ID = "https://w3id.org/semanticdesktop/"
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
FORMATS = {"ttl": "turtle", "owl": "xml", "jsonld": "json-ld"}
DEFINED = (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty, RDF.Property)


def generated_files():
    for module in MODULES:
        for suffix in FORMATS:
            yield ROOT / f"project/{module}/{module}.{suffix}"
        for name in ("model.py", "dataclass.py"):
            yield ROOT / f"src/semanticdesktop/{module}/{name}"


def relative(path):
    return str(path.relative_to(ROOT))


@pytest.mark.parametrize("path", generated_files(), ids=relative)
def test_file_holds_notice_and_licence_link(path):
    text = path.read_text(encoding="utf-8")
    assert "Copyright 2007, NEPOMUK Consortium" in text
    assert stamp_licence.LICENCE in text


@pytest.fixture(scope="module")
def graphs():
    return {
        (m, s): Graph().parse(ROOT / f"project/{m}/{m}.{s}", format=FORMATS[s])
        for m in MODULES
        for s in FORMATS
    }


@pytest.mark.parametrize("module", MODULES)
@pytest.mark.parametrize("suffix", FORMATS)
def test_classes_and_properties_are_in_the_w3id_namespace(graphs, module, suffix):
    graph = graphs[module, suffix]
    defined = {
        s
        for kind in DEFINED
        for s in graph.subjects(RDF.type, kind)
        if isinstance(s, URIRef) and s != RDFS.Resource
    }
    assert defined
    # XSD and LinkML types come from the imports.
    outside = {
        str(s)
        for s in defined
        if not str(s).startswith((W3ID, "https://w3id.org/linkml/"))
    }
    assert outside == set()


@pytest.mark.parametrize("module", MODULES)
def test_formats_hold_the_same_triples(graphs, module):
    turtle = graphs[module, "ttl"]
    assert isomorphic(turtle, graphs[module, "owl"])
    assert isomorphic(turtle, graphs[module, "jsonld"])


@pytest.mark.parametrize("module", MODULES)
def test_modelled_legacy_uris_are_exact_matches_only(graphs, module):
    modelled = re.compile(
        r"semanticdesktop\.org/ontologies/(2007/08/15/nrl|2007/08/15/nao"
        r"|2007/01/19/nie|2007/03/22/nco|2007/11/01/pimo|2008/05/20/tmo"
        r"|2007/03/22/nfo|2010/01/25/nuao|2009/11/08/nso"
        r"|2010/04/30/ndo|2009/02/19/nmm|2007/03/22/nmo"
        r"|2007/04/02/ncal|2007/05/10/nexif|2007/05/10/nid3)#"
    )
    found = {
        str(term)
        for subject, predicate, value in graphs[module, "ttl"]
        for term in (subject, predicate, value)
        if isinstance(term, URIRef)
        and modelled.search(str(term))
        and not (term == value and predicate == SKOS.exactMatch)
    }
    assert found == set()


def test_ncal_model_rejects_a_bad_date():
    model = importlib.import_module("semanticdesktop.ncal.model")
    model.NcalDateTime(id="ex:1", date="2026-01-02")
    with pytest.raises(ValueError, match="date"):
        model.NcalDateTime(id="ex:1", date="not a date")


def test_python_classes_import():
    contact = importlib.import_module("semanticdesktop.nco.model").Contact
    task = importlib.import_module("semanticdesktop.tmo.dataclass").Task
    assert (contact.__name__, task.__name__) == ("Contact", "Task")


@pytest.fixture
def release_url(tmp_path):
    release = tmp_path / "0.1.0"
    release.mkdir()
    for name in ("nco", "base"):
        shutil.copy(SCHEMAS / f"{name}.yaml", release)
    handler = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(tmp_path)
    )
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}/0.1.0"
    server.shutdown()
    server.server_close()


def test_nco_loads_with_its_base_over_http(release_url, tmp_path):
    consumer = tmp_path / "consumer.yaml"
    consumer.write_text(
        "id: https://example.org/consumer\nname: consumer\n"
        "prefixes: {linkml: 'https://w3id.org/linkml/'}\n"
        f"imports: [linkml:types, '{release_url}/nco']\n",
        encoding="utf-8",
    )
    assert {"Resource", "Contact"} <= set(SchemaView(str(consumer)).all_classes())


def hashes():
    return {
        relative(p): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in generated_files()
    }


@pytest.mark.slow
def test_generation_writes_the_committed_bytes_every_time():
    committed = hashes()
    for _ in range(2):
        subprocess.run(
            ["just", "gen-project"], cwd=ROOT, check=True, capture_output=True
        )
        assert hashes() == committed
    assert not [p for p in (ROOT / "proj").rglob("*") if p.is_file()]


@pytest.fixture
def stray_file():
    path = ROOT / "proj" / "stray.txt"
    path.parent.mkdir(exist_ok=True)
    path.write_text("left over", encoding="utf-8")
    yield path
    path.unlink()


@pytest.mark.slow
def test_a_file_left_in_proj_fails_generation(stray_file):
    result = subprocess.run(
        ["just", "gen-project"], cwd=ROOT, capture_output=True, text=True, check=False
    )
    assert result.returncode != 0
    assert f"unpromoted files: proj/{stray_file.name}" in result.stderr
