"""Each committed data dictionary matches its module."""

import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

import anchor_deprecated
import erd_schema
import pytest
from linkml_runtime import SchemaView

ROOT = Path(__file__).parent.parent
SCHEMAS = ROOT / "src/semanticdesktop/schema"
GENERATOR = Path(sys.executable).parent / "gen-markdown-datadict"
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
NO_SERVER = "http://127.0.0.1:1"


def flags():
    text = (ROOT / "justfile").read_text(encoding="utf-8")
    found = re.search(r"^datadict_flags := '(.*)'$", text, re.MULTILINE)
    return shlex.split(found[1])


def pages(folder):
    """Return the bytes of the page and of every diagram."""
    files = [folder / "index.md", *sorted((folder / "images").glob("*.svg"))]
    return {str(p.relative_to(folder)): p.read_bytes() for p in files}


def render(schema, module, target):
    """Render from the committed diagram cache; no diagram server answers."""
    cache = ROOT / f"docs/{module}/datadict/images/.kroki-cache"
    shutil.copytree(cache, target / "images/.kroki-cache")
    result = subprocess.run(
        [
            GENERATOR,
            "--anchor-style",
            "mkdocs",
            *flags(),
            "--kroki-server",
            NO_SERVER,
            "--diagram-dir",
            target / "images",
            schema,
        ],
        cwd=ROOT,
        env={**os.environ, "PYTHONHASHSEED": "0"},
        capture_output=True,
        text=True,
        check=True,
    )
    text = result.stdout.replace(f"{target}/", "")
    (target / "index.md").write_text(text, encoding="utf-8")
    anchor_deprecated.main([str(target / "index.md")])
    return pages(target)


@pytest.mark.slow
@pytest.mark.parametrize("module", MODULES)
def test_committed_pages_match_the_module(tmp_path, module):
    committed = pages(ROOT / f"docs/{module}/datadict")
    assert "images/erd_diagram.svg" in committed
    schema = erd_schema.copy_without_root(module, SCHEMAS, tmp_path / "schema")
    assert render(schema, module, tmp_path) == committed


@pytest.mark.slow
def test_a_module_edit_without_new_pages_is_detected(tmp_path):
    schema = erd_schema.copy_without_root("nco", SCHEMAS, tmp_path / "schema")
    text = schema.read_text(encoding="utf-8")
    assert "Aggregates three properties" in text
    schema.write_text(
        text.replace("Aggregates three properties", "Groups three properties"),
        encoding="utf-8",
    )
    committed = pages(ROOT / "docs/nco/datadict")
    rendered = render(schema, "nco", tmp_path / "out")
    old, new = b"Aggregates three properties", b"Groups three properties"
    assert old in committed["index.md"]
    assert rendered == committed | {"index.md": committed["index.md"].replace(old, new)}


@pytest.mark.parametrize("module", MODULES)
def test_module_erd_draws_every_class(module):
    view = SchemaView(str(SCHEMAS / f"{module}.yaml"))
    wanted = {name for name, cls in view.all_classes().items() if not cls.abstract}
    svg = ROOT / f"docs/{module}/datadict/images/erd_diagram.svg"
    drawn = set(re.findall(r"<p>([^<]+)</p>", svg.read_text(encoding="utf-8")))
    assert wanted - drawn == set()
