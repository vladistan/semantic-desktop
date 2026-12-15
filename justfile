# Task runner for the Semantic Desktop vocabularies.

# Diagram server (Kroki), read from the environment.
kroki_server := env('KROKI_SERVER', '')

# Vocabulary modules; a module is added with its schema file.
modules := "nrl nao nie nco pimo tmo nfo nuao nso ndo nmm nmo ncal nexif nid3"

pkg := "src/semanticdesktop"
source_schema_dir := pkg / "schema"
base_schema := source_schema_dir / "base.yaml"

# Scratch output of gen-project; gitignored.
proj := "proj"

# Artifacts promoted out of proj; committed.
gendir := "project"

docdir := "docs"
config_yaml := "--config-file config.yaml"

# Extra gen-markdown-datadict flags; the linkml build pinned in pyproject.toml has them.
# The diagram themes hold the brand colours of docs/stylesheets/extra.css.
datadict_flags := '--uris --single-erd --group-by-source --erd-per-section --erd-legend --diagram-theme-vars docs/assets/diagram-theme.json --diagram-dark-theme-vars docs/assets/diagram-theme-dark.json --diagram-focus-style "fill:#b1e5ff,stroke:#005a9c,stroke-width:3px,color:#000000"'

# Netlify site that serves the docs; a deploy without it stops, as the CLI would create a site.
netlify_site_id := env('NETLIFY_SITE_ID', '')

# Formatter for generated Python.
ruff := "uvx ruff@0.16.6"

export PYTHONHASHSEED := "0"

_default:
    @just --list

# --- Project management -----------------------------------------------------

# Install dependencies
[group('project management')]
install:
    uv sync --group dev

# Remove generated files; the committed Kroki cache stays
[group('project management')]
clean:
    rm -rf {{proj}} tmp reference site overrides/404.html {{docdir}}/original
    rm -f {{docdir}}/index.md {{docdir}}/licence.md {{docdir}}/changelog.md {{docdir}}/vocabularies.md
    for m in {{modules}}; do rm -rf {{docdir}}/$m/index.md {{docdir}}/$m/$m.yaml {{docdir}}/$m/reference; done
    for m in {{modules}}; do rm -rf {{docdir}}/$m/datadict/index.md {{docdir}}/$m/datadict/images/*.svg {{gendir}}/$m {{pkg}}/$m; done

# --- Model development ------------------------------------------------------

# Generate each module as one materialised YAML document
[group('model development')]
gen-schema:
    mkdir -p reference/schema
    for m in {{modules}}; do uv run --group dev gen-yaml {{source_schema_dir}}/$m.yaml > reference/schema/$m.yaml || exit 1; done

# Generate the Python models: dataclass and Pydantic; needs no diagram server
[group('model development')]
gen-python:
    #!/usr/bin/env bash
    set -euo pipefail
    for m in {{modules}}; do
      out={{pkg}}/$m
      mkdir -p $out
      uv run --group dev gen-python --no-metadata {{source_schema_dir}}/$m.yaml > $out/dataclass.py
      uv run --group dev gen-pydantic {{source_schema_dir}}/$m.yaml --meta full --extra-fields forbid > $out/model.py
      uv run --group dev python scripts/unshadow_types.py $out/model.py
      {{ruff}} check --fix --quiet $out/dataclass.py $out/model.py || true
      {{ruff}} format --quiet $out/dataclass.py $out/model.py
      uv run --group dev python scripts/stamp_licence.py $out/dataclass.py $out/model.py
    done

# Generate every artifact; config.yaml decides which generators run
[group('model development')]
gen-project: gen-python
    #!/usr/bin/env bash
    set -euo pipefail
    for m in {{modules}}; do
      mkdir -p {{proj}} {{gendir}}/$m
      uv run --group dev gen-project {{config_yaml}} -d {{proj}} {{source_schema_dir}}/$m.yaml
      mv {{proj}}/owl/$m.owl.ttl {{gendir}}/$m/$m.ttl
      uv run --group dev python scripts/stamp_licence.py {{gendir}}/$m/$m.ttl
    done
    left=$([ -d {{proj}} ] && find {{proj}} -type f || true)
    if [ -n "$left" ]; then echo "error: unpromoted files: $left" >&2; exit 1; fi

# Stop before any page is removed when no diagram server is set
_require-kroki:
    @test -n "{{kroki_server}}" || { echo "error: KROKI_SERVER is empty" >&2; exit 1; }

# Remove the data dictionary pages and SVGs, so no stale file stays; the Kroki cache stays
_clean-datadict:
    for m in {{modules}}; do rm -f {{docdir}}/$m/datadict/index.md {{docdir}}/$m/datadict/images/*.svg; done

# --pretty-format-svg stays off: it re-indents label HTML and blanks long names.
# --debug stays off: it adds a YAML block to every class.
# Render the data dictionaries and SVG diagrams; contacts the Kroki server only for new diagrams.
# Fails when the server refuses a render or an ERD image is missing.
[group('model development')]
gen-datadict: _require-kroki _clean-datadict
    #!/usr/bin/env bash
    set -euo pipefail
    mkdir -p tmp
    for m in {{modules}}; do
      dir={{docdir}}/$m/datadict
      log=tmp/gen-datadict-$m.log
      mkdir -p $dir/images
      uv run --group dev python scripts/erd_schema.py $m {{source_schema_dir}} tmp/erd-schema
      uv run --group dev gen-markdown-datadict --anchor-style mkdocs {{datadict_flags}} \
        --kroki-server "{{kroki_server}}" \
        --diagram-dir $dir/images \
        tmp/erd-schema/$m.yaml > $dir/index.md 2> $log || { cat $log >&2; exit 1; }
      cat $log >&2
      uv run --group dev python scripts/anchor_deprecated.py $dir/index.md
      if grep -q '```mermaid' $dir/index.md; then
        echo "error: the diagram server refused a render; the page holds inline Mermaid" >&2; exit 1; fi
      test -s $dir/images/erd_diagram.svg \
        || { echo "error: $dir/images/erd_diagram.svg is missing or empty" >&2; exit 1; }
    done

# Generate per-element reference pages on demand; not part of the site. Classes, slots, enums
# and types get their own folders, so a class and a slot with one name do not collide on a
# case-insensitive file system.
[group('model development')]
gen-doc:
    rm -rf reference/elements
    mkdir -p reference/elements
    for m in {{modules}}; do uv run --group dev gen-doc --subfolder-type-separation -d reference/elements/$m {{source_schema_dir}}/$m.yaml || exit 1; done

# Generate the Python models, run all tests and the name closure check
[group('model development')]
test: gen-python _test-python _test-closure

# Lint every schema file with the rules of .linkmllint.yaml, and the repository Python
[group('model development')]
lint:
    uv run --group dev linkml-lint -c .linkmllint.yaml {{source_schema_dir}}
    {{ruff}} check .
    {{ruff}} format --check .

# --- Refactor safety --------------------------------------------------------

# Record the induced slots of every class before a refactor
[group('refactor safety')]
slots-baseline:
    mkdir -p tmp
    for m in {{modules}}; do uv run --group dev python scripts/induced_slots.py dump {{source_schema_dir}}/$m.yaml tmp/induced-slots-$m.json || exit 1; done

# Fail when a refactor changed any induced slot; descriptions are ignored
[group('refactor safety')]
slots-check:
    for m in {{modules}}; do uv run --group dev python scripts/induced_slots.py compare {{source_schema_dir}}/$m.yaml tmp/induced-slots-$m.json || exit 1; done

# Build the site into tmp/site; fail on a warning, a missing anchor, or a remote or missing image
[group('refactor safety')]
check-docs:
    uv run --group dev python scripts/check_site.py

# Ask each upstream host whether the original files the site links to still answer (needs the network; not in the tests)
[group('refactor safety')]
check-originals:
    uv run --group dev python scripts/check_originals.py

# Fail when code differs from git HEAD once comments and docstrings are removed (SQL, Python, shell)
[group('refactor safety')]
check-comments:
    uv run --group dev python scripts/check_comments.py

# Fail when two tracked or built paths differ only by case; they collide on a case-insensitive file system
[group('refactor safety')]
check-paths:
    uv run --group dev python scripts/check_paths.py

# Fail when a slot_usage entry carries a description; a slot has one description
[group('refactor safety')]
check-usage:
    for f in {{source_schema_dir}}/*.yaml; do uv run --group dev python scripts/check_usage.py $f || exit 1; done

# Everything a schema refactor must pass: same induced slots, passing tests, clean site build,
# no case collisions, no description in slot_usage
[group('refactor safety')]
verify: slots-check test check-docs check-paths check-usage

# --- Tests ------------------------------------------------------------------

_test-python:
    uv run --group dev python -m pytest tests --cov=scripts --cov-report=term-missing --cov-fail-under=80

_test-closure:
    uv run --group dev python scripts/check_closure.py {{source_schema_dir}}/*.yaml

# --- Documentation ----------------------------------------------------------

# Regenerate every input of the site
[group('documentation')]
update-docs: gen-project

# Write the site pages that are not committed
[group('documentation')]
gen-pages:
    uv run --group dev python scripts/gen_pages.py

# Serve the site; 0.0.0.0 exposes it on the network, 127.0.0.1 keeps it local
[group('documentation')]
serve-docs: update-docs gen-pages
    uv run --group dev mkdocs serve -a 127.0.0.1:9029

# Alias for serve-docs
[group('documentation')]
serve-data-dict: serve-docs

# Build and assemble the site into site/ from committed files; fail on any warning
[group('documentation')]
build-site: gen-pages
    uv run --group dev mkdocs build --strict -d site
    uv run --group dev python scripts/assemble_site.py site

# --- Release ------------------------------------------------------------------

# Copy the stamped files and base.yaml into releases/<version>/; fails when it exists
[group('release')]
freeze-release version:
    uv run --group dev python scripts/release_check.py freeze {{version}}

# Build the site and stop on anything that must not deploy
[group('release')]
release-check version: build-site
    uv run --group dev python scripts/release_check.py check {{version}} --site site

# Check the live site; add --w3id after the w3id registration is merged
[group('release')]
smoke *flags:
    uv run --group dev python scripts/smoke.py {{flags}}

# --- Deployment ---------------------------------------------------------------
# The Netlify CLI uploads the built site; the host does not build from git.
# Production deploys run from the release workflow only.

# Upload the site as a draft and print its preview URL; production stays as it is
[group('deployment')]
deploy-preview: build-site
    @test -n "{{netlify_site_id}}" || { echo "error: set NETLIFY_SITE_ID; an empty id makes the Netlify CLI create a new site" >&2; exit 1; }
    NETLIFY_SITE_ID={{netlify_site_id}} netlify deploy --no-build --dir site --message "preview $(git describe --tags --always --dirty)"
