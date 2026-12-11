![Horizontal beatgrid lanes with a shared white NOW line and per-deck Sync and MASTER controls](/assets/screenshots/workspace-two-decks.jpg "Read each lane at the white NOW line. This paused example shows the controls, not proof of audible or phase alignment.")

## Match tempo and phase

Beatmatching has two parts: **tempo** is how fast beats repeat; **phase** is where those beats land relative to the other song. Equal BPM can still sound like doubled or flamming kicks.

For manual matching, turn Sync OFF, adjust the incoming TEMPO and use brief jog nudges. If an offset stays constant, try phase correction. If it grows, inspect tempo and the beatgrid. Listen to a sustained section rather than judging from one transient.

## Keep the outgoing song as master

The song already playing is the reference for an incoming transition. Confirm the outgoing deck’s **MASTER** indicator, then press Sync on the **incoming** deck. The incoming song should match the outgoing song’s tempo; starting a second song must not be treated as permission to slow the outgoing master.

Explicit MASTER selection lets you choose the reference. Activating a previously unsynced master creates a new Smart Sync group: earlier members keep their current speed and leave Sync in relative-tempo state. Press Sync on a deck to join the new reference. If the reference looks wrong, pause the incoming song and check MASTER and Sync mode before trying again.

## Simple Sync

- A paused incoming deck matches tempo. It is not an armed beat-aligned launch.
- With both tracks playing, Sync attempts beat/transient alignment.
- A small manual jog correction can still be needed. Equal displayed numbers do not establish musical alignment.

## Smart Sync

Smart Sync uses the track’s beatgrid and can arm a paused incoming deck for aligned launch. **SYNC ARMED** means the next Play will align to a playing master. Moving a paused, forward deck’s play position keeps that launch armed. **BEAT SYNC** means grid phase is aligned; **TEMPO SYNC** keeps speed matched while allowing a phase offset after a playing seek or jog. Press Sync again to realign. Forward playback can follow tempo changes defined by Beat Warp Markers.

An inaccurate grid produces inaccurate musical alignment even when grid clocks agree. Correct the downbeat and tempo map in [Edit grid](/waveforms/#edit-a-beatgrid); do not compensate for a bad grid by repeatedly syncing.

When leaving Smart Sync, the first **OFF** may retain relative tempo. A second OFF returns to controller pitch. Read the status and explicitly reset pitch before a fresh manual beatmatch.

## Read the visual result

Compare nearby beat marks at the same white NOW line and the audible kicks. Bar numbers identify each song’s own structure; they do not need the same number. Bar-level alignment also does not establish matching phrases or musical keys.

For a constant small offset, nudge the incoming deck. For a growing offset, examine BPM, variable tempo and the grid over the affected section. Grid estimates may fit the beginning better than the end of a song.

## A pop or stall is a separate problem

Intermittent Sync pops and four-deck waveform stalls remain open. Clean later attempts do not erase an earlier failure. Note which deck was clicked, playing states, MASTER, mode, song positions and any concurrent load/analysis; preserve a master capture if available. Follow [Troubleshooting](/troubleshooting/#pops-clicks-or-stalls) instead of repeating clean attempts.

## MASTER changes in newer private builds

Private builds 0.1.158–0.1.159 revoke obsolete pending alignment when MASTER changes and avoid claiming beat-lock for earlier unmatched decks. **REL** means relative tempo, not confirmed beat alignment. Check the incoming deck's state after changing the reference. Source and muted native checks do not prove that the music is on beat; the current listening/visual/volume gate remains open. These fixes are newer than the public 0.1.152 installer. See [release notes](/updates/).
