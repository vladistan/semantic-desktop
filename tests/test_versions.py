"""The package, the schema and the changelog name one version."""

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).parent.parent
PKG = ROOT / "src" / "semanticdesktop"


def package_version():
    text = (PKG / "__about__.py").read_text(encoding="utf-8")
    return re.search(r"""^\w+ = ['"]([^'"]+)['"]""", text, re.MULTILINE).group(1)


def schema_version():
    path = PKG / "schema" / "base.yaml"
    return str(yaml.safe_load(path.read_text(encoding="utf-8"))["version"])


def changelog_version():
    text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    return re.search(r"^## (?!Unreleased)(\S+)", text, re.MULTILINE).group(1)


def test_versions_agree():
    assert package_version() == schema_version() == changelog_version()
