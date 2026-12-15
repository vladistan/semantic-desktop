"""The assembled site: releases, originals, host rules and element pages."""

import hashlib
import re
import shutil
from pathlib import Path

import assemble_site
import pytest
import yaml
from linkml_runtime import SchemaView

ROOT = Path(__file__).parent.parent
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
RECORDS = yaml.safe_load((ROOT / "sources/index.yaml").read_text(encoding="utf-8"))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


@pytest.mark.parametrize("module", MODULES)
def test_each_module_has_a_data_dictionary_and_its_yaml(built_site, module):
    assert (built_site / "site" / module / "datadict/index.html").is_file()
    published = built_site / "site" / module / f"{module}.yaml"
    assert sha(published) == sha(ROOT / f"src/semanticdesktop/schema/{module}.yaml")


@pytest.mark.parametrize("record", RECORDS, ids=lambda r: r["site_path"])
def test_original_is_byte_identical(built_site, record):
    served = built_site / "site" / record["site_path"]
    assert sha(served) == sha(ROOT / "sources" / record["path"])


@pytest.mark.parametrize("module", MODULES)
def test_every_element_has_its_own_page(built_site, module):
    view = SchemaView(str(ROOT / f"src/semanticdesktop/schema/{module}.yaml"))
    reference = built_site / "site" / module / "reference"
    for folder, elements in (
        ("classes", view.all_classes()),
        ("slots", view.all_slots()),
        ("enums", view.all_enums()),
    ):
        pages = list((reference / folder).glob("*/index.html"))
        assert len(pages) == len(elements), folder


@pytest.fixture
def released(tmp_path):
    """A small site with two releases and a stray Python file."""
    root, site = tmp_path / "root", tmp_path / "site"
    (root / "sources").mkdir(parents=True)
    (root / "sources/a.trig.in").write_text("a", encoding="utf-8")
    (root / "sources/index.yaml").write_text(
        "- {path: a.trig.in, site_path: original/p/a.trig.in}\n", encoding="utf-8"
    )
    for version in ("0.2.0", "0.10.0"):
        folder = root / "releases" / version
        folder.mkdir(parents=True)
        for suffix in ("ttl", "owl", "jsonld", "yaml"):
            (folder / f"m.{suffix}").write_text(version, encoding="utf-8")
    site.mkdir()
    (site / "stray.py").write_text("x", encoding="utf-8")
    shutil.copy(root / "sources/a.trig.in", site / "keep.rdf")
    assemble_site.assemble(root, site)
    return site


def rules(site):
    """Return the header rules as a map from path to headers."""
    found = {}
    for line in (site / "_headers").read_text(encoding="utf-8").splitlines():
        if line.startswith("/"):
            path = line
            found[path] = {}
        elif line.strip():
            name, value = line.strip().split(": ", 1)
            found[path][name] = value
    return found


@pytest.mark.parametrize(
    "path,media",
    [
        ("/0.2.0/m.ttl", "text/turtle"),
        ("/0.2.0/m.owl", "application/rdf+xml"),
        ("/0.2.0/m.jsonld", "application/ld+json"),
        ("/0.2.0/m.yaml", "text/yaml; charset=utf-8"),
        ("/original/p/a.trig.in", "application/trig"),
        ("/keep.rdf", "application/rdf+xml"),
    ],
)
def test_headers_name_the_media_type(released, path, media):
    assert rules(released)[path]["Content-Type"] == media


@pytest.mark.parametrize("path", ["/0.2.0/m.ttl", "/original/p/a.trig.in", "/latest/*"])
def test_headers_allow_any_origin(released, path):
    assert rules(released)[path]["Access-Control-Allow-Origin"] == "*"


def test_latest_goes_to_the_highest_version(released):
    redirects = (released / "_redirects").read_text(encoding="utf-8")
    assert redirects == "/latest/* /0.10.0/:splat 302\n"


def test_python_files_are_removed(released):
    assert list(released.rglob("*.py")) == []


def test_a_site_without_releases_has_no_latest_redirect(tmp_path):
    (tmp_path / "sources").mkdir()
    (tmp_path / "sources/index.yaml").write_text("[]\n", encoding="utf-8")
    site = tmp_path / "site"
    site.mkdir()
    assemble_site.assemble(tmp_path, site)
    assert (site / "_redirects").read_text(encoding="utf-8") == ""


def test_command_line_assembles_into_the_named_folder(tmp_path, monkeypatch):
    (tmp_path / "sources").mkdir()
    (tmp_path / "sources/index.yaml").write_text("[]\n", encoding="utf-8")
    (tmp_path / "out").mkdir()
    monkeypatch.chdir(tmp_path)
    assert assemble_site.main(["out"]) == 0
    assert (tmp_path / "out/_headers").is_file()


def test_site_configuration_never_loads_mermaid():
    # The theme fetches Mermaid from another host for any element a mermaid fence makes.
    config = (Path(__file__).parent.parent / "mkdocs.yml").read_text(encoding="utf-8")
    assert "mermaid" not in config


@pytest.mark.parametrize("key", ["logo", "favicon"])
def test_theme_images_are_committed(key):
    root = Path(__file__).parent.parent
    config = (root / "mkdocs.yml").read_text(encoding="utf-8")
    (named,) = re.findall(rf"^  {key}: (\S+)$", config, re.MULTILINE)
    assert (root / "docs" / named).is_file()
