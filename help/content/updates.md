## Which version is available?

| Channel | Version | Meaning |
|---|---|---|
| Public Mac evaluation preview | **0.1.152** | [Download the signed Apple Silicon prerelease](https://github.com/openplay-dj/open-play/releases/tag/v0.1.152-preview.1). Developer ID signed, notarized and stapled; manual updates. |
| Latest delivered private Playback Test | **0.1.160** | Contains the newer fixes below. This is a separate maintainer test build, not a new public installer. |
| Manual screenshots and interface reference | **0.1.89** | Ten existing screenshots illustrate the controls. They have not been recaptured as 0.1.160 screenshots. |

Status reviewed **11 December 2026**. The private candidate was delivered on **30 November 2026**; the public preview was published on **13 November 2026**. Your app's window title identifies the build you are using. The [source repository](https://github.com/openplay-dj/open-play) includes subsequent development work, while a downloaded installer stays on its packaged version.

## Changes after the public preview

These changes are included in development source and the private 0.1.160 candidate. **They are not a claim that the 0.1.152 download has been updated.** Existing controls, layouts and waveform previews are preserved.

| Private build | Change | Scope of recorded checks |
|---|---|---|
| 0.1.153 | Rapid Recording Start/Stop uses one owned capture. Returning a Fader Start channel to zero cancels a pending Play. | Focused source/browser checks and isolated muted native recording; saved-file and hardware breadth remain separate. |
| 0.1.154 | Losing the source of a pending Fader Start/Sync cancels the obsolete incoming start. | Controlled ownership checks and an isolated muted native path; physical disconnect and musical quality are separate. |
| 0.1.155 | Source replacement cancels an obsolete Instant Double. Failed Key Lock loop preparation retains the playing voice. Backup restore waits for analysis to finish before accepting a retry. | Focused software checks; not every native transition or recovery failure has been exercised. |
| 0.1.156 | Recording can finalize after an external recorder stop and expose an available capture. A failed prepared seek can retain the prior playing voice. | External-stop recovery was exercised in an isolated muted native window. A genuine encoder fault, partial-file integrity and native cold-seek quality remain open. |
| 0.1.157 | Compact deck-tool buttons retain their intrinsic width in the existing scroll rail. | Bounded layout checks; no complete viewport or physical-gesture certification. |
| 0.1.158 | Overlapping temporary Cue and hot-cue holds preserve paused/running intent. Changing MASTER revokes obsolete pending Smart Sync work. | Controlled checks and isolated muted native Cue/Sync paths; actual physical overlap and listening remain separate. |
| 0.1.159 | Selecting a previously unengaged master leaves unmatched earlier decks in truthful relative-tempo state, retaining their current voices/rates. | Focused regression and isolated muted native path; a Sync label or equal BPM is not musical acceptance. |
| 0.1.160 | Wrapped platter captions are centered in the shared platter rule. | Actual source-browser four-deck caption geometry and stopped native session restore; not an all-layout acceptance claim. |

For technical provenance, see the repository's [versioned delivery receipts](https://github.com/openplay-dj/open-play/tree/main/docs/prototype) and [current handoff](https://github.com/openplay-dj/open-play/blob/main/handoffs/current.md).

## What still needs acceptance

- Musical Sync tightness, audible pops/clicks, visual alignment and matched output volume on the current candidate.
- Broader native long-session performance, crash/quota/migration recovery and advanced DSP combinations.
- Hercules/controller behavior and independent headphone routing on suitable hardware.

Earlier accepted manual mixing, jog, EQ, temporary Cue and clean-stop sessions remain version-scoped evidence. They do not certify every newer combination. No new listening or controller session was run for this documentation update. See [known issues](/known-issues/) and the [first-mix guide](/first-mix/).

## Source, support and contributions

The canonical public repository is now [openplay-dj/open-play](https://github.com/openplay-dj/open-play), under MIT. Forks, pull requests, [bug reports](https://github.com/openplay-dj/open-play/issues/new/choose) and [private security reports](https://github.com/openplay-dj/open-play/security/advisories/new) are available.

The main branch now requires pull requests, blocks force pushes/deletion and applies the rules to administrators. Review conversations must be resolved. There are no required approvals or status checks configured; maintainers can merge their own reviewed PRs.

On **11 December 2026**, the original repository moved to **openplay-dj**, preserving repository identity, history, tags and download assets. The separate [community feedback space](https://github.com/openplay-dj/open-play-feedback/discussions) provides [Q&A](https://github.com/openplay-dj/open-play-feedback/discussions/categories/q-a) and [General](https://github.com/openplay-dj/open-play-feedback/discussions/categories/general). Bugs, focused feature requests and pull requests stay with the source repository. Old source links redirect; no new installer or audio acceptance is implied. Do not upload songs, full mixes, private library backups or credentials.
