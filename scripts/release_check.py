"""Freeze release files, and stop a release that must not deploy.

Usage: release_check.py freeze <version>
       release_check.py check <version> [--site site]
Exit 0 pass, 1 stop (each reason on stderr), 2 usage.
"""

import argparse
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from typing import NamedTuple
from urllib.parse import unquote, urldefrag, urljoin, urlsplit

import yaml
from gen_pages import SITE_URL, module_names, schema_path

VERSION = re.compile(r"\d+\.\d+\.\d+")
# Board ids, plan ids, hosts under the author's domain and harness paths.
PRIVATE = re.compile(
    r"\bT[0-9]{3,}\b|\b[A-Z]+-[A-Z]+-[0-9]{2}\b"
    r"|(?i:\b[a-z0-9.-]+\.v-lad\.org)|[.]claude/"
)
OWN_SITE = re.compile(r"^https?://(?:www\.)?semanticdesktop\.link/")
LOGIN = re.compile(r"(?i)log[-_]?in|sign[-_]?in|oauth|saml|/(?:auth|sso)\b")
HEADERS = {"User-Agent": "release-check"}


class Result(NamedTuple):
    stops: list
    listed: list


def git(root, *args):
    return subprocess.run(
        ["git", *args], cwd=root, check=True, capture_output=True
    ).stdout


def release_files(root):
    """Return each release file name with the current file it is frozen from."""
    files = {"base.yaml": schema_path(root, "base")}
    for module in module_names(root):
        files[f"{module}.yaml"] = schema_path(root, module)
        for suffix in ("ttl", "owl", "jsonld"):
            name = f"{module}.{suffix}"
            files[name] = root / "project" / module / name
    return files


def freeze(root, version):
    target = root / "releases" / version
    target.mkdir(parents=True)
    for name, source in release_files(root).items():
        shutil.copyfile(source, target / name)


def release_tags(root, *options):
    """Return the `vX.Y.Z` tags, highest version first."""
    tags = git(root, "tag", "--list", "v*", "--sort=-v:refname", *options)
    return [t for t in tags.decode().split() if VERSION.fullmatch(t[1:])]


def check_folders(root, version):
    """Return a stop for each file in `releases/` that no release accounts for."""
    known = {f"releases/{version}/{name}" for name in release_files(root)}
    for tag in release_tags(root):
        if tag != f"v{version}":
            folder = f"releases/{tag[1:]}/"
            names = git(root, "ls-tree", "-r", "--name-only", tag, folder)
            known.update(names.decode().split())
    found = (root / "releases").rglob("*")
    return [
        f"{name} belongs to no release"
        for name in sorted(p.relative_to(root).as_posix() for p in found if p.is_file())
        if name not in known
    ]


def check_earlier(root, version):
    """Return a stop for each released file that a deploy would change or omit."""
    changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    removed = set(re.findall(r"^Removed: (\S+)", changelog, re.M))
    stops = []
    for tag in release_tags(root):
        old = tag[1:]
        if old == version:
            continue
        names = git(root, "ls-tree", "-r", "--name-only", tag, f"releases/{old}/")
        for name in names.decode().split():
            path = root / name
            if not path.is_file():
                stops.append(f"{name} is missing")
            elif name not in removed and path.read_bytes() != git(
                root, "show", f"{tag}:{name}"
            ):
                stops.append(f"{name} differs from tag {tag}")
    return stops


def check_freeze(root, version):
    stops = []
    for name, source in release_files(root).items():
        frozen = root / "releases" / version / name
        shown = f"releases/{version}/{name}"
        if not frozen.is_file():
            stops.append(f"{shown} is missing")
        elif frozen.read_bytes() != source.read_bytes():
            stops.append(f"{shown} differs from the current output")
    return stops


def check_versions(root, version):
    found = {}
    for name in ["base", *module_names(root)]:
        path = schema_path(root, name)
        schema = yaml.safe_load(path.read_text(encoding="utf-8"))
        found[path.relative_to(root).as_posix()] = str(schema["version"])
    about = "src/semanticdesktop/__about__.py"
    text = (root / about).read_text(encoding="utf-8")
    found[about] = re.search(r"""=\s*['"]([^'"]+)""", text)[1]
    stops = [
        f"{path} has version {value}, not {version}"
        for path, value in found.items()
        if value != version
    ]
    changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    entry = re.search(rf"^## {re.escape(version)}(\s.*)?$", changelog, re.M)
    if not entry or "unreleased" in entry[0]:
        stops.append(f"CHANGELOG.md has no entry for {version}")
    return stops


def is_upstream(name):
    """Tell whether a repository or site path holds bytes copied from upstream."""
    if name.startswith("site/original/"):
        return not name.endswith("/index.html")
    return name.startswith("sources/") and name != "sources/index.yaml"


class Links(HTMLParser):
    """Collect every `href` and `src` of a page."""

    def __init__(self):
        super().__init__()
        self.found = []

    def handle_starttag(self, tag, attrs):
        self.found += [v for k, v in attrs if k in ("href", "src") and v]


def hrefs(page):
    parser = Links()
    parser.feed(page.read_text(encoding="utf-8"))
    return parser.found


def pages(site):
    """Return the pages the build wrote; saved upstream pages are not among them."""
    return [
        p
        for p in sorted(site.rglob("*.html"))
        if not is_upstream(f"site/{p.relative_to(site).as_posix()}")
    ]


def latest_target(site):
    redirects = site / "_redirects"
    if redirects.is_file():
        match = re.search(r"^/latest/\* /([^/]+)/", redirects.read_text(), re.M)
        if match:
            return match[1]
    return "latest"


def links(site):
    """Return the broken internal links and the external addresses of a site."""
    broken, external = [], set()
    latest = latest_target(site)
    for page in pages(site):
        name = page.relative_to(site).as_posix()
        base = urljoin(SITE_URL, name)
        for href in hrefs(page):
            url = urldefrag(urljoin(base, href))[0]
            url = OWN_SITE.sub(SITE_URL, url)
            if not url.startswith(("http:", "https:")):
                continue
            if not url.startswith(SITE_URL):
                external.add(url)
                continue
            path = unquote(urlsplit(url).path).lstrip("/")
            if path.startswith("latest/"):
                path = f"{latest}/{path.removeprefix('latest/')}"
            target = site / path
            if target.is_dir():
                target /= "index.html"
            if not target.is_file():
                broken.append(f"{name} links to missing {href}")
    return broken, sorted(external)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


OPENER = urllib.request.build_opener(NoRedirect)


def request(url, method):
    """Return the status and `Location` of one unauthenticated request."""
    try:
        outgoing = urllib.request.Request(url, headers=HEADERS, method=method)
        with OPENER.open(outgoing, timeout=20) as response:
            return response.status, ""
    except urllib.error.HTTPError as error:
        return error.code, error.headers.get("Location", "")
    # An unreachable link is listed, so it is an answer and not a failure.
    except (urllib.error.URLError, TimeoutError, ConnectionError):
        return 0, ""


def fetch_status(url):
    """Follow redirects up to a login page; return the last status and location."""
    for _ in range(6):
        status, location = request(url, "HEAD")
        if status in (405, 501):
            status, location = request(url, "GET")
        if not (300 <= status < 400 and location) or LOGIN.search(location):
            break
        url = urljoin(url, location)
    return status, location


def check_links(site, fetch):
    broken, external = links(site)
    stops, listed = broken, []
    with ThreadPoolExecutor(max_workers=8) as pool:
        answers = pool.map(fetch, external)
        for url, (status, location) in zip(external, answers, strict=True):
            if status in (401, 403) or LOGIN.search(location):
                stops.append(f"{url} is not public")
            elif not 200 <= status < 300:
                listed.append(f"{url} answers {status or 'nothing'}")
    return stops, listed


def private(text):
    return sorted(set(PRIVATE.findall(text)))


def texts(root, site):
    """Yield name, text and upstream flag of everything a release publishes."""
    for name in git(root, "ls-files", "-z").decode().split("\0"):
        path = root / name
        if name and path.is_file():
            text = path.read_text(encoding="utf-8", errors="replace")
            yield name, f"{name}\n{text}", is_upstream(name)
    for path in sorted(p for p in site.rglob("*") if p.is_file()):
        name = f"site/{path.relative_to(site).as_posix()}"
        text = path.read_text(encoding="utf-8", errors="replace")
        yield name, f"{name}\n{text}", is_upstream(name)


def commits(root, version):
    """Yield each commit message since the previous release tag."""
    tags = release_tags(root, "--merged")
    previous = [t for t in tags if t != f"v{version}"]
    span = f"{previous[0]}..HEAD" if previous else "HEAD"
    for entry in git(root, "log", span, "-z", "--format=%h%n%B").decode().split("\0"):
        if entry:
            sha, _, message = entry.partition("\n")
            yield f"commit {sha}", message, False


def check_private(root, version, site):
    stops, listed = [], []
    for source in (texts(root, site), commits(root, version)):
        for name, text, upstream in source:
            found = [f"{name} holds a private reference: {m}" for m in private(text)]
            (listed if upstream else stops).extend(found)
    return stops, listed


def check(root, version, site, fetch=fetch_status):
    # Without a built site the link and site searches would pass on nothing.
    if not (site / "index.html").is_file():
        return Result([f"no built site in {site.name}"], [])
    link_stops, link_list = check_links(site, fetch)
    private_stops, private_list = check_private(root, version, site)
    stops = [
        *check_earlier(root, version),
        *check_folders(root, version),
        *check_freeze(root, version),
        *check_versions(root, version),
        *link_stops,
        *private_stops,
    ]
    return Result(stops, link_list + private_list)


def main(argv):
    # argparse, as a build step with two commands needs no CLI dependency.
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["freeze", "check"])
    parser.add_argument("version", help="release version, as in 0.1.0")
    parser.add_argument("--site", default="site", type=Path, help="built site")
    args = parser.parse_args(argv)
    root = Path.cwd()
    if not VERSION.fullmatch(args.version):
        print(f"not a release version: {args.version}", file=sys.stderr)
        return 2
    if args.command == "freeze":
        try:
            freeze(root, args.version)
        except FileExistsError:
            print(f"releases/{args.version} exists", file=sys.stderr)
            return 1
        return 0
    result = check(root, args.version, root / args.site)
    for line in result.listed:
        print(f"listed: {line}")
    for line in result.stops:
        print(f"stop: {line}", file=sys.stderr)
    print(f"stops={len(result.stops)} listed={len(result.listed)}")
    return 1 if result.stops else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
