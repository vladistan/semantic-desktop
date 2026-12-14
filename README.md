# semantic-desktop

LinkML adaptation of the Semantic Desktop (NEPOMUK / OSCAF) vocabularies, with a
mirror of the original files.

The LinkML modules are an attributed adaptation of the upstream ontologies,
taken under the BSD-style terms, with no endorsement by the original authors.

## Vocabularies

Modules live in `src/semanticdesktop/schema/`. `base.yaml` holds the root class;
each vocabulary module is added with its schema file.

| Vocabulary | LinkML module | Source |
|---|---|---|
| NRL, representation language | `src/semanticdesktop/schema/nrl.yaml` | `sources/v011_nrl.trig.in` |
| NAO, annotation | `src/semanticdesktop/schema/nao.yaml` | `sources/v011_nao.trig.in` |
| NIE, information elements | `src/semanticdesktop/schema/nie.yaml` | `sources/v011_nie.trig.in` |
| NCO, contacts | `src/semanticdesktop/schema/nco.yaml` | `sources/v011_nco.trig.in` |
| PIMO, personal information model | `src/semanticdesktop/schema/pimo.yaml` | `sources/v011_pimo.trig.in` |
| TMO, task management | `src/semanticdesktop/schema/tmo.yaml` | `sources/v011_tmo.trig.in` |
| NFO, files | `src/semanticdesktop/schema/nfo.yaml` | `sources/v011_nfo.trig.in` |
| NUAO, user actions | `src/semanticdesktop/schema/nuao.yaml` | `sources/v011_nuao.trig.in` |
| NSO, sharing | `src/semanticdesktop/schema/nso.yaml` | `sources/v011_nso.trig.in` |
| NDO, downloads | `src/semanticdesktop/schema/ndo.yaml` | `sources/v011_ndo.trig.in` |
| NMM, multimedia | `src/semanticdesktop/schema/nmm.yaml` | `sources/v011_nmm.trig.in` |
| NMO, messages | `src/semanticdesktop/schema/nmo.yaml` | `sources/v011_nmo.trig.in` |
| NCAL, calendar | `src/semanticdesktop/schema/ncal.yaml` | `sources/v011_ncal.trig.in` |
| NEXIF, image metadata | `src/semanticdesktop/schema/nexif.yaml` | `sources/v011_nexif.trig.in` |
| NID3, audio metadata | `src/semanticdesktop/schema/nid3.yaml` | `sources/v011_nid3.trig.in` |

`sources/index.yaml` records the origin of every file in `sources/`.

## Commands

Edit only `src/semanticdesktop/schema/`. `just gen-project` regenerates the
other model files.

| Command | Does |
|---|---|
| `just install` | Install dependencies |
| `just lint` | Lint the schema and the Python |
| `just test` | Run the tests and the name closure check |
| `just gen-project` | Regenerate the Python models and OWL |
| `just gen-datadict` | Render the data dictionaries; needs `KROKI_SERVER` |
| `just check-docs` | Build the site; fail on a warning or a missing image |
| `just build-site` | Build and assemble the site into `site/` |
| `just freeze-release <v>` | Copy the release files into `releases/<v>/` |
| `just release-check <v>` | Stop a release that must not deploy |
| `just smoke` | Check the live site |
| `just verify` | Compare induced slots, run the tests, build the site |

## Attribution

The ontologies come from
[shared-desktop-ontologies](https://sources.debian.org/src/shared-desktop-ontologies/0.11.0-1/)
as packaged by Debian, by the NEPOMUK Consortium, DFKI, Sebastian Trueg and the
other holders listed in [LICENSE](LICENSE).

## Licences

| Files | Terms |
|---|---|
| `src/semanticdesktop/schema/`, `sources/*.trig`, `sources/*.trig.in` | Upstream: BSD-style or CC BY-SA 3.0. Taken here under the BSD-style terms in `LICENSE`. |
| `sources/https___oscaf.sourceforge.net_*.html` | Saved from https://oscaf.sourceforge.net/. The pages state no licence; the Debian package states BSD-style or CC BY-SA 3.0. A copy is removed on request. |
| `sources/http___web.archive.org_*` | Saved from https://web.archive.org/ (OSCAF TMO page). The page states no licence; the Debian package states BSD-style or CC BY-SA 3.0. The copy is removed on request. |
| `sources/https___sources.debian.org_src_*` | Directory listings saved from https://sources.debian.org/src/ as provenance. The Debian package states BSD-style or CC BY-SA 3.0. A copy is removed on request. |

To ask for removal, open an issue on this repository.

The source file headers say "CC-BY or BSD". The upstream package's
`LICENSE.CC-BY` is Creative Commons Attribution-ShareAlike 3.0.
