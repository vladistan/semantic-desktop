"""The LinkML behaviour that the modules depend on."""

import functools
import http.server
import subprocess
import sys
import threading
from pathlib import Path

import pytest
from linkml.generators.owlgen import OwlSchemaGenerator
from linkml.generators.pydanticgen import PydanticGenerator
from linkml.generators.pythongen import PythonGenerator
from linkml_runtime import SchemaView
from rdflib import Graph, URIRef
from rdflib.namespace import SKOS

RISKS = Path(__file__).parent / "data" / "risks"
MODULE = str(RISKS / "nco.yaml")
LEGACY = "https://example.org/legacy/nco#female"


def owl_graph():
    return Graph().parse(data=OwlSchemaGenerator(MODULE).serialize(), format="turtle")


def test_mapping_on_a_permissible_value_reads_back():
    enum = SchemaView(MODULE).get_enum("GenderEnum")
    assert enum.permissible_values["female"].exact_mappings == ["legacy_nco:female"]


def test_mapping_on_a_permissible_value_reaches_owl():
    assert list(owl_graph().subjects(SKOS.exactMatch, URIRef(LEGACY)))


@pytest.fixture
def release_url(tmp_path):
    """Serve <version>/<module>.yaml with its base beside it."""
    release = tmp_path / "1.0.0"
    release.mkdir()
    for name in ("base.yaml", "nco.yaml"):
        (release / name).write_bytes((RISKS / name).read_bytes())
    handler = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(tmp_path)
    )
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{server.server_port}/1.0.0"
    server.shutdown()
    server.server_close()


def test_module_and_base_load_over_http(release_url, tmp_path):
    consumer = tmp_path / "consumer.yaml"
    consumer.write_text(
        "id: https://example.org/consumer\nname: consumer\n"
        "prefixes: {linkml: 'https://w3id.org/linkml/'}\n"
        f"imports: [linkml:types, '{release_url}/nco']\n",
        encoding="utf-8",
    )
    view = SchemaView(str(consumer))
    assert {"Resource", "Person"} <= set(view.all_classes())


@pytest.mark.parametrize(
    "generator", [OwlSchemaGenerator, PydanticGenerator, PythonGenerator]
)
def test_several_superclasses_generate(generator):
    assert "Person" in generator(MODULE).serialize()


def test_several_superclasses_lint():
    config = RISKS.parents[2] / ".linkmllint.yaml"
    linter = Path(sys.executable).parent / "linkml-lint"
    result = subprocess.run(
        [linter, "-c", config, MODULE], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stdout + result.stderr
