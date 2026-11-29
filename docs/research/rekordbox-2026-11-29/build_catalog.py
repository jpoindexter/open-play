"""Regenerate the dated documentary baseline; does not run vendor/Open Play behavior."""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / name).read_text())


def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')


INPUTS = [
    'docs/delivery/feature-registry.json', 'docs/research/interaction-requirements.json',
    'docs/research/manual-feature-crosswalk.json', 'docs/research/reference-inventory.json',
    'docs/research/CURRENT_PARITY_AUDIT_20261017.json', 'docs/delivery/trello-cards.json',
    'docs/design-system/catalog/catalog.json',
    'docs/research/rekordbox-library-captures-2026-10-28.json',
    'docs/research/rekordbox-song-analysis-2026-10-28.json',
    'docs/research/REKORDBOX_LIBRARY_AI_GAPS_2026-10-28.md',
    'docs/research/REKORDBOX_SONG_ANALYSIS_2026-10-28.md',
    'docs/delivery/REKORDBOX_LIBRARY_AI_TRELLO_2026-10-28.json',
    'docs/delivery/REKORDBOX_SONG_ANALYSIS_TRELLO_2026-10-28.json',
]
TOPIC_INPUTS = ['docs/delivery/rea-interface-208-trello.json',
    'docs/delivery/rekordbox-layout-201-trello.json',
    'docs/delivery/STYLE_PREVIEW_TRELLO_2026-10-28.json']
registry = read(INPUTS[0])
requirements = read(INPUTS[1])['requirements']
manual = read(INPUTS[2])
audit = read(INPUTS[4])
catalog = read(INPUTS[6])
cards = {x['feature']: x for x in read(INPUTS[5])}
historical = {x['feature_id']: x for x in audit['features']}
additions = {}
parents = {}
for source in INPUTS[-2:]:
    for c in read(source)['newCards']:
        feature_id = c['name'].split(' — ')[0]
        card = {**c, 'source_receipt': source, 'live_readback_this_run': False}
        (parents if feature_id in {'ANA-RB-01', 'LIB-RB-02'} else additions)[feature_id] = card
        cards[feature_id] = card

# Explicit taxonomy assignments: links are navigation aids, not parity assertions.
FAMILIES = [
    ('library', 'Library, playlists, search and preparation', ['LIB'], ['LIB-', 'VIEW-MY-TAG', 'VIEW-RELATED', 'VIEW-SUGGESTION', 'MENU-PLAYLIST', 'MENU-TRACK', 'MENU-FILE']),
    ('metadata-artwork', 'Metadata and artwork', ['LIB-002', 'LIB-013', 'LIB-018', 'LIB-019'], ['VIEW-INFORMATION', 'LIB-TRACK-INFO', 'MENU-TRACK']),
    ('analysis', 'Analysis queues, selective outputs and priority', ['ANA-006', 'ANA-007'], ['PREF-ANALYSIS', 'PREF-CUE-ANALYSIS']),
    ('waveforms', 'Waveforms and library previews', ['ANA-001', 'STM-004'], ['PERF-', 'LIB-']),
    ('bpm', 'BPM estimation and ranges', ['ANA-002', 'ANA-007'], ['PREF-ANALYSIS']),
    ('beatgrid', 'Beatgrid editing and dynamic timing', ['ANA-003'], ['OPEN-DECK-2', 'PREF-ANALYSIS']),
    ('key', 'Musical key analysis and notation', ['ANA-004'], ['PREF-ANALYSIS']),
    ('gain', 'Gain and loudness analysis', ['ANA-005', 'MIX-005'], ['PERF-', 'PREF-ANALYSIS']),
    ('phrase-vocal', 'Phrase, vocal regions and recommendations', ['ANA-008', 'ANA-009', 'ANA-011'], ['PREF-ANALYSIS', 'VIEW-RELATED', 'VIEW-SUGGESTION']),
    ('cues', 'Cue, hot/memory cue and automatic cue analysis', ['DEK-003', 'DEK-015', 'DEK-016', 'ANA-010'], ['PREF-CUE-ANALYSIS', 'OPEN-DECK-6']),
    ('loops-jump', 'Loops, beat jump, roll and slicer', ['DEK-004', 'DEK-005', 'DEK-017', 'DEK-020'], ['OPEN-DECK-3', 'OPEN-DECK-4']),
    ('tempo', 'Tempo fader and pitch ranges', ['DEK-006'], ['OPEN-DECK-5', 'PREF-CONTROLLER']),
    ('keylock', 'Key lock, key shift and key sync', ['DEK-007', 'DEK-019'], ['OPEN-DECK-7']),
    ('sync', 'Sync, master, phase and takeover', ['DEK-008', 'DEK-018'], ['OPEN-DECK-7']),
    ('transport', 'Load, play, seek, instant doubles and end behavior', ['DEK-001', 'DEK-002', 'DEK-013', 'DEK-014'], ['PERF-', 'OPEN-DECK-1']),
    ('jog-slip', 'Jog, scratching, nudge, slip and reverse', ['DEK-009', 'DEK-010'], ['PREF-CONTROLLER', 'OPEN-DECK-3']),
    ('mixer', 'Mixer, EQ, filters, cue and meters', ['MIX'], ['PANEL-MIXER', 'PREF-CONTROLLER-MIXER', 'PERF-']),
    ('fx', 'FX, routing, presets and timing', ['FX'], ['PANEL-FX', 'PREF-CONTROLLER-EFFECT']),
    ('stems', 'Stems separation and performance', ['STM'], ['OPEN-DECK-8', 'PREF-EXTENSIONS']),
    ('sampler', 'Sampler slots, banks, modes and routing', ['SMP', 'SCR-001'], ['PANEL-SAMPLER', 'LIB-SAMPLER', 'PREF-CONTROLLER-SAMPLER']),
    ('recording', 'Recording, taps, recovery and split files', ['REC'], ['PANEL-RECORDING', 'LIB-RECORDINGS', 'PREF-CONTROLLER-RECORDINGS']),
    ('audio', 'Audio devices, channels, clocks and stability', ['AUD'], ['PREF-AUDIO']),
    ('export', 'Export, USB/device libraries and interoperability', ['LIB-009', 'HW-009'], ['OPEN-MODES-1', 'OPEN-LIBRARY-7', 'MENU-FILE', 'LIB-DEVICES']),
    ('performance', 'Performance layouts and quantization', ['DEK-011', 'DEK-012', 'UI-001', 'UI-007', 'UI-008'], ['PERF-', 'VIEW-', 'MENU-VIEW']),
    ('controllers', 'Controller, MIDI, HID, LEDs and displays', ['HW-001', 'HW-002', 'HW-003', 'HW-004', 'HW-005', 'HW-010', 'HW-011', 'HW-012'], ['PREF-CONTROLLER', 'PREF-KEYBOARD']),
    ('dvs', 'DVS calibration, modes and changeover', ['HW-007', 'HW-008', 'HW-013'], ['PREF-DVS']),
    ('cdj', 'CDJ/media-player and PRO DJ LINK workflows', ['HW-006'], ['LIB-DEVICES']),
    ('video', 'Video decks, FX, overlays and external display', ['VID'], ['PREF-EXTENSIONS-VIDEO']),
    ('lighting', 'Lighting configuration and performance', [], ['PREF-EXTENSIONS-LIGHTING', 'OPEN-MODES-3']),
    ('cloud', 'Cloud library, backup, collaboration and sharing', ['SYS-003', 'LIB-017'], ['PREF-CLOUD-']),
    ('mobile', 'Mobile library, sync and device workflows', [], []),
    ('streaming', 'Streaming providers and offline failures', ['SYS-003', 'SYS-009'], ['OPEN-LIBRARY-1']),
    ('link', 'Ableton Link and network timing', ['LNK-001'], []),
    ('settings', 'Preferences, keyboard, help and display', ['UI-002', 'UI-003', 'UI-009', 'UI-010'], ['PREF-', 'MENU-HELP']),
    ('accessibility', 'Accessibility, scaling and reduced motion', ['UI-004', 'UI-006'], []),
    ('system', 'Persistence, updates, offline operation and provenance', ['SYS', 'UI-005', 'LIB-011'], ['PREF-ADVANCED', 'MENU-HELP']),
    ('edit-mixpoint', 'EDIT, Mix Point Link and arrangement workflows', ['FLP-001', 'DEK-021'], ['OPEN-MODES-2', 'PANEL-MIX-POINT-LINK', 'PREF-CONTROLLER-MIX-POINT-LINK']),
    ('assistants', 'Optional identity, set and crate assistance', ['LIB-018', 'AI-001', 'AI-002'], []),
]
all_ids = [f['id'] for f in registry['features']] + list(additions)


def matches(feature_id, prefixes):
    return any(feature_id == p or feature_id.startswith(p + '-') for p in prefixes)


families = []
for key, title, prefixes, screen_prefixes in FAMILIES:
    ids = [i for i in all_ids if matches(i, prefixes)]
    screens = [s for s in catalog['screens'] if any(s['id'] == p or s['id'].startswith(p) for p in screen_prefixes)]
    prior = [s['id'] for s in screens if s['status'] in {'captured', 'observed', 'private'}]
    pending = [s['id'] for s in screens if s['status'] == 'unvisited']
    families.append({'family_id': key, 'title': title, 'feature_ids': ids,
        'mapping_kind': 'candidate_taxonomy_links_not_semantic_equivalence',
        'prior_capture_ids': prior, 'prior_unvisited_route_ids': pending,
        'reference_evidence_class': 'prior_capture_surface_only' if prior else 'unobserved_in_indexed_rekordbox_inputs',
        'current_version_evidence_class': 'unobserved_feature_behavior',
        'current_open_play_status': 'unknown_not_executed',
        'taxonomy_gap': not ids,
        'boundary': 'Visible settings/assets do not establish operation, tier availability, algorithm accuracy, hardware or Open Play parity.'})

rows = []
OCT28 = {
    'LIB-002': ('partial', 'Embedded-tag import and artwork extraction/persistence missing in inspected source; manual edits and some technical metadata present.'),
    'LIB-003': ('partial', 'Search/preparation exist; richer technical information, facets and preserved columns remain scoped gaps.'),
    'LIB-004': ('partial', 'Playlist/folder preparation exists; vendor export commands were inventoried but not executed.'),
    'LIB-005': ('partial', 'Existing all/any smart rules; some rule-named metadata fields lack persistence.'),
    'ANA-001': ('partial', 'Existing waveform previews must be preserved; no vendor numerical/visual parity acceptance.'),
    'ANA-002': ('partial', 'BPM estimator exists; measured metrical ambiguity and quality remain open.'),
    'ANA-003': ('partial', 'Grid editing exists; full dynamic-grid and high-precision reference parity unproved.'),
    'ANA-004': ('partial', 'Existing chroma/profile key estimator; annotated accuracy, ambiguity and notation remain open.'),
    'ANA-005': ('partial', 'Existing PCM gain/LUFS; exact vendor method unextracted.'),
    'ANA-006': ('partial', 'Existing analysis queue; preserve current playback and verify priority/cancellation separately.'),
    'ANA-007': ('partial', 'Existing selective analysis; full reference ranges, policy and protected edits remain open.'),
    'ANA-008': ('missing', 'Phrase/song-structure parity missing; observed reference output setting only.'),
    'ANA-009': ('missing', 'Vocal timestamp-region parity missing; stem audio is a different capability.'),
    'ANA-010': ('missing', 'Automatic cue analysis parity missing; learned reference choice visibly locked.'),
    'ANA-011': ('missing', 'Recommendation parity missing; Related/Track Suggestion surfaces observed without result execution.'),
    'LIB-018': ('proposal', 'User-requested acoustic identification; not established as a rekordbox capability.'),
    'LIB-019': ('missing', 'Persisted configurable DJ taxonomy missing in inspected schema; My Tag panel observed.'),
    'AI-001': ('proposal', 'Optional set sequencing assistant; not claimed as extracted vendor feature.'),
    'AI-002': ('proposal', 'Optional crate assistant; not claimed as extracted vendor feature.'),
    'DEK-021': ('partial', 'Sequential Autoplay exists; automatic transition parity missing; reference start never pressed.'),
}
for feature_id in all_ids:
    f = next((x for x in registry['features'] if x['id'] == feature_id), None)
    a = historical.get(feature_id)
    family_ids = [x['family_id'] for x in families if feature_id in x['feature_ids']]
    r = {'feature_id': feature_id, 'title': f['title'] if f else additions[feature_id]['name'].split(' — ', 1)[1],
         'id_authority': 'canonical_registry_110' if f else 'existing_trello_backlog_not_merged_into_registry',
         'family_ids': family_ids,
         'requirement_ids': [q['id'] for q in requirements if q.get('feature_id') == feature_id],
         'manual_article_ids': [m['article_id'] for m in manual['rows'] if feature_id in m['feature_ids']],
         'manual_reference_product': 'Serato DJ Pro; not rekordbox evidence',
         'rekordbox_reference': {'class': 'unobserved_feature_behavior',
             'related_family_capture_ids': sorted({c for x in families if x['family_id'] in family_ids for c in x['prior_capture_ids']}),
             'relationship': 'family-level navigation only; does not attest this feature or requirement',
             'new_version_observed': False},
         'open_play_current': {'status': 'unknown', 'executed_this_catalog_run': False,
             'reason': 'No current per-feature runtime/source verification in this documentary catalog.'},
         'trello': cards.get(feature_id), 'full_parity_verified': False}
    if a:
        r['open_play_historical'] = {'source': INPUTS[4], 'as_of': '2026-10-17',
            'classification': a['classification'], 'positive_evidence_boundary': a['positive_evidence_boundary'],
            'remaining_gap': a['remaining_gap'], 'actual_done_criterion': a['actual_done_criterion'],
            'saved_evidence_paths': [x['path'] for x in a['reviewed_saved_evidence']],
            'not_rerun': True, 'transfer_to_current_build_verified': False}
    else:
        status = additions[feature_id].get('status', 'GAPS OPEN; see source report')
        r['open_play_historical'] = {'as_of': '2026-10-28', 'source': additions[feature_id]['source_receipt'],
            'status_verbatim': status, 'not_rerun': True, 'transfer_to_current_build_verified': False}
    if feature_id in OCT28:
        disposition, boundary = OCT28[feature_id]
        r['later_historical_overlay'] = {'as_of': '2026-10-28', 'status': disposition,
            'boundary': boundary, 'sources': INPUTS[9:11], 'not_rerun': True,
            'supersedes_only_named_subcapability_not_all_earlier_evidence': True}
        r['rekordbox_reference']['class'] = 'prior_capture_surface_only' if disposition != 'proposal' else 'unestablished_vendor_capability'
    rows.append(r)

identity = {'current_version': '7.2.20.0354', 'current_executable_bytes': 303580240,
    'current_executable_sha256': '9ba711a0d928a9277fab82545172b24bf14d7ecb877f31eb4dcca54965c00e05',
    'current_identity_authority': 'Parent agent live inspection 2026-11-29; catalog child did not rerun',
    'prior_version': catalog['version'], 'prior_executable_sha256': catalog['executableSha256'],
    'rea_resource_evidence_id': 'ev_4b218a2f668aecb7c8e7bd7f74b5c2ed36d0777db3f9d5ec429370a545542a46',
    'rea_scope': '3 NIBs,75 nodes,9 edges,14 coverage; incomplete/truncated; main native interface not captured',
    'ghidra_scope': 'No verified current Ghidra evidence supplied; REA adapter not configured >=12.1',
    'hopper_scope': 'Available per parent; no current function evidence supplied to this catalog yet'}
write('baseline-crosswalk.json', {'schema_version': 1, 'as_of': '2026-11-29', 'source_commit': '152483f',
    'kind': 'DOCUMENTARY_BASELINE_NOT_CURRENT_RUNTIME_PARITY', 'reference_identity': identity,
    'canonical_feature_count': 110, 'backlog_feature_count': len(additions), 'features': rows,
    'catalog_parent_cards': list(parents.values()), 'full_parity_verified': False})
write('family-coverage.json', {'schema_version': 1, 'as_of': '2026-11-29',
    'scope': 'All named task families; not an exhaustive new-version feature enumeration',
    'families': families, 'full_parity_verified': False})
screens = []
for s in catalog['screens']:
    screens.append({k: s[k] for k in ['id', 'title', 'group', 'route', 'provider', 'status', 'evidence', 'sha256', 'nodeCount'] if k in s})
write('prior-route-catalog.json', {'schema_version': 1, 'source': INPUTS[6],
    'version': catalog['version'], 'captured': catalog['captured'], 'status_counts': dict(Counter(s['status'] for s in screens)),
    'current_version_revalidation': 'pending', 'routes': screens,
    'privacy': 'No raw AX, screenshots, account values, binaries or vendor assets copied.'})
write('input-manifest.json', {'schema_version': 1, 'as_of': '2026-11-29',
    'inputs': [{'path': s, 'sha256': hashlib.sha256((ROOT / s).read_bytes()).hexdigest()} for s in INPUTS + TOPIC_INPUTS],
    'source_taxonomy_warning': '110 canonical groups,522 requirements and168 manual articles inherit Serato scope; none prove rekordbox coverage.',
    'artifact_verification': 'JSON parse, exact ID/requirement preservation, source hashes and family references checked by generator assertions.'})
topics = []
def collect_topics(value, source):
    if isinstance(value, dict):
        if isinstance(value.get('card'), str) and re.match(r'^(REF-RB|UI-RB|UI-DS|LIB-RB)-', value['card']):
            topics.append({'key': value['card'], 'comment_id': value.get('comment'),
                'source_receipt': source, 'live_readback_this_run': False,
                'identity_limit': 'Topic key/comment only; card URL absent from this receipt.'})
        if isinstance(value.get('name'), str) and value.get('url') and re.match(r'^(REF-RB|UI-RB|UI-DS|LIB-RB)-', value['name']):
            topics.append({**{k: value[k] for k in ['id', 'name', 'url', 'closed', 'complete'] if k in value},
                'source_receipt': source, 'live_readback_this_run': False})
        for item in value.values():
            collect_topics(item, source)
    elif isinstance(value, list):
        for item in value:
            collect_topics(item, source)
for source in TOPIC_INPUTS:
    collect_topics(read(source), source)
write('existing-reference-topics.json', {'schema_version': 1,
    'scope': 'Additional reference/design/waveform topics from dated local readback receipts; no current disposition implied.',
    'topics': topics, 'live_trello_readback_this_run': False})
gaps = []
for r in rows:
    overlay = r.get('later_historical_overlay')
    gaps.append({'gap_id': 'RB20261129-FEATURE-' + r['feature_id'], 'feature_ids': [r['feature_id']],
        'kind': 'optional_proposal' if overlay and overlay['status'] == 'proposal' else 'historical_acceptance_gap',
        'gap': r['open_play_historical'].get('remaining_gap', (overlay or {}).get('boundary', 'See historical source receipt.')),
        'later_overlay': overlay, 'current_status': 'unverified', 'existing_card': r['trello'],
        'priority': 'not_reprioritized_by_catalog', 'closure_evidence': None})
for s in screens:
    if s['status'] == 'unvisited':
        gaps.append({'gap_id': 'RB20261129-ROUTE-' + s['id'], 'reference_route_id': s['id'],
            'kind': 'reference_coverage', 'gap': s['title'] + ': unvisited in prior catalog; new-version behavior unobserved.',
            'current_status': 'unverified', 'closure_evidence': None})
for family in families:
    if family['taxonomy_gap']:
        gaps.append({'gap_id': 'RB20261129-TAXONOMY-' + family['family_id'],
            'kind': 'taxonomy_mapping', 'gap': family['title'] + ': no canonical feature owner established by indexed inputs.',
            'current_status': 'unverified', 'closure_evidence': None})
for key, gap in [
    ('NEW-UI', 'Current native surface coverage and state behavior require separate evidence; the dated baseline itself performs no native interaction. See current-ui-overlay.json for saved current surfaces.'),
    ('NEW-TOOLS', 'Current NIB capture is incomplete; compiled-code analysis is separate from runtime acceptance. See separately supplied tool overlays for executed Hopper/Ghidra evidence.'),
    ('OPEN-PLAY', 'Current Open Play per-feature runtime, listening and physical hardware acceptance not executed by this catalog.'),
]:
    gaps.append({'gap_id': 'RB20261129-EVIDENCE-' + key, 'kind': 'evidence_boundary',
        'gap': gap, 'current_status': 'unverified', 'closure_evidence': None})
write('known-gaps.json', {'schema_version': 1, 'as_of': '2026-11-29',
    'scope': 'Every indexed historical feature gap,26 unvisited routes,2 taxonomy gaps and3 current evidence boundaries; discovery may add more.',
    'live_trello_readback_this_run': False, 'gap_count': len(gaps), 'gaps': gaps})
assert len(rows) == 119 and len({r['feature_id'] for r in rows}) == 119
assert {r['feature_id'] for r in rows if r['id_authority'] == 'canonical_registry_110'} == {f['id'] for f in registry['features']}
assert sorted(q['id'] for q in requirements) == sorted(i for r in rows for i in r['requirement_ids'])
assert all(r['family_ids'] for r in rows)
assert len(screens) == 97
assert all(not r['full_parity_verified'] for r in rows)
print(json.dumps({'rows': len(rows), 'families': len(families), 'prior_routes': len(screens),
    'historical_classes': dict(Counter(a['classification'] for a in historical.values())),
    'catalog_status_counts': dict(Counter(s['status'] for s in screens))}, indent=2))
