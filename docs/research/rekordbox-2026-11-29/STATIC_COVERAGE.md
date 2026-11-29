# rekordbox 7.2.20 shipped declaration coverage

**Static declarations do not establish runtime availability or Open Play support.** The executable SHA-256 is pinned to `9ba711a0d928a9277fab82545172b24bf14d7ecb877f31eb4dcca54965c00e05`. This supplement reads installed files; it does not launch or change rekordbox, execute its models, decode proprietary algorithms, or exercise audio.

[new-version-overlay.json](new-version-overlay.json) contains a separate observation for each family, match counts by source type, bounded short declarations and representative resource paths. Each cited declaration includes its file hash and byte offset; textual files also include a line number. Binary offsets are file offsets in the universal executable, not virtual addresses or function entry points.

The executed scan hashed **2,576 files**: 18 locale files, 16 model files, 36 pad files, 70 MIDI mappings, 2,432 skin resources and four named packs. It parsed 5,337 unique English source keys across 91,685 language occurrences, 1,113 pad-label occurrences and 13,517 MIDI action rows. The binary index retained 7,283 targeted string occurrences. Its search is capped at 128 occurrences per named term; these are bounded samples, not an exhaustive binary inventory.

All **43 discovery families** have at least one declaration candidate. This is keyword-index coverage, not 43 verified features. The final 324 selected declaration byte locations were checked against the installed files. Five candidate families lack an established canonical owner: lighting, mobile, Groove Circuit, Active Censor and sequencing. Lighting/mobile gaps already exist in the historical baseline; [static-gap-additions.json](static-gap-additions.json) records the three additional mapping gaps.

[build_static_overlay.py](build_static_overlay.py) regenerates the overlay and private evidence. The generator stops if the installed executable hash changes. It inventories and hashes files under `Resources/models`, `locale`, `skins`, `pad` and `MidiMappings`, plus four named sample/FX/lighting packs. It parses locale source keys, pad action labels and MIDI action names, then indexes product-related ASCII declarations in the main binary. No database contents, ZIP payloads, model weights, UTF-16 strings, all-functions listing or decompiled code are published.

## Interpret the declarations

- **Analysis:** beat-detection model directories and analysis labels are shipped. This does not identify the selected model, its loading conditions, its accuracy or high-precision behavior.
- **Key:** source-key labels can expose key controls or analysis options. They do not recover a key estimator or show its musical accuracy.
- **Phrase and vocal regions:** named labels expose declared concepts, separately from separated vocal audio. Neither confirms generated timestamps, editing behavior or available tiers.
- **Automatic cues:** `detect_cue_model` contains `samplecnn.onnx` and `cue_prediction_model_no_abs_position.onnx`. These filenames declare bundled cue-related artifacts. Learned personalization, model invocation, limits and cue protection remain unexecuted.
- **Artwork:** artwork, ID3 and associated error/source labels can be indexed. No actual tag extraction, cover download, database update or file write occurs in this scan.
- **Fingerprint identification:** `ACOUSTID ID` and `ACOUSTID FINGERPRINT` occur beside MusicBrainz and other metadata tag keys. Other fingerprint strings concern machine/licensing contexts. This supports static metadata vocabulary, not an acoustic lookup workflow. LIB-018 remains a user-requested proposal. The bounded neighborhood evidence is retained privately in `fingerprint-context.json`.
- **Library:** Collection, My Tag, Intelligent Playlist, Related Tracks, Track Suggestion and preparation labels are declaration evidence. A localized feature name does not establish its complete rules, current data, results, failure behavior or import/export semantics.
- **AI and descriptors:** `embed_model` contains `cnn_embedding`, `umap_embedder`, normalization models and named `model_genre` / `model_energy` files. This supports the existence of bundled artifacts, not automatic metadata enrichment, a generative assistant, a provider choice or model quality. AI-001/002 remain Open Play proposals.
- **Performance, audio, export and controllers:** layout, routing, buffer, device-library, pad and mapping declarations remain distinct from real audio, successful export or connected-device acceptance. Seventy MIDI CSV files are mapping resources, not seventy hardware tests.
- **Cloud and mobile:** shipped cloud/mobile/error labels may include historical or gated paths. No login, upload, sync, connection or source deletion was attempted. A shipped tier message is not verification of this account’s entitlement.
- **Video and lighting:** extension, pad, scene, fixture and FX declarations establish static product concepts. No renderer/output window, DMX device, fixture, tier or real-time performance was exercised.

The family index also preserves accessibility, Link, recovery, recording, sampler, DVS, CDJ, Stems, loops, transport, synchronization and settings. It adds explicit discovery buckets for fingerprint identification, audio descriptors, Groove Circuit, Active Censor and sequencing. Missing canonical ownership is reported in the overlay; it is not silently resolved by creating IDs or equating unlike vendor features.

## Evidence and verification limits

The raw inventory and filtered declarations live in ignored `local-evidence/rekordbox-2026-11-29/static/`. The tracked overlay contains short summarized labels and provenance, not copied resources or source code. Locale keys are read across all shipped `.lang` files, so repeated language occurrences are not counted as distinct product features. Resource matches and function/action names are also occurrence counts, not features or acceptance passes.

The executable hash, source-file hashes and selected byte locations are verified by the generator. Those checks establish that cited declarations exist in this installation. They do not establish that they are reachable, current rather than legacy, licensed, free, enabled, visible, connected, accurate or implemented in Open Play.

Use the original [baseline crosswalk](baseline-crosswalk.json) for canonical IDs and historical acceptance. The old Serato-based 110-feature register remains explicitly separate. Current REA/UI/Hopper/Ghidra observations belong alongside these static declarations with their own evidence class and tested scope.

Skills applied: use, gap-analysis, dec-discovery-validation, dec-quality-testing, open-play-core-reliability.
