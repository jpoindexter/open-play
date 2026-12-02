# Open Play public community migration

Target organization: **openplay-dj**, selected by Jason on 2 December 2026. This is a prepared migration, not a completed transfer.

## Current verified state

- Source `jpoindexter/open-play` is already public and MIT licensed; forks, Issues and private vulnerability reporting are enabled.
- The account owns `THEFT-DEV` and `brutal-sh`; no Open Play organization exists in its memberships.
- Brutal separates source bugs/PRs from questions/general feedback in its feedback repository. Open Play will follow that routing.
- Source labels now include `needs triage` and audio, Sync, waveform, library and controller areas.
- Main remains on the existing delivered source. This draft changes support/navigation only, never playback, controls, waveform rendering, telemetry or release acceptance.

## Required browser step

Sign in at https://github.com/organizations/plan and create the **Free** organization `openplay-dj`. Keep Jason as owner; use his intended contact/billing details. Complete any GitHub verification or agreement in the browser. Do not select a paid plan or add other members.

## Apply after organization creation

1. Verify the signed-in CLI account is `jpoindexter` and its `openplay-dj` membership is active/admin. Do not transfer to an unverified destination.
2. Re-read the original repository ID **1422019543**, branches, tags, release assets, labels and permissions against the ignored pre-transfer snapshot. Transfer the repository using GitHub's transfer action; do not make an empty replacement or fork. Verify the same ID under `openplay-dj/open-play`, with unchanged branch/tag SHAs and release asset digests.
3. Create public `openplay-dj/open-play-feedback` from `feedback/`, with Issues and Discussions enabled, wiki disabled and `main` as default. Confirm the actual Q&A and General category slugs before publishing their links. Enable private security reporting on the canonical source repository; feedback routes suspected defects there.
4. Create public `openplay-dj/.github` from `organization/` for the organization profile. Set the org display name, description and help URL. Preserve owner-only membership; do not grant new app or team access automatically.
5. Update Open Play's shared local origin to the new canonical repository. Read back redirected old links, anonymous source access, templates, contribution links, releases and private vulnerability-reporting status. Preserve existing source/release IDs, tags and assets.
6. Fast-forward the reviewed draft into main only when all destinations exist. Push and verify branch SHAs. Deploy the reviewed static help output to the existing Vercel project; do not move Vercel ownership or upload the app/repository/profile.
7. Read back the live source bug form, feature form, feedback Q&A/General, organization profile, support links and help pages. Update Trello with actual/pending scope and the delivery receipt. Remove only disposable staging files after review; keep the small migration snapshot until verification completes.

## Preservation and scope

Do not move Brutal or THEFT repositories, publish private Trello history, import music/profiles/recordings, add telemetry, change app permissions, rebuild desktop binaries or claim core DJ/listening acceptance. Keep the existing public 0.1.152 preview and private 0.1.160 candidate separate. Historical evidence links may keep the old owner URL because GitHub redirects transferred repository links; active navigation uses the new canonical owner.

The `feedback/` and `organization/` files are reviewable source assets for the two small community repositories. They contain no runtime code, tokens, private diagnostic data or personal music.
