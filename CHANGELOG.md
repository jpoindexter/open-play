# Open Play updates

Status reviewed **11 December 2026**. Public download: **0.1.152**. Latest delivered private Playback Test: **0.1.160**. [Readable release notes](https://open-play-help.vercel.app/updates/).

## Development after public 0.1.152

These changes are in source/private test builds, not the existing public installer. Each receipt records executed checks and their limits.

- **0.1.160:** center wrapped platter captions in the existing shared CSS owner. [Delivery](docs/prototype/DESKTOP_160_CORE_2026-11-30.json).
- **0.1.159:** preserve prior voices/rates and truthful relative state when a previously unengaged Sync master becomes the reference. [Repair](docs/prototype/CORE_SYNC_MEMBERSHIP_159_2026-11-30.json).
- **0.1.158:** overlapping temporary/hot-cue holds retain paused/running intent; MASTER changes invalidate obsolete pending Sync. [Repair](docs/prototype/CORE_OWNERSHIP_158_2026-11-30.json), [native Cue](docs/prototype/NATIVE_CUE_158_RESULT_2026-11-30.json), [native Sync](docs/prototype/NATIVE_SYNC_158_RESULT_2026-11-30.json).
- **0.1.157:** preserve intrinsic Compact deck-tool button widths. [Repair](docs/prototype/DECK_TOOLS_157_2026-11-30.json).
- **0.1.156:** external recorder-stop finalization and prepared-seek voice retention. [Repair](docs/prototype/CORE_SAFETY_156_2026-11-29.json), [native recorder scope](docs/prototype/NATIVE_RECORDING_156_2026-11-30.json).
- **0.1.155:** pending Double source ownership, failed Key Lock loop preparation, and Restore-versus-analysis guards. [Repair](docs/prototype/CORE_SAFETY_155_2026-11-29.json).
- **0.1.154:** pending Fader Start/Sync source-loss cancellation. [Delivery](docs/prototype/DESKTOP_154_CORE_2026-11-29.json).
- **0.1.153:** owned rapid Recording Start/Stop and cancellation of pending Play when a Fader Start channel returns to zero. [Delivery](docs/prototype/DESKTOP_153_CORE_2026-11-13.json).

Owner musical Sync, audible pops, waveform alignment and matched-volume acceptance remain open. Physical Hercules/independent headphone acceptance is deferred. Source, muted controlled/native checks, actual saved-file integrity and listening are distinct evidence.

## Public evaluation preview 0.1.152 — 13 November 2026

[Versioned Apple Silicon DMG](https://github.com/openplay-dj/open-play/releases/tag/v0.1.152-preview.1): Developer ID signed, notarized and stapled. Separate Preview profile; manual updates. [Distribution receipt](docs/delivery/MAC_PREVIEW_152_2026-11-13.json). This is not a stable live-performance release or complete device/OS/recovery certification.

## Community and documentation — 11 December 2026

Main is protected: PRs required, force pushes/deletion blocked, administrators included and review conversations resolved; zero required approvals and no required CI contexts. The public MIT source remains under `openplay-dj/open-play`. The organization/feedback setup is prepared in [draft PR #2](https://github.com/openplay-dj/open-play/pull/2), not applied. The manual's ten screenshots retain their explicit 0.1.89 interface reference; status and behavior notes are updated separately.
