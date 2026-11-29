# Catalog schema and evidence rules

Schema version: **1**. All dates and source identifiers belong to their actual observation. A newly generated document does not make historical evidence current.

## Feature crosswalk

`baseline-crosswalk.json.features[]` preserves:

- `feature_id`: original stable ID, never renumbered.
- `id_authority`: `canonical_registry_110` or `existing_trello_backlog_not_merged_into_registry`.
- `requirement_ids`: exact canonical requirement membership, no new acceptance invented.
- `manual_article_ids` / `manual_reference_product`: inherited Serato source assignments, explicitly separate from rekordbox evidence.
- `family_ids`: navigation/ownership relationships, not assertions of semantic equivalence.
- `rekordbox_reference`: evidence class, related historical surfaces, and current-version observation flag.
- `open_play_historical`: dated prior classification, positive evidence boundary, remaining gap and existing acceptance; not rerun.
- `later_historical_overlay`: October 28 missing/partial/proposal corrections for the named subcapability only.
- `open_play_current`: unknown until the actual current path is executed or explicitly inspected at an appropriately limited layer.
- `trello`: existing card identity and historical receipt; not a current board disposition.
- `full_parity_verified`: false throughout this baseline.

`related_family_capture_ids` can point to broad family settings or layout surfaces. It does not mean every feature in that family appears in that capture. A DVS settings page is not a demodulator test; an export command is not a successful export; a Stems asset is not separated audio.

## Separate reference from Open Play

Use these reference classes in a new overlay:

| Class | Required basis |
|---|---|
| `observed_reference` | Actual current UI/control/state captured with target identity; describe exactly what was observed |
| `static_declared` | Exact shipped string/resource/function with path/offset and provenance; no runtime promotion |
| `prior_capture` | Historical executable hash, date, capture ID and scope; not current-version proof |
| `documented` | Source/version/page or exact section; no runtime promotion |
| `unobserved` | Missing evidence; not evidence of absence |

Open Play dispositions are a separate axis:

| Status | Meaning |
|---|---|
| `supported` | Actual named current workflow executed successfully at its full declared acceptance scope |
| `partial` | A named real subset is supported and explicit acceptance gaps remain |
| `simulated` | Demonstrated fixture/state surface without the required real backend or hardware behavior |
| `missing` | Named implementation/subcapability absence established by inspected source/runtime evidence |
| `unknown` | Insufficient current evidence; includes stale or unrerun artifacts |
| `proposal` | Optional proposed capability, not an implementation or vendor-parity obligation |

Do not compress the mixed historical `simulation/backend-gap` class to “entire feature simulated.” Its positive boundary may contain working real subsets. Preserve both that boundary and its gap.

## New-version overlay record

Use `new-version-overlay.json` or another clearly named append-only artifact. Each record should include:

1. Stable observation ID, timestamp and exact executable identity/hash.
2. Product family and candidate existing feature/requirement IDs; leave uncertain mappings explicit.
3. Reference evidence class, evidence file/ID, precise source location or actual UI route.
4. Observed label/state/behavior, capture truncation and omissions, tier/hardware prerequisites where actually established.
5. Separate Open Play status, exact tested or inspected scope, current source/build identity and evidence path.
6. Existing Trello topic, gap text and closure evidence if any. Do not invent a new card when a topic exists.
7. `executed`, `code_path`, `assumed` or `reported_by_parent` provenance, plus what the result does not establish.

Current-version static declarations may enrich discovery and identify unindexed feature families. They do not erase any of the 26 prior unvisited routes or establish full runtime parity.

## Gap catalog

`known-gaps.json` uses new observation keys only (`RB20261129-*`); these do not replace canonical feature/requirement IDs. `historical_acceptance_gap`, `reference_coverage`, `taxonomy_mapping`, `evidence_boundary` and `optional_proposal` remain distinct. A missing mapping for mobile or lighting is not a proven absent Open Play implementation. No closure is inferred from catalog generation.

Machine-readable JSON may exceed 300 lines. The handmade generator and Markdown documents remain below 300 lines each. Re-running the generator updates only its named baseline outputs; keep new evidence overlays separate.
