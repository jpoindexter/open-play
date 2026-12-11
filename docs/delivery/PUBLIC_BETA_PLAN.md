# Public preview delivered; working-beta gates remain

**13November2026:** [Open Play Preview0.1.152](https://github.com/openplay-dj/open-play/releases/tag/v0.1.152-preview.1) is the first public Apple Silicon Mac evaluation prerelease. Owner explicitly requested installer publication. Developer ID signatures, accepted notarization, stapled DMG, exact artifact trust and native fresh-profile import/restart are recorded in [the distribution receipt](MAC_PREVIEW_152_2026-11-13.json). Original source is public MIT; contributions and the illustrated manual are available.

All controls, layouts and library waveform previews remain. The preview uses its own profile; private160and recovery remain separate. No engine/DSP/UI feature rewrite was needed for distribution. No personal music or model weights are bundled; installed Electron/Chromium and source notices are retained. GitHub topics/About, a versioned prerelease tag and linked help make the project discoverable.

## Current source, private candidate and support —11December2026

The latest delivered private candidate is **0.1.160**, with post152recording/transport ownership, Cue/MASTER and Compact-control refinements. It remains separate from the public152download. The [update history](../../CHANGELOG.md) and [delivery receipt](../prototype/DESKTOP_160_CORE_2026-11-30.json) state exact scope. The source remains public MIT at `openplay-dj/open-play`; the organization/community move is pending in draft PR2. Main now requires PRs, blocks force pushes/deletion and enforces admins; solo-maintainer approvals remain0.

Public help now includes22articles, current public152/private160status, a searchable update history and the retained89screenshot reference; see [the11Decemberpublication receipt](HELP_SITE_2026-12-11.json). This documentation pass adds no listening, hardware or new installer acceptance.

## Next core work

1. Owner listening: one current Sync/pop/visual and matched-reference-volume segment. Reuse prior accepted manual/jog/EQ/Cue/stop checks; preserve one concrete failure instead of rerunning clean matrices.
2. Fix any reproduced core reliability/data-safety issue with one narrow regression and real changed-path check. Keep controls/previews and modular boundaries.
3. Gather early preview feedback. Broader clean-machine, OS, crash/update/recovery acceptance remains explicit, not inferred from this Mac's new profile.
4. Hercules/headphone/controller acceptance is later at the owner's request. Automatic updater, full vendor parity, AI features and200-card completion are not preview prerequisites.

The prerelease is not a stable/live-performance product or full-core acceptance. Do not mark broad cards complete from a successful Apple scan or installer launch. No new timing promise is derived from publication alone.

## Historical plan and forecast (superseded where current receipt differs)

> Source/community milestone delivered 13 November 2026: public MIT repository, README and contribution workflow. The working public desktop beta remains the goal; core listening and final binary gates are still open. [Source delivery](OPEN_SOURCE_2026-11-13.json).

# Public beta delivery target — 4 November2026

Ship a useful Mac local-audio beta once the named release gates pass. All existing controls, six layouts and library waveform previews stay; full competitor parity, extra AI features, hardware certification and the entire Trello backlog are not prerequisites. No public desktop binary publication is approved by this plan.

Current running/default private candidate is **0.1.151 / source f0ebf35**. Native Help now opens the illustrated manual and search + Enter reaches results; local shortcuts and diagnostics remain. Exact archive inspection passed 5/5; saved main positions/gains/core controls/library previews recover stopped and muted. Prior 150 Repeat source/native evidence is reused without another audio run. Owner musical alignment/pop/volume acceptance and public install/trust/license/notices remain open; Hercules deferred. [Delivery and limits](../prototype/HELP_MANUAL_151_2026-11-11.json).

## Conditional time range

- **Best small private beta:**1–2working days after a clean focused owner listening check, assuming no new blocker and a usable tester-install path.
- **Planning target for limited public beta:**3–5working days after that check, provided the signing identity/credentials, license decision and clean-install test environment are available.
- **Risk range:**1–2weeks or longer if a new audio/data defect, public trust failure or external credential/test-machine dependency blocks progress.

These are estimates, not release promises. Time waiting for the owner or external prerequisites is additional. Re-estimate immediately after the next home listening session; do not add feature sweeps or repeat clean test matrices to fill the wait.

## Actual critical path

1. **Core listening:** one paused-incoming Sync, one playing-incoming Sync, a modest four-deck load while mixing, and a fair same-track/section/output/OS-volume comparison with Serato. Save any actual pop/stall once. Reuse accepted ordinary manual tempo/jog/EQ/Cue/stop where unchanged. Controller/headphone routing can stay deferred.
2. **Data/install:** clean normal-app install/first import/restart, backup/restore/failure and update/recovery on the supported target. Existing upgrade and isolated-check evidence does not establish a fresh download/install.
3. **Public artifact:** current146strict signature verification passes, but it is ad-hoc, Gatekeeper rejects it and no stapled ticket validates. Authorized Developer ID/notarization setup and final artifact checks remain open. Two valid identities/tool availability do not prove usable credentials or approval to use one. MIT source publication is complete; retain third-party notices and execute their inclusion in the final binary. [Current preflight](../prototype/BETA_DISTRIBUTION_146_2026-11-04.json).
4. **Support/publication:** in-app manual/search is observed in 151. The source is now public under MIT, so Issues and contribution entrypoints are reachable; filing reports requires GitHub login. Refresh exact desktop artifact/install instructions and the explicitly older guide baseline. Owner approves the concrete desktop binary release before upload/publication.

[BETA-REL-01](https://trello.com/c/B1zPZ6e3) is the bounded release checklist. Keep software implementation and owner/external acceptance separate in Trello. CORE-LIVE-01 owns listening; SYS-004's limited-beta subset owns distribution/install; SYS-006 owns license/provenance. Do not close these broad cards from the read-only preflight or require their advanced parity tails before beta.

## Now

1. Keep header/Settings navigation readable and all core controls reachable in Compact/two/four decks, using the existing Astryx/token system. Fix concrete access/overlap problems; preserve six layouts, custom DJ controls and waveform previews. Repository-wide style consolidation remains tracked on UI-DS-01 and can follow the beta unless it blocks core use. UI-TOOL-01 / UI-SET-01 criteria remain.
2. Resolve reproduced core playback, Sync/pop, four-deck stall or save/recovery failures that prevent a practical session. Keep unreproduced intermittent reports open with their exact evidence; do not repeatedly run clean matrices or claim zero pops from source checks. CORE-FIX-01 / CORE-FIX-07 / SYS-002.
3. Prepare one immutable beta candidate with a current-source package receipt, actual native startup and a bounded practical mixing/stop check. Reuse prior accepted behavior where the implementation is unchanged.

## Next: release gates

- Core: import/load two real songs; independent tempo/jog, Sync preserving the outgoing master, EQ/filter, cue/latch, crossfade and clean stop. Existing 0.1.53 human acceptance is scoped evidence, not acceptance of future changes.
- Data: saved library/previews and metadata survive restart; backup/restore and failure messages protect existing state. Protected upgrades through90 restored the two loaded tracks and positions. Clean-machine/restart breadth and native failed-save/retry remain unexecuted; earlier recovery evidence retains its original scope.
- UI: readable header/Settings navigation, all core controls reachable in Compact and four decks, no missing library previews. Continue authored-style migration without hiding legacy literals behind meaningless variables; full consolidation is not an automatic prerequisite for the limited beta when core navigation/access is usable.
- Distribution: inspect the exact package, document supported macOS/architecture, installation/update/uninstall and backup/recovery. Check signing/notarization/distribution trust for the actual beta artifact; no public hosting/upload until the concrete release is ready for owner approval.
- Support: short first-mix guide, keyboard/core controls, limitations, known issues and a reproducible bug-report route. DOC-001's full searchable manual/site may follow the usable beta guide.
- Scope: hardware-dependent Hercules/headphone/master verification is deferred. Do not advertise unverified physical routing, simulated providers or complete competitor parity.

## Later

Full parity, additional hardware certification, advanced DSP and polish not needed for reliable core mixing. Existing Trello criteria/history remain; this release scope does not silently close them.

## Done and re-entry

A public beta is done only when its named artifact is installable, core/data safety gates are observed, limitations/support material are available and the owner authorizes publication. Current151is a private running candidate, not a public release. Software startup/paused recovery is covered; confirm current state before the owner’s single controller/listening session. Retain the next actual pop/stall rather than repeat clean cases. Remaining UI migration, native failed-save/playing/held controls, listening/hardware and distribution gates stay open.


## Historical27–30October forecast and checkpoint


Ship a useful Mac local-audio DJ beta as soon as its release gates are satisfied. Full Serato/rekordbox/Traktor parity and the entire Trello backlog are not launch prerequisites. No public release has been published or approved by this document.

Current private checkpoint: **0.1.124**, source1306423. Grid/Simple and Roll-release ownership repairs have focused source regressions; package5/5/seal and paused recovery observed. Native123Flip attempt did not reach the changed callback and stays pending. Relevant changed native/listening gates, broader Sync/stalls, data/install and public distribution remain open. Goal active, audio muted. [Delivery and limits](../prototype/CORE_GRID_ROLL_RELEASE_124_NATIVE_2026-10-30.json). No public-beta completion claim.

## Conditional planning estimate — 28 October 2026

For a limited public Mac local-audio beta, the accelerated target is **3–5 working days**, with **5–10 working days** still the safer planning budget once native access and a focused owner session are available. Best case3–4working days if current mixing is clean and distribution/signing setup is ready; allow2–3weeks if a fresh audio defect or distribution prerequisite blocks release. A small private tester build can precede public distribution in approximately2–3working days under the same clean-session assumption. These are forecasts, not a release commitment; signing/notarization setup and clean-machine acceptance are not yet verified.

The remaining time includes the current candidate's relevant listening/held interaction, fresh-install/restart/data safety, targeted repairs from actual failures, readable core navigation, a short first-mix/known-issues/support guide, and the actual distribution/trust path. Stop adding optional features/layout refinement to this beta cut. Re-estimate after the next practical owner session; preserve full release approval and every gate below.
