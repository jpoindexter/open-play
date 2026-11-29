# rekordbox catalog refresh — 29 November 2026

**Current-version runtime parity remains unverified.** This package preserves the old-version evidence and Open Play feature IDs, inventories every requested product family, and makes the known gaps reviewable. It does not close any implementation or hardware acceptance.

The parent agent identified installed rekordbox **7.2.20.0354**, executable 303,580,240 bytes, SHA-256 `9ba711a0d928a9277fab82545172b24bf14d7ecb877f31eb4dcca54965c00e05`. The prior captured application was **7.2.19.0342**, SHA-256 `07dcecbaf304f777e435539c83c7dcc02e41de1eaf2e0a75e8a9852e4411a244`. The catalog author did not repeat the parent’s live identity inspection.

The new REA resource capture `ev_4b218a2f668aecb7c8e7bd7f74b5c2ed36d0777db3f9d5ec429370a545542a46` covers three NIBs, 75 nodes and nine edges, with 14 coverage records. Its incomplete/truncated result does not capture rekordbox’s main native interface. Separate tool receipts record Hopper’s completed saved analysis but timed-out query/unauthenticated cleanup, Ghidra’s two bounded timeouts without a feature inventory, and successful signed Craft Anything CLI built-in inspection. These do not establish feature behavior or parity.

## Read the artifacts

| File | Purpose |
|---|---|
| [baseline-crosswalk.json](baseline-crosswalk.json) | 119 feature rows: 110 canonical IDs plus nine existing backlog IDs, historical evidence/gaps, requirements, existing Trello topics, current unknowns |
| [family-coverage.json](family-coverage.json) | 38 product families, candidate feature owners, related prior capture IDs and explicit taxonomy gaps |
| [prior-route-catalog.json](prior-route-catalog.json) | All 97 old catalog routes with their original IDs and evidence status |
| [known-gaps.json](known-gaps.json) | 150 indexed gaps/proposals: 119 feature entries, 26 unvisited routes, two taxonomy gaps and three evidence boundaries |
| [input-manifest.json](input-manifest.json) | Hashes of the 16 source inputs actually reconciled |
| [existing-reference-topics.json](existing-reference-topics.json) | Additional REF-RB/UI-RB/UI-DS/LIB-RB topics from historical local readbacks |
| [GHIDRA_COVERAGE.md](GHIDRA_COVERAGE.md) | Verified tool provisioning/import and two bounded timeouts; no feature inventory returned |
| [CRAFT_COVERAGE.md](CRAFT_COVERAGE.md) | Signed official CLI built-in inspection, target identity and preservation evidence |
| [REA_HOPPER_COVERAGE.json](REA_HOPPER_COVERAGE.json) | Current REA helper-resource evidence, Hopper analysis/save observation and explicit query/cleanup limits |
| [SCHEMA.md](SCHEMA.md) | Evidence vocabulary and rules for adding new-version observations |
| [build_catalog.py](build_catalog.py) | Reproducible baseline generator; reads local files, writes only this directory |
| [STATIC_COVERAGE.md](STATIC_COVERAGE.md) | Current 7.2.20 shipped-resource scope and interpretation |
| [new-version-overlay.json](new-version-overlay.json) | 43 static discovery families, 324 verified short declaration locations and source hashes |
| [static-gap-additions.json](static-gap-additions.json) | Three additional candidate ownership gaps: Groove Circuit, Active Censor, sequencing |
| [UI_COVERAGE.md](UI_COVERAGE.md) | 23 current native surfaces, one unsuccessful menu attempt and three restoration files, with privacy and execution limits |
| [current-ui-overlay.json](current-ui-overlay.json) | 27 source-file hashes and 219 verified short control/section summaries; no preference values |

The 110 canonical groups, 522 requirements and 168 manual articles come from Open Play’s **Serato-based** register. They remain useful stable ownership IDs. They are not a rekordbox manual inventory or evidence that the named behavior exists in the installed rekordbox version. In particular, Serato Flip, Scratch Banks, Stem Slip and controller-specific semantics must not be silently equated to similarly named rekordbox features.

The old catalog has **58 captured surfaces, seven private captures, six menu inventories and 26 unvisited routes**. Its native screenshots establish visited surfaces and visible controls. Disabled menu entries were not executed. The later October 28 library/analysis reports add bounded surface evidence and specific missing/partial Open Play findings; these findings are retained as later historical overlays.

## Coverage and ownership

Every family below is indexed; indexing is not behavioral acceptance. Exact feature-ID arrays and related capture IDs are in `family-coverage.json`.

| Family | Existing ownership / explicit gap |
|---|---|
| Library, playlists, search, preparation | LIB-001–019 |
| Metadata and artwork | LIB-002/013/018/019 |
| Analysis queues and selective output | ANA-006/007 |
| Waveforms and library previews | ANA-001, STM-004 |
| BPM and ranges | ANA-002/007 |
| Beatgrid and dynamic timing | ANA-003 |
| Musical key | ANA-004 |
| Gain and loudness | ANA-005, MIX-005 |
| Phrase, vocal regions, recommendations | ANA-008/009/011 |
| Cue, hot/memory cue, automatic cue analysis | DEK-003/015/016, ANA-010 |
| Loop, jump, roll, slicer | DEK-004/005/017/020 |
| Tempo fader and pitch range | DEK-006 |
| Key lock, shift, sync | DEK-007/019 |
| Tempo/beat sync, master, phase, takeover | DEK-008/018 |
| Load, play, seek, doubles, end behavior | DEK-001/002/013/014 |
| Jog, scratch, nudge, slip, reverse | DEK-009/010 |
| Mixer, EQ, filters, cue, meters | MIX-001–006 |
| FX, routing, presets, timing | FX-001–004 |
| Stems | STM-001–005 |
| Sampler and banks | SMP-001–003, SCR-001; semantic equivalence open |
| Recording, taps, split/recovery | REC-001–003 |
| Audio devices, routes, clocks, stability | AUD-001–007 |
| Export, USB/device libraries | LIB-009, HW-009; successful export unobserved |
| Performance layouts, quantization | DEK-011/012, UI-001/007/008 |
| MIDI, HID, controller LEDs/displays | HW-001–005/010–012 |
| DVS | HW-007/008/013; visible preferences do not prove timecode |
| CDJ/media player / PRO DJ LINK | HW-006 candidate; device-browser surface is not hardware proof |
| Video | VID-001/002; extension settings are surface evidence |
| Lighting | No canonical owner established; extension settings captured, operating mode unvisited |
| Cloud library, backup, collaboration | SYS-003, LIB-017 candidates; private settings are not cloud execution |
| Mobile library and sync | No canonical owner or inspected mobile workflow established |
| Streaming providers | SYS-003/009; old external-source route unvisited |
| Ableton Link | LNK-001; no inspected rekordbox workflow in this index |
| Preferences, keyboard, help, display | UI-002/003/009/010 |
| Accessibility, scaling, reduced motion | UI-004/006; no whole-interface audit established |
| Persistence, updates, offline, provenance | SYS-001–010, UI-005, LIB-011 |
| EDIT, Mix Point Link, arrangement | FLP-001/DEK-021 candidate links only; distinct semantics require review |
| Optional identity/set/crate assistance | LIB-018, AI-001/002; user proposals, not extracted vendor claims |

## Known gaps and evidence limits

The October 17 Open Play audit classified 68 groups as `subset`, 21 as `simulation/backend-gap`, nine as `engineering-unverified`, seven as `physical-subset`, two as `subset+wip`, two as `observed-mismatch` and one as `reference-unresolved`. Those are dated documentary findings. Later product work may supersede them. No class is promoted to current full support by this catalog.

The October 28 overlays explicitly retain missing embedded-tag/artwork import, missing persisted custom DJ taxonomy, missing phrase/vocal/automatic-cue/recommendation parity, and partial Autoplay with missing automatic-transition parity. Key detection already had an estimator; it must not be recast as wholly missing. Acoustic identity and AI assistants remain proposals. These statements describe the inspected historical source, not an execution of Open Play 0.1.154.

All 119 current per-feature Open Play statuses are `unknown` in this baseline. A separate current native check can establish its actually exercised slice; it cannot promote 119 groups from one launch or a clean build. Audible quality, owner listening, physical master/cue routing, controllers, DVS, CDJ, cloud, mobile and provider acceptance need their own evidence.

`known-gaps.json` captures every gap in the indexed baseline, not every undiscovered product gap. Feature entries retain existing acceptance text and Trello identities. Unknown reference coverage is not labeled an implementation defect. Severity and release priority are deliberately not invented or changed.

## Update and verification

Run `python3 docs/research/rekordbox-2026-11-29/build_catalog.py` from the repository root to regenerate the baseline. Assertions executed successfully for 119 unique IDs, exact preservation of all 110 canonical IDs and all 522 requirement IDs, nonempty family ownership for each feature, and 97 historical routes. These checks validate the catalog’s structure and reconciliation; they do not run any DJ behavior.

The current shipped declarations are in `new-version-overlay.json`; saved current native surfaces are separately summarized in `current-ui-overlay.json`. The latter covers 23 distinct routes, one failed menu attempt and three restoration files, with no feature operation established. Add other REA/Hopper/Ghidra observations in clearly named overlays using `SCHEMA.md`; each generator owns its output. Link concrete evidence paths/IDs and the executable hash. Preserve the baseline and its dates. Do not overwrite canonical requirements, replace existing cards, close acceptance gaps, or treat asset/model filenames as exercised features.

The catalog author did not operate REA/native UI, load/play audio, change vendor state, build Open Play, write Trello, commit or push. Parent-owned native captures are summarized separately. Raw AX, screenshots, binaries, vendor assets, account values and audio were not copied into these tracked artifacts.

Applied principles: **dec-discovery-validation** story mapping keeps the complete journey visible without turning every feature into an immediate blocker. **dec-quality-testing** keeps visible surfaces, static declarations and real user behavior as distinct evidence. The gap-analysis skill’s implementation phase is outside this catalog-only assignment. The project core-reliability skill preserves mute, original media, controls/previews and listening/hardware gates.

Skills applied: use, gap-analysis, dec-discovery-validation, dec-quality-testing, open-play-core-reliability.
