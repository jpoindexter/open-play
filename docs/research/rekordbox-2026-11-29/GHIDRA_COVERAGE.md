# Ghidra coverage — rekordbox 7.2.20.0354

**Ghidra feature coverage remains unresolved.** Both bounded REA CLI string searches timed out before returning an inventory. No feature match count or absence claim is inferred.

## Method and executed results

| Method | Observed result | Boundary |
|---|---|---|
| Official Ghidra 12.1.4 and Temurin 21.0.13+9 archives | Download SHA-256 checks matched official vendor release metadata; Java version executed | Isolated local tools only; no system Java or REA registration changes |
| Native Apple Silicon tools | `decompile` and `sleigh` built; ARM64 headers and hashes recorded | No target app launch |
| Immutable target preparation | Universal binary and extracted ARM64 slice hashes verified; container offset 167755776, slice size 135824464 bytes | x86_64 slice not inspected by this method |
| Ghidra import and analysis | Apple Silicon Mach-O loader; 282087 chained pointers fixed; 0 additional files imported; switch analysis reached | Import/progress do not establish completed analysis |
| REA feature-string query, 330000 ms startup budget | `provider_timeout`; CLI elapsed 335.41 seconds | No feature inventory returned |
| One retry, 900000 ms startup budget | `provider_timeout`; CLI elapsed 906.06 seconds | No further retry; feature match count remains unknown |

Both attempts used the preserved personal REA 6.8.0 launcher with per-process environment settings. The owned JVM's `-Xmx2G`, two parallel GC threads and two compiler threads were observed. Coverage settings were unchanged. No `decompile-all` or pseudocode export was requested; default Ghidra analysis can invoke the decompiler internally.

The last observed phase was decompiler switch analysis. One byte-read warning was retained privately. No `OutOfMemoryError` was confirmed; the timeout does not rule out a memory cause. External libraries were not imported. These observations establish neither runtime behavior nor any Open Play acceptance result.

## Exact input identity

- Updated universal binary SHA-256: `9ba711a0d928a9277fab82545172b24bf14d7ecb877f31eb4dcca54965c00e05`.
- Extracted ARM64 slice SHA-256: `27c0764ed4a465333bdc43bf212840c7447d585199265ba459eeed5296ddd37a`.
- Official archive and built native tool hashes are recorded in [tool-overlay.json](tool-overlay.json).

## Separate symbol observation

Apple `nm -gU` observed 9268 global defined symbol lines in the ARM64 slice. Twenty-three playlist-name lines identify Beatport integration symbols; they do not prove playlist runtime behavior. The apparent sampler (19), BPM (3) and quantization (1) lexical matches concern SampleRate, TagLib metadata and ICU decimal routines respectively and are excluded from DJ feature evidence. This is ordinary shell evidence, not a Ghidra inventory.

## Cleanup and retention

Both owned CLI/JVM pairs were absent after return. Both runtime directories and socket roots were absent, and the isolated runtime parent was empty. The original app binary, immutable copy, ARM64 slice and patched REA launcher still matched their recorded hashes. No Hopper, MCP registration, original media or profile cleanup was performed.

Only task-created verified archives and duplicate compiler outputs were removed: 779946261 logical bytes. One usable Ghidra/JDK installation and its native tools remain. Retained ignored area: approximately 1.60 GiB, including approximately 1.19 GiB of usable tools.

Raw proprietary outputs and exact local process/cleanup receipts remain under ignored `local-evidence/rekordbox-2026-11-29/ghidra/`. The machine-readable public receipt is [tool-overlay.json](tool-overlay.json); it contains methods, counts, hashes and limitations, not raw code.

Official sources: [Ghidra release](https://github.com/NationalSecurityAgency/ghidra/releases/tag/Ghidra_12.1.4_build), [Ghidra requirements](https://raw.githubusercontent.com/NationalSecurityAgency/ghidra/Ghidra_12.1.4_build/GhidraDocs/GettingStarted.md), [Temurin release](https://github.com/adoptium/temurin21-binaries/releases/tag/jdk-21.0.13%2B9), [archive verification](https://adoptium.net/installation/archives/).

Skills applied: use, reverse-engineer-anything, source-grounded, vd-report-the-gap.
