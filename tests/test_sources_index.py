"""Each file in sources/ has one complete record in sources/index.yaml."""

from pathlib import Path

import pytest
import yaml
from rdflib import Dataset

SOURCES = Path(__file__).parent.parent / "sources"
FIELDS = {
    "path",
    "upstream_url",
    "package",
    "version",
    "legacy_namespace",
    "source_kind",
    "notice",
    "site_path",
    "module",
}
KINDS = {"ontology", "saved page", "listing"}
NOTICE = ("Origin: ", "BSD-style or CC BY-SA 3.0", "removed on request")


def records(sources=SOURCES):
    return yaml.safe_load((sources / "index.yaml").read_text(encoding="utf-8"))


def index_problems(sources):
    """Return files without one record and records without a file."""
    listed = [record["path"] for record in records(sources)]
    files = {p.name for p in sources.iterdir() if p.name != "index.yaml"}
    problems = [f"no record: {name}" for name in sorted(files - set(listed))]
    problems += [f"no file: {name}" for name in sorted(set(listed) - files)]
    problems += sorted({f"two records: {n}" for n in listed if listed.count(n) > 1})
    return problems


def test_files_and_records_match():
    assert index_problems(SOURCES) == []


def test_unrecorded_and_missing_files_are_reported(tmp_path):
    (tmp_path / "index.yaml").write_text("- path: gone\n", encoding="utf-8")
    (tmp_path / "stray").write_text("", encoding="utf-8")
    assert index_problems(tmp_path) == ["no record: stray", "no file: gone"]


@pytest.mark.parametrize("record", records(), ids=lambda r: r["path"])
def test_record_is_complete(record):
    assert set(record) == FIELDS
    assert record["source_kind"] in KINDS
    assert record["upstream_url"].startswith("https://")
    assert record["site_path"].startswith("original/")
    if record["source_kind"] == "ontology":
        namespace = record["legacy_namespace"]
        assert f"<{namespace}>" in (SOURCES / record["path"]).read_text("utf-8")
    else:
        for text in (*NOTICE, record["upstream_url"]):
            assert text in record["notice"]


def test_site_paths_are_unique():
    paths = [record["site_path"] for record in records()]
    assert len(paths) == len(set(paths))


@pytest.mark.parametrize(
    "path", [r["path"] for r in records() if r["source_kind"] == "ontology"]
)
def test_ontology_source_parses_as_trig(path):
    assert len(Dataset().parse(SOURCES / path, format="trig"))
