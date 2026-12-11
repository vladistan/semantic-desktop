"""Add the releases, the original files and the host rules to a built site.

Usage: assemble_site.py <site folder>
"""

import shutil
import sys
from pathlib import Path

import yaml
from gen_pages import releases

MEDIA_TYPES = {
    ".ttl": "text/turtle",
    ".trig": "application/trig",
    ".trig.in": "application/trig",
    ".owl": "application/rdf+xml",
    ".rdf": "application/rdf+xml",
    ".jsonld": "application/ld+json",
    ".yaml": "text/yaml; charset=utf-8",
}
CORS = "Access-Control-Allow-Origin: *"


def copy_originals(root, site):
    index = root / "sources/index.yaml"
    for record in yaml.safe_load(index.read_text(encoding="utf-8")):
        target = site / record["site_path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(root / "sources" / record["path"], target)


def headers(site, versions):
    """Return the `_headers` text: one rule per typed or shared file."""
    shared = {"original", *versions}
    blocks = [f"/latest/*\n  {CORS}\n"]
    for path in sorted(p for p in site.rglob("*") if p.is_file()):
        name = path.relative_to(site)
        lines = [
            f"Content-Type: {media}"
            for suffix, media in MEDIA_TYPES.items()
            if path.name.endswith(suffix)
        ]
        if name.parts[0] in shared and path.suffix != ".html":
            lines.append(CORS)
        if lines:
            body = "".join(f"  {line}\n" for line in lines)
            blocks.append(f"/{name.as_posix()}\n{body}")
    return "".join(blocks)


def assemble(root, site):
    versions = releases(root)
    for version in versions:
        shutil.copytree(root / "releases" / version, site / version, dirs_exist_ok=True)
    copy_originals(root, site)
    for path in site.rglob("*.py"):
        if path.relative_to(site).parts[0] != "original":
            path.unlink()
    redirects = "".join(f"/latest/* /{v}/:splat 302\n" for v in versions[-1:])
    (site / "_redirects").write_text(redirects, encoding="utf-8")
    (site / "_headers").write_text(headers(site, versions), encoding="utf-8")


def main(argv):
    # A build step with one folder argument, so no CLI framework dependency.
    if len(argv) != 1:
        print("usage: assemble_site.py <site folder>", file=sys.stderr)
        return 2
    assemble(Path.cwd(), Path(argv[0]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
