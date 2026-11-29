"""Summarize saved parent-owned AX trees; no native input or selected values published."""
import hashlib
import json
from pathlib import Path
from ui_additional_routes import EXTRA_ROUTES

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
SOURCE = ROOT / 'local-evidence/rekordbox-2026-11-29/ui'
VERSION = '7.2.20.0354'
EXE_SHA = '9ba711a0d928a9277fab82545172b24bf14d7ecb877f31eb4dcca54965c00e05'

# source line, exact short label anchor, public summary, candidate family/feature IDs
ROUTES = {
    'performance-main': ('Performance main interface', [
        (7, 'Change layout', 'Layout selector', ['performance'], ['UI-001', 'UI-007']),
        (9, 'Show/Hide FX panel', 'FX panel visibility control', ['fx'], ['FX-001']),
        (10, 'Show/Hide MIX POINT LINK panel', 'Mix Point Link panel visibility control', ['edit-mixpoint'], []),
        (11, 'Show/Hide Sampler panel', 'Sampler panel visibility control', ['sampler'], ['SMP-001']),
        (12, 'Show/Hide Mixer panel', 'Mixer panel visibility control', ['mixer'], ['UI-001']),
        (13, 'Show/Hide Rec panel', 'Recording panel visibility control', ['recording'], ['REC-001']),
        (15, 'Change EXPORT/PERFORMANCE/EDIT mode', 'Export/performance/edit mode selector', ['performance', 'export', 'edit-mixpoint'], ['UI-007', 'LIB-009']),
        (26, 'Enable/disable Ableton Link', 'Ableton Link control', ['link'], ['LNK-001']),
        (38, 'Trim knob', 'Channel trim control', ['mixer', 'gain'], ['MIX-001']),
        (40, 'Auto Gain Switch', 'Trim/Auto Gain selector', ['gain'], ['ANA-005']),
        (42, 'EQ/ISO (High)', 'Channel EQ/isolator controls', ['mixer'], ['MIX-003']),
        (54, 'Cue (CH1-4)', 'Channel headphone cue control', ['mixer'], ['MIX-004']),
        (74, 'Channel Fader', 'Channel fader control', ['mixer'], ['MIX-001']),
        (78, 'CROSSFADER Assign', 'Crossfader channel assignment', ['mixer'], ['MIX-002']),
        (86, 'CROSSFADER', 'Crossfader control', ['mixer'], ['MIX-002']),
        (96, 'Headphones MIX', 'Headphone cue/master mix control', ['mixer'], ['MIX-004']),
        (98, 'Headphones Level', 'Headphone level control', ['mixer'], ['MIX-004']),
        (106, 'Key:', 'Track key display', ['key'], ['ANA-004']),
        (112, 'Beat/BPM sync', 'Beat/BPM sync multiplier control', ['sync'], ['DEK-008']),
        (114, 'KEY SYNC', 'Key Sync control', ['keylock'], ['DEK-019']),
        (123, 'Key Variation', 'Key variation control', ['keylock'], ['DEK-007']),
        (125, 'Sync Master', 'Sync master control', ['sync'], ['DEK-008']),
        (155, 'BPM/Grid adjustment', 'BPM/grid and Auto Gain panel control', ['beatgrid', 'gain'], ['ANA-003', 'ANA-005']),
        (189, 'HOT CUE', 'Hot Cue pad mode control', ['cues'], ['DEK-003']),
        (196, 'ABSOLUTE / RELATIVE / INTERNAL', 'DVS operating-mode selector', ['dvs'], ['HW-008']),
        (197, 'SLIP', 'Slip control', ['jog-slip'], ['DEK-010']),
        (199, 'button Cue', 'Cue control', ['cues'], ['DEK-003', 'DEK-015']),
        (204, 'Quantize', 'Quantize control', ['performance'], ['DEK-012']),
        (207, 'Play/Pause', 'Transport play/pause control', ['transport'], ['DEK-002']),
        (209, 'Master Tempo', 'Master Tempo control', ['keylock'], ['DEK-007']),
        (260, 'Auto Beat Loop', 'Auto beat-loop control', ['loops-jump'], ['DEK-004']),
        (262, 'Halve the loop', 'Loop length halving control', ['loops-jump'], ['DEK-004']),
        (263, 'Double the loop', 'Loop length doubling control', ['loops-jump'], ['DEK-004']),
        (265, 'Switch Auto Beat Loop and Manual Loop', 'Auto/manual loop selector', ['loops-jump'], ['DEK-004']),
        (272, 'Start/Stop recording', 'Recording transport control', ['recording'], ['REC-001']),
        (273, 'Recording source', 'Recording-source selector', ['recording'], ['REC-003']),
        (275, 'Recording Level', 'Recording-level control', ['recording'], ['REC-001']),
        (281, 'Split Screen', 'Independent browser-window control', ['performance'], ['UI-007']),
    ]),
    'controller-deck': ('Preferences > Controller > Deck', [
        (22, 'Eject/Load Lock', 'Load/eject protection setting', ['transport'], ['DEK-001']),
        (25, 'Needle Lock', 'Needle-seek protection setting', ['transport'], ['DEK-002']),
        (28, 'Memory Cue Call Lock', 'Memory-cue call protection setting', ['cues'], ['DEK-003']),
        (32, 'Playback starts at Memory/Hot Cue', 'Load-at-cue setting', ['cues', 'transport'], ['DEK-001', 'DEK-003']),
        (33, 'Instant Doubles', 'Instant Doubles setting', ['transport'], ['DEK-013']),
        (36, 'Auto Cue Level', 'Auto Cue threshold control', ['cues'], ['DEK-015']),
        (46, 'Vinyl Speed Adjust', 'Vinyl speed adjustment section', ['jog-slip'], ['DEK-009']),
        (47, 'Touch/Brake', 'Touch/brake section', ['jog-slip'], ['DEK-009']),
    ]),
    'analysis': ('Preferences > Analysis > Track Analysis', [
        (18, 'Use high precision BeatGrid analysis', 'High-precision beatgrid option', ['analysis', 'beatgrid'], ['ANA-002', 'ANA-003']),
        (20, 'Track Analysis Mode', 'Track analysis-mode section', ['analysis'], ['ANA-007']),
        (22, 'Analysis Mode', 'Analysis-mode selector label; choices not enumerated', ['analysis'], ['ANA-007']),
        (24, 'BPM Range', 'BPM-range selector label; range values withheld', ['bpm'], ['ANA-007']),
        (28, 'BPM / Grid', 'BPM/grid analysis output option', ['bpm', 'beatgrid'], ['ANA-002', 'ANA-003']),
        (29, 'KEY', 'Musical-key analysis output option', ['key'], ['ANA-004']),
        (30, 'Phrase', 'Phrase-analysis output option', ['phrase-vocal'], ['ANA-008']),
        (31, 'Vocal', 'Vocal-region analysis output option', ['phrase-vocal'], ['ANA-009']),
        (32, 'Auto Analysis', 'Automatic analysis section', ['analysis'], ['ANA-007']),
        (35, 'Cloud Analysis', 'Cloud analysis section', ['cloud'], []),
        (39, 'Radar Analysis', 'Radar analysis section', ['phrase-vocal'], ['ANA-011']),
        (42, 'Write the value to the ID3 tag', 'Optional key-to-ID3 write control', ['key', 'metadata-artwork'], ['ANA-004', 'LIB-002']),
        (43, 'Analysis Process', 'Analysis-processing section', ['analysis'], ['ANA-006']),
    ]),
    'analysis-cue': ('Preferences > Analysis > CUE Analysis', [
        (17, 'Intelligent Cue Creation', 'Intelligent Cue Creation section', ['cues'], ['ANA-010']),
        (18, 'Set CUE during analysis', 'Set-cue-during-analysis option', ['cues'], ['ANA-010']),
        (22, 'Manual', 'Manual cue-rule option', ['cues'], ['ANA-010']),
        (23, 'CUE Type', 'Cue-type section', ['cues'], ['ANA-010']),
        (24, 'HOT CUE', 'Hot Cue type option', ['cues'], ['ANA-010']),
        (25, 'MEMORY CUE', 'Memory Cue type option', ['cues'], ['ANA-010']),
        (26, 'CUE Setting', 'Cue-setting section', ['cues'], ['ANA-010']),
        (27, 'Set to 1.1Bars', 'Bar-alignment option', ['cues'], ['ANA-010']),
    ]),
    'view': ('Preferences > View > Display Type', [
        (18, 'Language', 'Language selector label', ['settings'], ['UI-003']),
        (21, 'Show Tooltips', 'Tooltip display option', ['settings'], ['UI-009']),
        (23, 'Font Size', 'Library font-size control', ['accessibility'], ['UI-006']),
        (27, 'Bold', 'Library bold-text option', ['accessibility'], ['UI-006']),
        (28, 'Line Space', 'Library line-spacing control', ['accessibility'], ['UI-006']),
        (32, 'Show the selected track to the center', 'Selected-track centering option', ['library'], ['LIB-003']),
        (33, 'Coloring of played tracks', 'Played-track coloring section', ['library'], ['LIB-008']),
        (35, 'RESET', 'Played-track coloring reset control', ['library'], ['LIB-008']),
        (37, 'Hide Title, Artist, and Artwork', 'Deck track-information visibility option', ['metadata-artwork'], ['UI-003']),
    ]),
    'audio': ('Preferences > Audio > Configuration', [
        (17, 'text (settable) Audio', 'Audio-device selection section', ['audio'], ['AUD-001']),
        (19, 'button Driver', 'Driver control', ['audio'], ['AUD-001']),
        (20, 'Sample Rate', 'Sample-rate selector label', ['audio'], ['AUD-002']),
        (22, 'Buffer size', 'Buffer-size control label', ['audio'], ['AUD-002']),
        (25, 'Metronome', 'Metronome section', ['audio'], []),
        (33, 'Preview Volume', 'Preview-volume control', ['audio'], ['AUD-001']),
    ]),
    'keyboard': ('Preferences > Keyboard', [
        (16, 'button Edit', 'Keyboard mapping edit control', ['settings'], ['UI-002']),
        (17, 'Key Mappings', 'Keyboard mapping tree', ['settings'], ['UI-002']),
        (24, 'row Sampler', 'Sampler keyboard category', ['sampler'], ['SMP-001']),
        (25, 'row Mixer', 'Mixer keyboard category', ['mixer'], ['UI-002']),
        (26, 'row Recordings', 'Recording keyboard category', ['recording'], ['UI-002']),
        (30, 'row Video', 'Video keyboard category', ['video'], ['VID-001']),
        (36, 'row MIX POINT LINK', 'Mix Point Link keyboard category', ['edit-mixpoint'], []),
        (38, 'row Lighting', 'Lighting keyboard category', ['lighting'], []),
    ]),
    'advanced': ('Preferences > Advanced > Database', [
        (18, 'iTunes', 'iTunes import section', ['library'], ['LIB-009']),
        (19, 'Load Method', 'Library import-method section', ['library'], ['LIB-009']),
        (22, 'Convert iTunes', 'Grouping-to-label conversion option', ['metadata-artwork'], ['LIB-002']),
        (24, 'Export BeatGrid information', 'Beatgrid export option', ['export'], ['LIB-009']),
        (26, 'BPM change points', 'BPM change-point export choice', ['export'], ['LIB-009']),
        (31, 'Auto Relocate Search Folders', 'Automatic relocation search-folder section', ['library'], ['LIB-006']),
        (36, 'external drive', 'External-drive settings section', ['library'], ['LIB-015']),
        (38, 'Database management', 'Database management section', ['library'], ['LIB-011']),
    ]),
    'advanced-browse': ('Preferences > Advanced > Browse', [
        (18, 'My Tag', 'My Tag settings section', ['library'], ['LIB-019']),
        (19, 'Add "My Tag"', 'My Tag-to-comments option', ['library', 'metadata-artwork'], ['LIB-019', 'LIB-002']),
        (20, 'Color', 'User color-label section; editable values withheld', ['library'], ['LIB-012']),
        (31, 'Display playlists quicker', 'Playlist display-speed option', ['library'], ['LIB-010']),
        (33, 'long-pressing a track', 'Track context-menu interaction option', ['library'], ['LIB-003']),
        (34, 'Tag List', 'Tag List lifecycle settings', ['library'], ['LIB-008']),
        (38, 'Protect library edit', 'Library-edit protection option', ['library'], ['LIB-014']),
    ]),
    'advanced-others': ('Preferences > Advanced > Others', [
        (18, 'Tribe XR', 'Tribe XR integration section', ['system'], ['SYS-003']),
        (19, 'XML Auto Export', 'Automatic XML export section', ['export'], ['LIB-009']),
        (24, 'Apple Music', 'Apple Music settings section', ['streaming'], ['SYS-009']),
        (25, 'Spotify', 'Spotify settings section', ['streaming'], ['SYS-009']),
        (27, 'SoundCloud', 'SoundCloud settings section', ['streaming'], ['SYS-009']),
        (28, 'Streaming Audio Quality', 'Streaming audio-quality setting label', ['streaming'], ['SYS-009']),
        (30, 'Beatport', 'Beatport settings section', ['streaming'], ['SYS-009']),
    ]),
}
ROUTES.update(EXTRA_ROUTES)
records, control_count = [], 0
for route_id, (route, controls) in ROUTES.items():
    path = SOURCE / (route_id + '.ax.txt')
    raw = path.read_bytes()
    lines = raw.decode().splitlines()
    observations = []
    for hint, anchor, summary, families, features in controls:
        matches = [i for i, value in enumerate(lines, 1) if anchor in value]
        assert matches, (route_id, anchor)
        line = min(matches, key=lambda actual: abs(actual - hint))
        assert '/Users/' not in summary and 'Value:' not in summary
        observations.append({'source_line': line, 'observed_label_anchor': anchor,
            'summary': summary, 'family_ids': families, 'feature_ids': features,
            'scope': 'visible_control_or_section_only_not_feature_execution',
            'selected_value_published': False})
    control_count += len(observations)
    records.append({'route_id': route_id, 'route': route, 'reference_evidence_class': 'observed_reference',
        'status': 'captured_surface', 'source': str(path.relative_to(ROOT)),
        'source_sha256': hashlib.sha256(raw).hexdigest(), 'line_count': len(lines),
        'observations': observations, 'feature_operation_executed': False,
        'license_tier_availability': 'unknown', 'open_play_status': 'not_tested_by_this_overlay'})
attempt = SOURCE / 'analysis-mode-menu.ax.txt'
attempt_raw = attempt.read_bytes()
assert attempt_raw == (SOURCE / 'analysis.ax.txt').read_bytes(), 'Menu-attempt evidence changed; inspect it.'
records.append({'route_id': 'analysis-mode-menu', 'route': 'Preferences > Analysis > analysis-mode menu attempt',
    'reference_evidence_class': 'unobserved', 'status': 'attempted_menu_not_observed',
    'source': str(attempt.relative_to(ROOT)), 'source_sha256': hashlib.sha256(attempt_raw).hexdigest(),
    'line_count': len(attempt_raw.decode().splitlines()), 'duplicates_tree': 'analysis',
    'observations': [], 'feature_operation_executed': False,
    'boundary': 'Saved tree is byte-identical to Track Analysis; no open menu or option enumeration established.'})
for name in ['controller-root', 'controller-restored', 'controller-deck-restored']:
    path = SOURCE / (name + '.ax.txt')
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    records.append({'route_id': name, 'route': 'Controller navigation/restoration evidence',
        'reference_evidence_class': 'observed_reference', 'status': 'navigation_restoration_not_new_route',
        'source': str(path.relative_to(ROOT)), 'source_sha256': digest,
        'line_count': len(raw.decode().splitlines()), 'observations': [],
        'matches_captured_route_hashes': [r['route_id'] for r in records if r.get('status') == 'captured_surface' and r['source_sha256'] == digest],
        'feature_operation_executed': False,
        'boundary': 'Navigation/restoration only; no new settings route or Preferences closure asserted.'})
result = {'schema_version': 1, 'as_of': '2026-11-29', 'product': 'rekordbox', 'version': VERSION,
    'expected_executable_sha256': EXE_SHA,
    'identity_boundary': 'Parent identified capture target as this installed build. AX text names the app/window but independently authenticates neither executable hash nor PID.',
    'kind': 'CURRENT_NATIVE_SURFACE_OBSERVATION_NOT_BEHAVIOR_PARITY',
    'provenance': {'capture': 'parent_executed_CUA_saved_accessibility_trees',
        'catalog_review': 'child_executed_local_file_hash_and_exact_line_anchor_checks'},
    'summary': {'saved_files': len(records), 'unique_tree_hashes': len({r['source_sha256'] for r in records}),
        'captured_routes': len(ROUTES), 'unobserved_menu_attempts': 1, 'selected_control_summaries': control_count,
        'navigation_restoration_files': 3, 'feature_operations_executed_by_catalog': 0}, 'routes': records,
    'privacy': 'Short control labels/sections only; selected preference values, device names, editable paths, account/plan values and raw trees excluded.',
    'limits': ['Accessibility does not expose every custom control.', 'No menu choices inferred from a closed selector.',
        'No feature-setting toggles, detection, analysis, export, recording, provider, hardware, audio or Open Play operation established.',
        'No application framework classification inferred from these trees.',
        'Presence of font controls does not establish accessibility conformance.'], 'full_parity_verified': False}
(OUT / 'current-ui-overlay.json').write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
print(json.dumps(result['summary'], indent=2))
