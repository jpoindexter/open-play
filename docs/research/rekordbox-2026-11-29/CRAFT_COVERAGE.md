# Craft Anything inspection — 29 November 2026

**Craft Anything produced a bounded Mach-O result and a feature-string search discrepancy.** The method was the official standalone **Craft Anything CLI 0.6.1**, using its built-in engine; the desktop GUI was not opened. The CLI exposes the same engine tools documented by the project. No rebuild, AI/provider call, audio, native interaction or external analysis engine was invoked. [Official CLI tool documentation](https://github.com/storytold/craft-anything/blob/v0.6.1/docs/tools.md).

## Provenance and preservation

- Downloaded the 27,891,145-byte official macOS universal CLI ZIP for release `v0.6.1`, commit `48a9c5a60ff83ff620f98661339be6281a7debc6`. Its SHA-256 `ddbae05f52a5526e149f656b0b44cf73a60ad9ec0a33d718f330bf231b988c2f` matches both GitHub’s release-asset digest and published `SHA256SUMS.txt`. [Official release](https://github.com/storytold/craft-anything/releases/tag/v0.6.1).
- Executed CLI SHA-256: `025da1b7ca4c7e63b0d845ffab744131cc3c92dbea799b1ddd23cee4033f0091`. Apple `codesign --verify --strict` passed: Developer ID Application **Learning Machines LLC**, team `DJ6XS33FX8`. The detached checksum signature was retained but not independently verified; no separate notarization assessment was run.
- Confirmed `CRAFT_ANYTHING_CONFIG_DIR` support in the pinned release source and used an isolated ignored directory. Per-call `--deep` allowed this file inspection without changing normal settings. No config file was created. [Pinned settings implementation](https://github.com/storytold/craft-anything/blob/v0.6.1/crates/engine/src/settings.rs).
- Normal config hashes, the 14 identified personal source/font patch hashes and the rekordbox executable hash remained unchanged. The dirty local Craft checkout at `572877eded9911e523a0d70ffc6207a1d4c31ba6` was not updated, reset or built. Existing REA configuration and Hopper/Ghidra runtimes were not used or changed by Craft.

## Actual result

Invoked **`apple_macho_show` once** against the original 303,580,240-byte rekordbox 7.2.20.0354 executable, selecting arm64, offset zero and an import/export page limit of three. The call returned exit zero in **1.112 seconds**. The target and Craft evidence subject share SHA-256 `9ba711a0d928a9277fab82545172b24bf14d7ecb877f31eb4dcca54965c00e05`.

Evidence ID: `ev_eb458f2a9c2892a2649b52d925211ad98bc2fbb5e5c6bba63e8ffbc47b3eb47f`.

| File-derived observation | Result |
|---|---|
| Universal architectures | x86_64 and arm64 |
| Selected arm64 extent | File offset 167,755,776; 135,824,464 bytes |
| Load commands / declared libraries | 75 / 54 |
| Run-path entries | Four entries; three unique paths |
| Imports / exports counted | 1,673 / 9,268 |
| Imports / exports returned | Three each; intentionally partial |
| File-declared minimum macOS / SDK | 12.0.0 / 13.3.0 |
| Selected dependency declarations | ONNX Runtime 1.18.0, TensorFlow C++ and TensorFlow framework |

The ONNX/TensorFlow dependency names independently complement the bundled-model catalog. They do **not** prove that a particular model is invoked, a named detection feature is enabled, or any algorithm is accurate. File-declared deployment metadata is not an OS compatibility test.

Craft marks the record `original-files`, confidence `observed`, with limitation `static_only`. Its import/export coverage is explicitly `partial`: examined three, total 9,268, next offset three. No additional Mach-O page was requested. This result does not establish rekordbox runtime behavior or Open Play support/parity.

## Bounded feature query

A separately authorized **`native_strings_find`** call searched the original executable for `Vocal Position Detection|CUE Analysis|Key Analysis|ACOUSTID`, regex mode, case insensitive, offset zero and limit eight. It returned exit zero in **22.089 seconds**, within the 30-second wall limit, with engine `builtin`. No Ghidra or Hopper provider was used.

The tool reported **zero matches** and coverage `complete` over zero matching strings. Its own `data_sections_only` limitation says absence is not proof. Existing catalog labels `Key Analysis`, `ACOUSTID ID` and `ACOUSTID FINGERPRINT` were independently re-read at their already indexed file offsets in the same executable. The zero-match result is therefore recorded as a **search/index coverage discrepancy**, with cause unestablished. It is not evidence that these labels or features are absent, or that an acoustic lookup service exists.

String-query evidence: `ev_dd1cd220cceae07d0393ab965b14571a2bd74297dd824ddd2ed4d89bbc547488`. No retry, thin-slice query, additional page or longer analysis followed. The target, normal profile and personal patches remained unchanged after both calls.

[CRAFT_COVERAGE.json](CRAFT_COVERAGE.json) contains both compact receipts. The 25,918-byte Mach-O result, 870-byte search result, acquisition/signature records and isolated evidence projects remain under ignored `local-evidence/rekordbox-2026-11-29/craft-anything/`. The verified 27,891,145-byte download ZIP duplicate was removed; the signed usable CLI, its licenses and every raw receipt remain. No proprietary code, models or raw target bytes were copied into the public report.

Skills applied: use, gap-analysis, dec-discovery-validation, dec-quality-testing, open-play-core-reliability.
