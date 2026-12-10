# semantic-desktop

A private mirror of Semantic Desktop (NEPOMUK / OSCAF) ontologies, kept uncut as
the reference for task-model.

| Vocabulary | LinkML module | Source |
|---|---|---|
| NCO, contacts | `schema/nco.yaml` | `sources/v011_nco.trig.in` |
| PIMO, personal information model | `schema/pimo.yaml` | `sources/v011_pimo.trig.in` |
| TMO, task management | `schema/tmo.yaml` | `sources/v011_tmo.trig.in` |
| NCAL, calendar | none, sources only | `sources/v011_ncal.trig.in` |

The schema modules are adaptations: LinkML restatements of the upstream TriG.
Each module's header says what it leaves out or renames.

## Attribution

The ontologies come from
[shared-desktop-ontologies](https://sources.debian.org/src/shared-desktop-ontologies/0.11.0-1/)
as packaged by Debian, by the NEPOMUK Consortium, DFKI, Sebastian Trueg and the
other holders listed in [LICENSE](LICENSE). Their use here implies no
endorsement.

## Licences

| Files | Terms |
|---|---|
| `schema/`, `sources/*.trig`, `sources/*.trig.in`, `sources/*.ttl` | Upstream: BSD-style or CC BY-SA 3.0. Taken here under the BSD-style terms in `LICENSE`. |
| `sources/*oscaf.sourceforge.net*.html` and the Wayback copy | No licence statement in the pages. The [OSCAF project page](https://sourceforge.net/projects/oscaf/) declares "BSD License". |
| `sources/*_extract.txt` | Extracts of the vocabulary definitions. |
| `sources/https___sources.debian.org_src_*` | Debsources directory listings, saved as provenance. No licence claimed. |

The source file headers say "CC-BY or BSD". The upstream package's
`LICENSE.CC-BY` is in fact Creative Commons Attribution-ShareAlike 3.0.
