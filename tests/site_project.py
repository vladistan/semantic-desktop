"""A throwaway copy of the files that the site is built from."""

import shutil
import subprocess
import sys
from pathlib import Path

import assemble_site
import gen_pages

ROOT = Path(__file__).parent.parent
FILES = ("mkdocs.yml", "CHANGELOG.md", "LICENSE", "scripts/nav_hook.py")
FOLDERS = ("docs", "overrides", "sources", "releases", "src/semanticdesktop/schema")


def copy_project(target):
    for name in FILES:
        (target / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / name, target / name)
    for name in FOLDERS:
        shutil.copytree(ROOT / name, target / name)
    return target


def build(root):
    """Return the project root; its built site is in `site/`."""
    gen_pages.generate(root)
    subprocess.run(
        [sys.executable, "-m", "mkdocs", "build", "--strict", "-d", "site"],
        cwd=root,
        check=True,
        capture_output=True,
    )
    assemble_site.assemble(root, root / "site")
    return root
