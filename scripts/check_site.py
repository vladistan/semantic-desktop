"""Build and assemble the site into tmp/site; fail on a warning, a missing anchor, or a remote or missing image."""

import re
import subprocess
import sys
from pathlib import Path

import assemble_site
import gen_pages

SITE = Path("tmp/site")
IMG = re.compile(r'<img[^>]+src="([^"]+)"')


def build():
    result = subprocess.run(
        [sys.executable, "-m", "mkdocs", "build", "-d", str(SITE)],
        capture_output=True,
        text=True,
        check=False,
    )
    return result.returncode, (result.stdout + result.stderr).splitlines()


def pages():
    """Return the built pages; saved upstream pages are copies, not pages."""
    return [
        p
        for p in SITE.rglob("*.html")
        if p.relative_to(SITE).parts[0] != "original" or p.name == "index.html"
    ]


def check_images():
    total = remote = missing = 0
    for page in pages():
        for src in IMG.findall(page.read_text(encoding="utf-8")):
            total += 1
            if src.startswith(("http:", "https:")):
                remote += 1
            elif not src.startswith("data:"):
                path = src.split("#")[0].split("?")[0]
                # A root-absolute path such as the one on 404.html starts at the site root.
                target = (
                    SITE / path.lstrip("/")
                    if path.startswith("/")
                    else page.parent / path
                )
                if not target.exists():
                    missing += 1
    return total, remote, missing


if __name__ == "__main__":
    gen_pages.generate(Path.cwd())
    code, log = build()
    if code == 0:
        assemble_site.assemble(Path.cwd(), SITE)
    anchors = [line for line in log if "no such anchor" in line]
    warnings = [
        line for line in log if line.startswith("WARNING") and line not in anchors
    ]
    total, remote, missing = check_images() if code == 0 else (0, 0, 0)
    print(
        f"build={code} anchors={len(anchors)} warnings={len(warnings)} img={total} remote={remote} missing={missing}"
    )
    for line in anchors + warnings:
        print(line)
    sys.exit(1 if code or anchors or warnings or remote or missing else 0)
