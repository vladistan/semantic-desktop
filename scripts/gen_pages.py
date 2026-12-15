"""Write the site pages that come from the schema, the source index and the changelog.

Usage: gen_pages.py
Writes into `docs/` and `overrides/`; every file it writes is ignored by git.
"""

import html
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import NamedTuple
from urllib.parse import urlsplit

import yaml

SITE_URL = "https://semanticdesktop.link/"
SNAPSHOT = "https://snapshot.debian.org/package/shared-desktop-ontologies/"
SCHEMAS = "src/semanticdesktop/schema"
LISTING = "sources/https___sources.debian.org_src_shared-desktop-ontologies_0.11.0-1_"
# Folders of the upstream package that hold no vocabulary.
NOT_VOCABULARIES = {".pc", "base", "cmake", "debian", "docs"}
PREFIX = re.compile(
    r"^@prefix\s+(\w+):\s*<(http://www\.semanticdesktop\.org/[^>]+)>", re.M
)
MERMAID = re.compile(r"^```mermaid\n.*?^```\n", re.M | re.S)

FRONT = """# Semantic Desktop

!!! note "Mirror"
    This is a mirror until the official site is resolved. Authors, please contact us:
    [open an issue](https://github.com/vladistan/semantic-desktop/issues).

The Semantic Desktop (NEPOMUK / OSCAF) vocabularies describe contacts, tasks and
personal information. Their `semanticdesktop.org` addresses no longer resolve.
This site gives each term a new address and links to the original files.

The LinkML modules are an attributed adaptation, taken under the BSD-style terms,
with no endorsement by the original authors.

## Contents

- Modules: {modules}
- [Original files](original/index.md): links to the upstream hosts
- [Legacy tables](vocabularies.md): the new term for each legacy URI
- [Licence](licence.md)
"""

MISSING = """{{% extends "main.html" %}}
{{% block content %}}
<h1>Page not found</h1>
<ul>
{items}
<li><a href="/vocabularies/">All vocabularies</a></li>
</ul>
{{% endblock %}}
"""


class Term(NamedTuple):
    name: str
    kind: str
    folder: str
    page: str
    uri: str
    legacy: str
    deprecated: bool


def load(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def schema_path(root, name):
    return root / SCHEMAS / f"{name}.yaml"


def module_names(root):
    return sorted(p.stem for p in (root / SCHEMAS).glob("*.yaml") if p.stem != "base")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def terms(root, module):
    """Return one row per class, property and individual of a module."""
    schema = load(schema_path(root, module))
    prefixes = schema["prefixes"]

    def expand(curie):
        prefix, local = curie.split(":", 1)
        return f"{prefixes[prefix]}{local}" if prefix in prefixes else curie

    def term(name, kind, folder, page, uri, element):
        legacy = expand(element["exact_mappings"][0])
        deprecated = bool(element.get("deprecated"))
        return Term(name, kind, folder, page, expand(uri), legacy, deprecated)

    found = {}
    for kind, key, uri, folder in (
        ("class", "classes", "class_uri", "classes"),
        ("property", "slots", "slot_uri", "slots"),
    ):
        for name, element in schema.get(key, {}).items():
            found[name] = term(name, kind, folder, name, element[uri], element)
    for enum, definition in schema.get("enums", {}).items():
        for name, value in definition["permissible_values"].items():
            row = term(name, "individual", "enums", enum, value["meaning"], value)
            found.setdefault(name, row)
    return sorted(found.values(), key=lambda t: (t.name.casefold(), t.name))


def code(text):
    return f"<code>{html.escape(text)}</code>"


def link(target, text):
    return f'<a href="{html.escape(target)}">{html.escape(text)}</a>'


def row(cells, anchor=""):
    attribute = f' id="{anchor}"' if anchor else ""
    return f"<tr{attribute}>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"


def table(heads, rows):
    head = "".join(f"<th>{h}</th>" for h in heads)
    return f"<table>\n<tr>{head}</tr>\n" + "\n".join(rows) + "\n</table>\n"


def term_row(term):
    cells = [
        link(f"reference/{term.folder}/{term.page}/", term.name),
        term.kind,
        code(term.uri),
        code(term.legacy),
        "yes" if term.deprecated else "no",
    ]
    return row(cells, term.name)


def releases(root):
    """Return the frozen versions, oldest first."""
    folders = (root / "releases").glob("*.*.*")
    return sorted(
        (p.name for p in folders), key=lambda v: [int(x) for x in v.split(".")]
    )


def documentation(schema):
    """Return the paragraph that links the upstream page, when there is one."""
    if "see_also" not in schema:
        return []
    return [
        f"Original documentation: {link(schema['see_also'][0], 'SourceForge page')}, "
        f"{link('../original/', 'all original files')}."
    ]


def module_page(root, module):
    schema = load(schema_path(root, module))
    files = [link(f"{module}.yaml", "LinkML YAML")]
    for version in releases(root)[-1:]:
        files += [
            link(f"../{version}/{module}.{suffix}", f"{version} {suffix}")
            for suffix in ("yaml", "ttl", "owl", "jsonld")
            if (root / "releases" / version / f"{module}.{suffix}").is_file()
        ]
    lines = [
        f"# {schema['title']}",
        schema["description"],
        f"Version {schema['version']}. Files: {', '.join(files)}.",
        *documentation(schema),
        "[Data dictionary](datadict/index.md) · [Reference](reference/index.md)",
        "## Terms",
        table(
            ("Name", "Kind", "URI", "Legacy URI", "Deprecated"),
            [term_row(t) for t in terms(root, module)],
        ),
    ]
    return "\n\n".join(lines)


def reference_pages(root, module):
    target = root / "docs" / module / "reference"
    generator = Path(sys.executable).parent / "gen-doc"
    subprocess.run(
        [
            str(generator),
            "--subfolder-type-separation",
            "-d",
            str(target),
            str(schema_path(root, module)),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
    )
    # The site renders no Mermaid; the data dictionary has the diagrams as SVG.
    for page in target.rglob("*.md"):
        page.write_text(
            MERMAID.sub("", page.read_text(encoding="utf-8")), encoding="utf-8"
        )


def original_label(record):
    """Return the link text of one original file."""
    host = urlsplit(record["upstream_url"]).hostname
    if record["source_kind"] == "ontology":
        return f"Debsources {record['version']}"
    return {"web.archive.org": "Wayback copy"}.get(host, "SourceForge page")


def original_links(root):
    """Return the modules with their links, then the package listings."""
    modules, listings = {}, []
    for record in load(root / "sources/index.yaml"):
        entry = (original_label(record), record["upstream_url"])
        if record["module"]:
            modules.setdefault(record["module"], []).append((record, entry))
        else:
            listings.append((f"Debsources {record['version']}", record["upstream_url"]))
    listings.append(("snapshot.debian.org", SNAPSHOT))
    return modules, listings


def original_urls(root):
    """Return every address the original-files page links."""
    modules, listings = original_links(root)
    urls = [e[1] for entries in modules.values() for _, e in entries]
    return sorted({*urls, *(url for _, url in listings)})


def original_pages(root):
    modules, listings = original_links(root)
    rows = []
    for module in sorted(modules):
        entries = sorted(modules[module], key=lambda item: item[1][0])
        links = " · ".join(link(url, label) for _, (label, url) in entries)
        namespace = next(r["legacy_namespace"] for r, _ in entries)
        rows.append(row([module.upper(), code(namespace), links], module))
    shown = "\n".join(f"- {link(url, label)}" for label, url in listings)
    write(
        root / "docs/original/index.md",
        "# Original files\n\n"
        "This site does not serve the original files; each link goes to the host "
        "that holds them. The repository keeps a saved copy of each file in "
        "`sources/`, with its origin and terms. The Debian package "
        "shared-desktop-ontologies states its terms as BSD-style or CC BY-SA 3.0.\n\n"
        f"{table(('Vocabulary', 'Legacy namespace', 'Links'), rows)}\n"
        f"## Package listings\n\n{shown}\n",
    )


def namespaces(root):
    """Return the legacy namespace of each prefix that an archived source declares."""
    found = {}
    for path in sorted((root / "sources").glob("*.trig.in")):
        found.update(PREFIX.findall(path.read_text(encoding="utf-8")))
    return found


def vocabularies(root):
    listing = (root / LISTING).read_text(encoding="utf-8")
    names = re.findall(
        r'href="/src/shared-desktop-ontologies/0\.11\.0-1/([^"/]+)"', listing
    )
    return sorted(
        n for n in set(names) - NOT_VOCABULARIES if "." not in n and n.islower()
    )


def vocabulary_page(root):
    modelled, legacy = module_names(root), namespaces(root)
    rows = []
    for name in vocabularies(root):
        old = code(legacy[name]) if name in legacy else "not recorded"
        new, page = "not yet modelled", html.escape(name)
        if name in modelled:
            new = code(f"https://w3id.org/semanticdesktop/{name}#")
            page = link(f"../{name}/", name)
        rows.append(row([page, old, new]))
    return (
        "# Vocabularies\n\n"
        "The vocabularies of shared-desktop-ontologies 0.11.0-1. Each module page maps\n"
        "every legacy URI of its vocabulary to the new term.\n\n"
        + table(("Vocabulary", "Legacy namespace", "New namespace"), rows)
    )


def licence_page(root):
    text = html.escape((root / "LICENSE").read_text(encoding="utf-8"))
    return (
        f"# Licence\n\nThe upstream copyright notice and terms.\n\n<pre>{text}</pre>\n"
    )


def clean(root, modules):
    stale = [root / "docs/original"]
    stale += [root / "docs" / module / "reference" for module in modules]
    for folder in filter(Path.exists, stale):
        shutil.rmtree(folder)


def generate(root):
    modules = module_names(root)
    docs = root / "docs"
    clean(root, modules)
    links = ", ".join(f"[{m.upper()}]({m}/index.md)" for m in modules)
    write(docs / "index.md", FRONT.format(modules=links))
    write(docs / "licence.md", licence_page(root))
    write(docs / "changelog.md", (root / "CHANGELOG.md").read_text(encoding="utf-8"))
    write(docs / "vocabularies.md", vocabulary_page(root))
    items = "\n".join(f'<li><a href="/{m}/">{m.upper()}</a></li>' for m in modules)
    write(root / "overrides/404.html", MISSING.format(items=items))
    for module in modules:
        write(docs / module / "index.md", module_page(root, module))
        shutil.copy(schema_path(root, module), docs / module)
        reference_pages(root, module)
    original_pages(root)


if __name__ == "__main__":
    # A build step with no arguments, so no CLI framework dependency.
    generate(Path.cwd())
