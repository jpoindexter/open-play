# Open Play monochrome deck-tools review — 29 October 2026

## Outcome and authority
Build a standalone, portable HTML design mockup from the approved graphite concept. Keep the full two-deck layout, colored waveforms and selective hardware-style status lights. Replace both crowded bottom deck tool strips with real buttons in horizontally scrollable rails, with fixed left/right paddles. Each deck scrolls independently. This is a design review artifact, not a production-app change.

## Constraint ledger
- Target: `index.html` in this folder; no build, network, account or backend required.
- Must: charcoal controls, colored waves, lit playing/off paused states, fixed paddles, full control inventory, keyboard access and review handoff.
- Must not: change application code, remove hidden controls, claim real audio or exact proprietary color curves, bundle vendor assets into product.
- Done evidence: browser clicks scroll both rails in both directions; edge paddles disable; keyboard can reach hidden buttons; play lights follow demo state; palette switch affects all waveform views; screenshot reviewed at desktop and narrower size; self-contained file loads from disk.

## Design reasoning
TRIZ (Altshuller), separation in space: keep deck height fixed and move secondary actions horizontally behind persistent paddles. Active-state summary stays visible when its button is off-screen. No auto-scrolling, wrapping, or gesture-only access. Performance transport, loop and hot cues stay stationary.

## Waveform evidence
Serato documents red = bass, green = mids, blue = treble:
https://support.serato.com/hc/en-us/articles/224969227-Track-Overview-Display
Rekordbox documents BLUE / RGB / 3Band choices:
https://cdn.rekordbox.com/files/20260409151936/rekordbox7.214_manual_EN.pdf
Existing native reference notes: ../REKORDBOX_WAVEFORM_REFERENCE_2026-10-28.md
Mockup data is synthetic and palette values are chosen for review; neither vendor's analysis/rendering algorithm has been recovered.

## Next chat
Open the HTML alongside this note. Evaluate rail discovery, button size, paddles, hidden-active-state feedback, waveform color and control consistency before proposing any production edit. Preserve existing Open Play tools and behavior. Private vendor contact sheet, extraction inventory and coverage notes live under `local-evidence/rekordbox-assets-2026-10-29/` separately.

## Current deliverables and verification
- Local mockup: http://127.0.0.1:18859/docs/design-system/monochrome-tools-2026-10-29/index.html
- Local contact sheet: http://127.0.0.1:18859/local-evidence/rekordbox-assets-2026-10-29/index.html
- Private sheet source: `local-evidence/rekordbox-assets-2026-10-29/` from the Open Play repository root.
- Extracted 2,633 loose image files (2,470 unique contents): 891 SVG, 1,588 PNG, 153 JPG, 1 ICNS. All 2,633 have thumbnails. 22 printable sheets; native original previews, format/group/background filters and search.
- REA performed read-only bundle and compiled-catalog inspection, producing 15 metadata records. Filesystem copying, sips and Pillow produced the loose-file gallery. This is not a claim that REA extracted every asset.
- `verification.json`: 26 UI checks executed at both 1536×1024 and 1280×900 directly from the file URL. Covers independent paddle movement, edge disabling, keyboard access, hidden-active summary, play/pause, master exclusivity, hold release, all-view palette switching, search, dialog focus and no horizontal overflow.
- Contact-sheet search for `cueBtn` exposes off/on/ring states; thumbnails and original SVG were decoded in the browser.
- Desktop design study, minimum layout width 980px. Smaller screens scroll horizontally. Nothing is stored between reloads. No real audio, source analysis, file operations, recording or production behavior is established.
- Only this review folder was added to tracked source. Vendor references stay under ignored local-evidence. No app source, dependencies or settings changed.

## Skills
Applied use, design (layout/spacing/color), design-html (standalone HTML structure), components-and-states, ideation-methods (TRIZ), dec-accessibility, dec-cognitive-load and dec-quality-testing. The Dify-specific frontend-testing workflow was inspected and excluded. Native CSS text layout keeps this single-file review artifact dependency-free; no skill onboarding, telemetry or project configuration changes were needed.

## Latest visual correction
The approved generated image is the visual authority for color, surface depth, button finish and waveform detail. The HTML was too flat. Active button lettering must illuminate without adding a dot. The default Approved image waveform mode uses the supplied artwork for visual fidelity; it is static, not decoded or live waveform evidence. Serato RGB and Rekordbox 3Band remain synthetic comparison views.

## Active task boundary — full vendor reference extraction
User correction: finish the full vendor asset contact sheet before further control styling. Existing extraction covers 2,633 loose Rekordbox image files only; compiled/runtime resources remain gaps and Serato has not yet been inspected. The control atlas was generated but has not been integrated. Re-entry after extraction: construct fixed-square knobs and real fader components from shared assets, no CSS patch stack; verify roundness and reference fidelity. Latest atlas: /Users/jasonpoindexter/.codex/generated_images/01a1879b-db3a-7370-90a5-91ed02f99397/exec-128a1176-bdc8-4e1b-82cd-5cc11c2fcc6b.png
