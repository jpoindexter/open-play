# Current native UI surface coverage

**23 distinct surfaces were captured; no feature operation or parity acceptance is established.** This overlay summarizes parent-owned CUA accessibility trees saved on 29 November 2026 for the identified rekordbox 7.2.20.0354 installation. The catalog author inspected files and verified hashes/label locations without operating the application.

[current-ui-overlay.json](current-ui-overlay.json) records 27 saved files, 23 unique tree hashes, 23 captured routes, one unobserved menu attempt, three navigation/restoration files and 219 bounded control/section summaries. Each summary cites its exact one-based source line; each source file has a SHA-256. Raw trees remain in ignored `local-evidence/rekordbox-2026-11-29/ui/`.

| Captured route | Observed surface scope |
|---|---|
| Performance main interface | Layout/mode selectors; FX, sampler, mixer, recording and Mix Point Link visibility controls; Link; mixer/cue/faders; key/sync; hot cue, slip, quantize, Master Tempo, loops and recording controls |
| Preferences > Controller > Deck | Load/eject/needle/cue-call protection, Instant Doubles, Auto Cue, vinyl speed and touch/brake sections |
| Preferences > Analysis > Track Analysis | High-precision grid option; mode/range selector labels; BPM/grid, key, phrase and vocal output options; auto/cloud/Radar analysis; optional ID3 write and processing sections |
| Preferences > Analysis > CUE Analysis | Intelligent Cue Creation, set-cue-during-analysis, manual rule, hot/memory cue type and bar-alignment controls |
| Preferences > View > Display Type | Language, tooltips, library font/bold/spacing, selection centering, played-track coloring and deck information visibility |
| Preferences > Audio > Configuration | Device-selection section, driver, sample-rate/buffer labels, metronome and preview-volume controls |
| Preferences > Keyboard | Mapping edit/tree and visible category names, including sampler, mixer, recording, video, Mix Point Link and lighting |
| Preferences > Advanced > Database | iTunes import methods, grouping/label conversion, grid export, automatic relocation, external-drive and database sections |
| Preferences > Advanced > Browse | My Tag/comments, editable color-label section, playlist speed, track context menu, Tag List and library protection |
| Preferences > Advanced > Others | Tribe XR, XML auto-export, provider names and streaming-quality setting labels |
| Preferences > DVS | Enable control, control-signal/calibration/balance/noise sections, waveform, control-vinyl and needle-operation sections |
| Preferences > Extensions > STEMS | Enable control, stem-count mode, processing priority, performance layout, waveform and load-time mute/solo reset sections |
| Preferences > Extensions > Video | Enable control, output/quality, transition favorites and automatic transition settings |
| Preferences > Extensions > Lighting | Enable control, thumbnails, venue/macros, delay compensation, ambient mode and automatic start sections |
| Preferences > Controller > Mixer | Auto Gain, EQ/isolator, fader curves, output level and headroom sections |
| Preferences > Controller > Effect | Release FX, unit assignment, application to CFX, Merge FX and deck-stop option |
| Preferences > Controller > Sampler | Slot-count/overwrite protection, capture-file/bank controls, empty-slot capture, automatic panel and sequencer sections |
| Preferences > Controller > Recordings | File location, silence threshold, start/end triggers, file splitting, level optimization and automatic import options |
| Preferences > Controller > MIX POINT LINK | Enable control, mix-in/out, default points, automatic switching, time/grid display, sync and zoom sections |
| Preferences > Controller > Others | Quantization/snap across cue/loop/reverse/sequencer, Link start-stop and subscreen options |
| Preferences > View > Layout | Browser-source visibility, mobile/cloud controls, cue-analysis playlist, playlist search/palette, preview cue markers, sync and phrase/vocal display |
| Preferences > View > Color | Appearance, waveform/cue/pad-FX colors and named-effect color sections |
| Preferences > Audio > Input/Output | Mixer mode, input channels, setting utility, recording input and deck input-channel selectors |

`analysis-mode-menu.ax.txt` is **byte-identical** to `analysis.ax.txt`. It is classified `attempted_menu_not_observed`. No open menu or list of mode choices was captured. The mode label and closed selector cannot establish Normal/Dynamic/Auto availability, prerequisites or operation.

`controller-root.ax.txt` and `controller-deck-restored.ax.txt` hash-match Controller > Deck. `controller-restored.ax.txt` matches Controller > Others. All three are recorded as navigation/restoration evidence, not new routes. The parent reported returning to Controller > Deck and leaving Preferences open; successful Preferences closure is not claimed.

## What these trees establish

They establish that named sections and controls were exposed by accessibility in the saved native states. The analysis tree includes independent key, phrase and vocal output options. The CUE tree includes an Intelligent Cue Creation section. The main tree includes key/sync/mixer/loop/recording controls. These are current surface observations, separate from the shipped-resource declarations and the older catalog.

The overlay does not publish checkbox/radio selections, dropdown selections, numeric preferences, audio device names, editable folder paths, account/plan state or raw tree lines. Generic option labels such as Hot Cue and Memory Cue identify available controls without reporting which option the owner selected. The route itself identifies the captured settings section.

The parent identified the capture target as executable SHA-256 `9ba711a0d928a9277fab82545172b24bf14d7ecb877f31eb4dcca54965c00e05`. AX text names the app/window but does not independently authenticate a PID or executable hash. These are saved CUA observations, not authenticated REA evidence records. No control geometry or complete screenshot coverage is inferred.

## What remains open

- Settings were surfaced, not exercised as feature behavior: no key/BPM/phrase/vocal detection, automatic cue creation or algorithm accuracy was evaluated here.
- No mode-menu choices, license tiers, hardware prerequisites, enabled status or entitlement are inferred from the saved controls.
- No cloud/provider request, library mutation, tag write, export, recording, playback, hardware operation or Open Play behavior is established by this overlay.
- Custom controls and below-fold contents may be absent from AX. Keyboard categories do not establish keyboard accessibility or working shortcuts. Font controls do not establish accessibility conformance.
- Main-interface panel buttons do not establish each panel’s expanded contents. A mode selector does not establish successful Export/Edit workflows.
- No application-framework classification follows from the trees. The previous “Qt” wording was unsupported and has been removed from the catalog’s authored summaries.

The 119 feature IDs and all 522 canonical requirements remain unchanged. Current surfaces do not close the historical acceptance gaps or promote every mapped feature to supported. The failed menu attempt remains visible in the evidence ledger.

## Reproduce the catalog check

Run `python3 docs/research/rekordbox-2026-11-29/build_ui_overlay.py` from the repository root. It reads only the 27 saved files, hashes each, locates every short label anchor on its reported source line, verifies the duplicate menu-attempt tree, records restoration hashes, and writes `current-ui-overlay.json`. The route definitions are split into `build_ui_overlay.py` and `ui_additional_routes.py` to keep each handmade file focused. That path executed successfully for all 219 summaries. It does not invoke CUA or change application state.

The public-artifact review found no owner home paths, base64 payloads, vendor resource contents, model weights, disassembly, decompiled code or bulk raw AX in the JSON files. The static overlay contains bounded labels/action names and resource metadata; raw locale inventories, filtered binary context and assets remain private. All reference behavior, static declarations, historical Open Play findings and current unknowns retain separate scopes.

Skills applied: use, gap-analysis, dec-discovery-validation, dec-quality-testing, open-play-core-reliability.
