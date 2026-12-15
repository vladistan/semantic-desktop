# Changes

## Unreleased

- Twelve more modules, so every vocabulary of shared-desktop-ontologies 0.11.0-1
  is modelled: NIE, NAO and NRL, and the Phase 9 modules NFO, NUAO, NSO, NDO,
  NMM, NMO, NCAL, NEXIF and NID3.
- A new site layout: a left rail that groups the vocabularies, and a top bar with
  the vocabulary name and its pages, in a light and a dark scheme.
- The site no longer serves copies of the original files. The original-files page
  links each vocabulary to the host that holds it (SourceForge, Debsources,
  snapshot.debian.org, the Wayback Machine), and each module names the live
  original in `see_also`. The repository keeps the saved files. `just
  check-originals` asks each host whether its file still answers.
- The data dictionaries show class and slot URIs, a diagram legend, an ERD for
  each section, and diagrams for the dark scheme.
- `linkml` and `linkml-runtime` come from a pinned revision of a public fork until
  a release has the data dictionary options.

## 0.1.0 — 2026-12-11

- First layout: the `Resource` base module and the index of the source archive.
- The NCO, PIMO and TMO modules with generated RDF, OWL and Python files.
- A site with a page and a data dictionary per module, a table from each legacy
  URI to its new term, and the original files byte for byte.
- The site uses the Semantic Desktop colours and symbol mark, in a light and a dark
  scheme, and loads no Mermaid script.
