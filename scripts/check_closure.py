"""Fail when an import closure holds one element name twice.

Files are read as raw YAML, because SchemaView merges same-named elements.

Exit codes: 0 clean, 1 duplicate name, 2 module imports a module,
3 missing file or unresolvable import.
"""

import http.client
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urljoin

import linkml_runtime
import yaml

LINKML_SCHEMAS = Path(linkml_runtime.__file__).parent / "linkml_model/model/schema"
LINKML_URL = "https://w3id.org/linkml/"
MODULE_BASE = "https://w3id.org/semanticdesktop/"
CATEGORIES = ("classes", "slots", "enums", "types", "subsets")
WEB = ("http://", "https://")


class Unresolved(Exception):
    """A file or import that cannot be read."""


def defined_names(source, text):
    """Return every element name as written, repeats included."""
    names = []
    for key, value in yaml.compose(text, Loader=yaml.SafeLoader).value:
        if key.value not in CATEGORIES or value.tag.endswith(":null"):
            continue
        if not isinstance(value, yaml.MappingNode):
            raise Unresolved(f"{source}: {key.value} is not a mapping")
        names += [name.value for name, _ in value.value]
    return names


def load(source):
    """Return the mapping and the element names of a path or URL."""
    try:
        if source.startswith(WEB):
            with urllib.request.urlopen(source, timeout=30) as response:  # noqa: S310
                text = response.read().decode()
        else:
            text = Path(source).read_text(encoding="utf-8")
        schema = yaml.safe_load(text)
        if not isinstance(schema, dict):
            raise Unresolved(f"{source}: not a schema")
        return schema, defined_names(source, text)
    except (OSError, ValueError, yaml.YAMLError, http.client.HTTPException) as error:
        raise Unresolved(f"{source}: {error}") from error


def resolve(name, source, prefixes):
    """Return the path or URL that an import of `source` names."""
    if not isinstance(name, str):
        raise Unresolved(f"{source}: import is not a name: {name!r}")
    if name.startswith(LINKML_URL):
        name = f"linkml:{name.removeprefix(LINKML_URL)}"
    if name.startswith(WEB):
        return f"{name}.yaml"
    prefix, colon, local = name.partition(":")
    if colon:
        if prefix == "linkml":
            return str(LINKML_SCHEMAS / f"{local}.yaml")
        if prefix in prefixes:
            return f"{prefixes[prefix]}{local}.yaml"
        raise Unresolved(f"{source}: unknown prefix in import {name}")
    if source.startswith(WEB):
        return urljoin(source, f"{name}.yaml")
    return str((Path(source).parent / f"{name}.yaml").resolve())


def is_module(schema):
    """Tell whether a schema is a vocabulary module of this project."""
    ident = str(schema.get("id", ""))
    return ident.startswith(MODULE_BASE) and ident != f"{MODULE_BASE}base"


def walk(root):
    """Load a closure; return its files and the imports of each."""
    files, edges, queue = {}, {}, [root]
    types = str(LINKML_SCHEMAS / "types.yaml")
    while queue:
        source = queue.pop()
        if source in files:
            continue
        schema, _ = files[source] = load(source)
        imports = schema.get("imports") or []
        imports = [imports] if isinstance(imports, str) else imports
        prefixes = schema.get("prefixes") or {}
        targets = [(name, resolve(name, source, prefixes)) for name in imports]
        edges[source] = [(name, target) for name, target in targets if target != types]
        queue += [target for _, target in edges[source]]
    return files, edges


def reaches_module(start, files, edges):
    seen, queue = set(), [start]
    while queue:
        source = queue.pop()
        if source not in seen:
            seen.add(source)
            queue += [target for _, target in edges[source]]
    return any(is_module(files[source][0]) for source in seen)


def crossings(files, edges):
    """Return one line per import that leads a module to a module."""
    return [
        f"{Path(source).name} imports {name}"
        for source, (schema, _) in files.items()
        if is_module(schema)
        for name, target in edges[source]
        if reaches_module(target, files, edges)
    ]


def duplicates(files, type_names):
    """Return one line per name that a closure defines twice.

    A slot may carry the name of a LinkML type: LinkML keeps them apart.
    """
    owners = {name: ["linkml:types"] for name in type_names}
    counted, slots = set(), set()
    for source, (schema, names) in files.items():
        # One schema reached by path and by URL counts once.
        identity = (str(schema.get("id", source)), tuple(names))
        if identity in counted:
            continue
        counted.add(identity)
        slots.update(schema.get("slots") or {})
        for name in names:
            owners.setdefault(name, []).append(source)
    return [
        f"{name}: defined in {' and '.join(found)}"
        for name, found in sorted(owners.items())
        if len(found) > 1
        and not (len(found) == 2 and found[0] == "linkml:types" and name in slots)
    ]


def main(paths):
    if not paths:
        print("no schema file named", file=sys.stderr)
        return 3
    crossed, doubled = {}, {}
    try:
        _, type_names = load(str(LINKML_SCHEMAS / "types.yaml"))
        for path in paths:
            files, edges = walk(str(Path(path).resolve()))
            crossed.update(dict.fromkeys(crossings(files, edges)))
            doubled.update(dict.fromkeys(duplicates(files, type_names)))
    except Unresolved as error:
        print(error, file=sys.stderr)
        return 3
    for line in [*crossed, *doubled]:
        print(line, file=sys.stderr)
    if crossed:
        return 2
    return 1 if doubled else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
