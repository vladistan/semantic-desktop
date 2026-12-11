"""Check the live site, and the w3id addresses once they are registered.

Usage: smoke.py [--w3id] [--site-url URL] [--w3id-url URL]
Reads the expected bytes from the checkout, so run it at the released commit.
Saved original pages are checked as pages: the host rewrites their links.
`NETLIFY_APEX_IP` overrides the load balancer address.
"""

import argparse
import functools
import http.client
import os
import socket
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urljoin, urlsplit

import yaml
from assemble_site import MEDIA_TYPES
from gen_pages import SITE_URL, module_names, releases, schema_path
from release_check import OPENER

W3ID_URL = "https://w3id.org/semanticdesktop/"
APEX_IP = "75.2.60.5"
NEGOTIATED = {
    "text/turtle": "ttl",
    "application/rdf+xml": "owl",
    "application/ld+json": "jsonld",
    "text/html": "",
}


def fetch(url, accept="*/*", follow=True):
    """Return status, headers and body; certificates are always verified."""
    request = urllib.request.Request(url, headers={"Accept": accept})
    opener = urllib.request.build_opener() if follow else OPENER
    try:
        with opener.open(request, timeout=20) as response:
            return response.status, response.headers, response.read()
    except urllib.error.HTTPError as error:
        return error.code, error.headers, b""


def expect(what, found, wanted):
    if found != wanted:
        raise AssertionError(f"{what} is {found!r}, not {wanted!r}")


def server_row(site):
    expect("Server header", fetch(site)[1].get("Server"), "Netlify")


def bytes_row(url, local):
    status, _, body = fetch(url)
    expect("status", status, 200)
    if body != local.read_bytes():
        raise AssertionError(f"differs from {local.name}")


def page_row(url):
    """A saved page is a page; the host rewrites its links, so its bytes differ."""
    status, headers, body = fetch(url)
    expect("status", status, 200)
    expect("media type", headers.get_content_type(), "text/html")
    if not body:
        raise AssertionError("is empty")


def type_row(url, media):
    status, headers, _ = fetch(url)
    expect("status", status, 200)
    expect("media type", headers.get("Content-Type"), media)


def apex_row(host, resolve, address):
    expect("address", resolve(host), [address])


def redirect_row(url, accept, status, location):
    found, headers, _ = fetch(url, accept, follow=False)
    expect("status", found, status)
    expect("location", urljoin(url, headers.get("Location", "")), location)


def resolved_row(url, accept, local):
    status, _, body = fetch(url, accept)
    expect("status", status, 200)
    if local and body != local.read_bytes():
        raise AssertionError(f"differs from {local.name}")


def originals(root):
    index = root / "sources/index.yaml"
    for record in yaml.safe_load(index.read_text(encoding="utf-8")):
        yield record["site_path"], root / "sources" / record["path"]


def host_rows(root, site, resolve, address):
    """Return the rows that need the host only, as name and check."""
    site = site.rstrip("/") + "/"
    published = [(f"{m}/{m}.yaml", schema_path(root, m)) for m in module_names(root)]
    for version in releases(root)[-1:]:
        folder = root / "releases" / version
        published += [(f"{version}/{p.name}", p) for p in sorted(folder.iterdir())]
    published += list(originals(root))
    rows = [("host server", functools.partial(server_row, site))]
    typed = {}
    for path, local in published:
        suffix = next((s for s in MEDIA_TYPES if path.endswith(s)), None)
        if suffix and suffix not in typed:
            typed[suffix] = path
        if path.startswith("original/") and path.endswith(".html"):
            rows.append((f"page {path}", functools.partial(page_row, site + path)))
        elif path.startswith("original/") or path.count("/") == 1:
            check = functools.partial(bytes_row, site + path, local)
            rows.append((f"bytes {path}", check))
    for suffix, path in typed.items():
        check = functools.partial(type_row, site + path, MEDIA_TYPES[suffix])
        rows.append((f"type {suffix}", check))
    host = urlsplit(site).hostname
    rows.append(("apex record", functools.partial(apex_row, host, resolve, address)))
    return rows


def w3id_rows(root, site, w3id):
    """Return the rows of the w3id rules for the base, each module and the newest release."""
    site, w3id = site.rstrip("/") + "/", w3id.rstrip("/") + "/"

    def redirect(name, accept, status, target):
        check = functools.partial(redirect_row, w3id + name, accept, status, target)
        label = f"w3id {name or 'base'} {'' if accept == '*/*' else accept}".rstrip()
        return label, check

    rows = [redirect("", "*/*", 302, site)]
    for version in releases(root)[-1:]:
        for module in module_names(root):
            folder = root / "releases" / version
            for accept, suffix in NEGOTIATED.items():
                for prefix, target in (("", "latest"), (f"{version}/", version)):
                    page = f"{module}/"
                    path = f"{target}/{module}.{suffix}" if suffix else page
                    rows.append(redirect(prefix + module, accept, 303, site + path))
                    local = folder / f"{module}.{suffix}" if suffix else None
                    name = f"w3id resolve {prefix}{module} {accept}"
                    url = w3id + prefix + module
                    check = functools.partial(resolved_row, url, accept, local)
                    rows.append((name, check))
            for suffix in ("yaml", "ttl"):
                name = f"{version}/{module}.{suffix}"
                rows.append(redirect(name, "*/*", 302, site + name))
    return rows


def run(rows):
    failures = []
    for name, check in rows:
        try:
            check()
        # URLError and certificate errors are `OSError`.
        except (AssertionError, OSError, http.client.HTTPException) as error:
            failures.append(f"{name}: {error}")
    return failures


def resolve(host):
    return socket.gethostbyname_ex(host)[2]


def main(argv):
    # argparse, as a check with three options needs no CLI dependency.
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--w3id", action="store_true", help="add the w3id rows")
    parser.add_argument("--site-url", default=SITE_URL, help="host to check")
    parser.add_argument("--w3id-url", default=W3ID_URL, help="w3id base")
    args = parser.parse_args(argv)
    root = Path.cwd()
    address = os.environ.get("NETLIFY_APEX_IP", APEX_IP)
    rows = host_rows(root, args.site_url, resolve, address)
    if args.w3id:
        rows += w3id_rows(root, args.site_url, args.w3id_url)
    failures = run(rows)
    for line in failures:
        print(line, file=sys.stderr)
    print(f"rows={len(rows)} failures={len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
