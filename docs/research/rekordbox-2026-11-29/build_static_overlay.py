"""Bounded read-only shipped declarations; never opens the vendor UI or runs audio."""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
PRIVATE = ROOT / 'local-evidence/rekordbox-2026-11-29/static'
CONTENTS = Path('/Applications/rekordbox 7/rekordbox.app/Contents')
RESOURCES = CONTENTS / 'Resources'
EXE = CONTENTS / 'MacOS/rekordbox'
EXPECTED = '9ba711a0d928a9277fab82545172b24bf14d7ecb877f31eb4dcca54965c00e05'
PRIVATE.mkdir(parents=True, exist_ok=True)


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def add_focused_declarations(observations, locale, hashes, binary, exe_hash):
    focused = {'analysis': ['High precision analysis', 'Use high precision BeatGrid analysis'],
        'key': ['Key Analysis Algorithm', 'Enable Key Analysis on import'],
        'phrase-vocal': ['Vocal Position Detection', 'Display the vocal position in the song.', 'No Phrase. Do you want to start Phrase analysis?'],
        'cues': ['CUE Analysis', 'CUE Analysis Playlist', 'Set CUE during analysis'],
        'library': ['Intelligent playlist', 'Create New Intelligent Playlist'],
        'fingerprint-identification': ['ACOUSTID ID', 'ACOUSTID FINGERPRINT']}
    for observation in observations:
        declarations = observation['short_declarations']
        for label in focused.get(observation['family_id'], []):
            if any(x['label'] == label for x in declarations):
                continue
            candidates = [(x, 'locale_source_key') for x in locale if x['label'] == label]
            candidates += [(x, 'binary_ascii_string') for x in binary if x['label'] == label]
            if candidates:
                source, kind = candidates[0]
                declarations.append({**source, 'kind': kind, 'selection': 'focused_named_declaration',
                    'source_sha256': exe_hash if source['source'] == 'MacOS/rekordbox' else hashes[source['source']]})


exe_hash = sha(EXE)
assert exe_hash == EXPECTED, 'Installed executable changed; stop rather than silently relabel evidence.'
source_files = []
for folder in ['locale', 'models', 'pad', 'MidiMappings', 'skins']:
    for path in sorted((RESOURCES / folder).rglob('*')):
        if path.is_file():
            source_files.append({'path': str(path.relative_to(CONTENTS)), 'bytes': path.stat().st_size,
                'sha256': sha(path), 'inventory_group': folder})
for name in ['LIGHTING_DB.zip', 'MERGE FX.zip', 'OSC_SAMPLER.zip', 'GROOVE_CIRCUIT_FACTORY_SAMPLES.spp']:
    path = RESOURCES / name
    source_files.append({'path': str(path.relative_to(CONTENTS)), 'bytes': path.stat().st_size,
        'sha256': sha(path), 'inventory_group': 'named_pack'})
hashes = {r['path']: r['sha256'] for r in source_files}
locale = []
for path in sorted((RESOURCES / 'locale').glob('*.lang')):
    offset = 0
    for line, raw in enumerate(path.read_bytes().splitlines(keepends=True), 1):
        m = re.match(rb'^"((?:\\.|[^"\\])*)"\s*=', raw)
        if m:
            key = m[1].decode('utf-8', errors='replace')
            locale.append({'label': key, 'source': str(path.relative_to(CONTENTS)),
                'line': line, 'byte_offset': offset + m.start(1), 'encoding': 'UTF-8'})
        offset += len(raw)
pad_actions = []
for path in sorted((RESOURCES / 'pad').glob('*.csv')):
    offset = 0
    for line, raw in enumerate(path.read_bytes().splitlines(keepends=True), 1):
        text = raw.decode('utf-8', errors='replace').strip()
        fields = dict(part.split('=', 1) for part in text.split(',') if '=' in part)
        for kind in ['function', 'text', 'value']:
            if fields.get(kind):
                pad_actions.append({'label': fields[kind], 'field': kind, 'source': str(path.relative_to(CONTENTS)),
                    'line': line, 'byte_offset': offset, 'encoding': 'UTF-8', 'offset_scope': 'line_start'})
        offset += len(raw)
midi = []
for path in sorted((RESOURCES / 'MidiMappings').glob('*.csv')):
    offset = 0
    for line, raw in enumerate(path.read_bytes().splitlines(keepends=True), 1):
        fields = next(csv.reader([raw.decode('utf-8-sig', errors='replace')]))
        if fields and fields[0] and not fields[0].startswith(('#', '@')):
            midi.append({'label': fields[0], 'source': str(path.relative_to(CONTENTS)),
                'line': line, 'byte_offset': offset, 'encoding': 'UTF-8', 'offset_scope': 'line_start'})
        offset += len(raw)

# Small product-oriented keyword index; no function decompilation or all-functions dump.
PATTERNS = {
    'library': r'collection|intelligent playlist|my tag|related track|track suggestion|history|playlist',
    'metadata-artwork': r'artwork|metadata|reload tag|id3|album art',
    'analysis': r'analysis|analy[sz]e|processing priority|power saving',
    'waveforms': r'waveform|wave form|preview waveform',
    'bpm': r'\bbpm\b|tempo analysis|beat analysis|detect_beat',
    'beatgrid': r'beat.?grid|edit grid|grid adjust|dynamic analysis',
    'key': r'^key$|musical key|key analysis|key notation|alphanumeric|camelot',
    'gain': r'auto.?gain|loudness|headroom|master meter|peak meter',
    'phrase-vocal': r'phrase|vocal|radar|similarity|embed_model',
    'cues': r'hot.?cue|memory.?cue|cue analysis|detect_cue|auto.?cue',
    'loops-jump': r'beat.?jump|beat.?loop|loop roll|slicer|loop in|loop out',
    'tempo': r'tempo range|tempo slider|pitch range|pitch bend',
    'keylock': r'master tempo|key.?shift|key.?sync|key.?lock|key pitch',
    'sync': r'beat.?sync|tempo.?sync|sync master|master sync|phase meter',
    'transport': r'play.?pause|instant.?double|unload|auto.?play|\bload track',
    'jog-slip': r'jog|scratch|slip.?mode|reverse|vinyl mode',
    'mixer': r'cross.?fader|headphone|cue.?mix|channel fader|equalizer|isolator',
    'fx': r'beat.?fx|sound.?color.?fx|pad.?fx|merge.?fx|release.?fx|effects?',
    'stems': r'stems|track separation|vocal mute|instrumental|drums mute',
    'sampler': r'sampler(?!ate)|sample.?scratch|osc.?sampler',
    'recording': r'recording|record gain|split.*record|record.*split',
    'audio': r'sample rate|buffer size|audio device|audio output|input channel|output channel',
    'export': r'export|device library|usb storage|usb device|sync manager',
    'performance': r'performance mode|2.?deck|4.?deck|quantiz|horizontal|vertical',
    'controllers': r'midi|controller|\bhid\b|led output|mapping',
    'dvs': r'\bdvs\b|timecode|control vinyl|calibration|absolute mode|relative mode',
    'cdj': r'\bcdj|\bxdj|pro.?dj.?link|link export|player link',
    'video': r'video|image overlay|transition fx|karaoke',
    'lighting': r'lighting|dmx|fixture|strobe|black.?out',
    'cloud': r'cloud library|cloud analysis|cloud direct|dropbox|google drive|cloud sync',
    'mobile': r'mobile device|mobile track|rekordbox for ios|rekordbox for android',
    'streaming': r'soundcloud|tidal|beatport|beatsource|apple music|spotify',
    'link': r'ableton|link tempo|link session',
    'settings': r'preferences|keyboard shortcut|tooltip|display type',
    'accessibility': r'accessibility|screen reader|reduced motion|high contrast|font size|text size',
    'system': r'backup library|restore library|update manager|diagnostics|offline|recovery',
    'edit-mixpoint': r'mix.?point.?link|edit mode|arrangement|sequence',
    'assistants': r'\bai\b|artificial intelligence|learned|learning|suggestion|radar',
    'fingerprint-identification': r'fingerprint|chromaprint|acoustid|musicbrainz|gracenote|song identification',
    'audio-descriptors': r'model_genre|model_energy|cnn_embedding|umap_embedder|genre|energy|mood',
    'groove-circuit': r'groove.?circuit|drum.?swap|drum capture|drum release',
    'active-censor': r'active.?censor|censor',
    'sequence': r'sequence.?call|sequence.?load|sequence.?record|sequencer',
}
compiled = {k: re.compile(v, re.I) for k, v in PATTERNS.items()}
any_pattern = re.compile('|'.join('(?:' + pattern + ')' for pattern in PATTERNS.values()), re.I)
binary = []
binary_bytes = EXE.read_bytes()
folded = binary_bytes.lower()
needles = '''analysis analyze bpm beatgrid keyanalysis keynotation phrase vocal cueanalysis autocue
artwork fingerprint chromaprint acoustid musicbrainz gracenote identification intelligent
collection playlist relatedtrack tracksuggestion radar embedding model_genre model_energy
waveform autogain loudness hotcue memorycue beatjump beatloop slicer tempo mastersync
mastertempo keyshift keysync beatsync playpause instantdouble autoplay jog scratch slip
crossfader headphone equalizer isolator beatfx padfx mergefx releasefx stems separation
sampler recording sample rate buffer size audio device export devicelibrary quantize
performance midi controller dvs timecode calibration cdj xdj prodjlink video lighting dmx
fixture strobe cloud dropbox google drive mobile soundcloud tidal beatport beatsource
spotify apple music ableton preferences accessibility screen reader reduced motion font size
diagnostics backup recovery mixpoint sequence groove drum censor artificial intelligence'''.splitlines()
needles = sorted({word for line in needles for word in line.split() if len(word) >= 4})
string_starts, needle_counts = set(), {}
for needle in needles:
    position, count = 0, 0
    while count < 128:
        hit = folded.find(needle.encode('ascii'), position)
        if hit < 0:
            break
        start, end = hit, hit + len(needle)
        while start > 0 and hit - start <= 180 and 32 <= binary_bytes[start - 1] <= 126:
            start -= 1
        while end < len(binary_bytes) and end - start <= 180 and 32 <= binary_bytes[end] <= 126:
            end += 1
        if 5 <= end - start <= 180:
            string_starts.add((start, end))
        count += 1
        position = hit + len(needle)
    needle_counts[needle] = {'occurrences_sampled': count, 'cap': 128, 'cap_reached': count == 128}
for start, end in sorted(string_starts):
    label = binary_bytes[start:end].decode('ascii')
    families = [k for k, pattern in compiled.items() if pattern.search(label)]
    if families:
        binary.append({'label': label, 'source': 'MacOS/rekordbox', 'byte_offset': start,
            'offset_hex': hex(start), 'encoding': 'ASCII', 'family_ids': families})
del binary_bytes, folded
dump(PRIVATE / 'resource-inventory.json', source_files)
dump(PRIVATE / 'locale-source-keys.json', locale)
dump(PRIVATE / 'pad-actions.json', pad_actions)
dump(PRIVATE / 'midi-action-names.json', midi)
dump(PRIVATE / 'targeted-binary-strings.json', binary)
dump(PRIVATE / 'binary-needle-coverage.json', needle_counts)

base = json.loads((OUT / 'family-coverage.json').read_text())['families']
owners = {x['family_id']: x['feature_ids'] for x in base}
owners.update({'fingerprint-identification': ['LIB-018'], 'audio-descriptors': ['ANA-011'],
    'groove-circuit': [], 'active-censor': [], 'sequence': []})
observations = []
for family_id, pattern in compiled.items():
    sources = [('locale_source_key', locale), ('pad_action', pad_actions), ('midi_action_name', midi),
        ('binary_ascii_string', binary)]
    candidates, counts = [], {}
    for kind, records in sources:
        hits = [r for r in records if pattern.search(r['label'])]
        counts[kind] = len(hits)
        # Summaries are bounded short labels, not copied locale paragraphs or code.
        short = [r for r in hits if 3 <= len(r['label']) <= 78 and '\\n' not in r['label'] and 'http' not in r['label']
            and not any(c in r['label'] for c in '<>{}=$?')]
        locale_labels = {r['label'] for r in locale}
        short.sort(key=lambda r: (r['label'] not in locale_labels, len(r['label']), r['source'], r['byte_offset']))
        seen, selected = set(), []
        for r in short:
            if r['label'] not in seen:
                selected.append(r)
                seen.add(r['label'])
            if len(selected) == (4 if kind == 'locale_source_key' else 2):
                break
        for r in selected:
            candidates.append({**r, 'kind': kind,
                'source_sha256': exe_hash if r['source'] == 'MacOS/rekordbox' else hashes[r['source']]})
    resource_hits = [r for r in source_files if pattern.search(r['path'])]
    if family_id == 'metadata-artwork':
        resource_hits = [r for r in resource_hits if '/models/' not in r['path']]
    counts['resource_path'] = len(resource_hits)
    observations.append({'observation_id': 'RB7220-STATIC-' + family_id.upper(),
        'family_id': family_id, 'feature_ids': owners[family_id],
        'mapping': 'candidate_owner_not_equivalent_acceptance',
        'reference_evidence_class': 'static_declared' if candidates or resource_hits else 'unobserved',
        'declaration_match_counts': counts, 'short_declarations': candidates,
        'representative_resources': resource_hits[:4],
        'provenance': 'executed_read_only_file_scan', 'runtime_executed': False,
        'runtime_availability': 'unknown', 'license_tier_availability': 'unknown',
        'open_play_status': 'unknown_not_tested_by_this_scan',
        'boundary': 'Shipped labels/paths/symbols may be legacy, unused, gated or conditional. Keyword match is not verified feature behavior or algorithm quality.'})
    if family_id == 'fingerprint-identification':
        observations[-1]['interpretation'] = 'AcoustID/MusicBrainz names occur in a metadata-key neighborhood; generic fingerprint matches also occur in machine/licensing contexts. No acoustic lookup UI, service call, or recording-identification workflow established. LIB-018 remains a proposal.'
    if family_id == 'assistants':
        observations[-1]['interpretation'] = 'Radar/Track Suggestion declarations concern recommendations; they do not establish a generative set/crate assistant. AI-001/002 remain proposals.'
    if family_id == 'accessibility':
        observations[-1]['interpretation'] = 'Font/text-size labels and framework accessibility symbols do not establish screen-reader support, reduced-motion behavior, or whole-interface conformance.'
add_focused_declarations(observations, locale, hashes, binary, exe_hash)
summary = {'resource_files': len(source_files), 'resource_groups': dict(Counter(r['inventory_group'] for r in source_files)),
    'locale_source_key_occurrences': len(locale), 'unique_locale_source_keys': len({r['label'] for r in locale}),
    'pad_label_occurrences': len(pad_actions), 'midi_action_occurrences': len(midi),
    'targeted_binary_string_occurrences': len(binary), 'family_observations': len(observations),
    'families_without_candidate_owner': [x['family_id'] for x in observations if not x['feature_ids']],
    'families_without_declaration_match': [x['family_id'] for x in observations if x['reference_evidence_class'] == 'unobserved']}
overlay = {'schema_version': 1, 'as_of': '2026-11-29', 'kind': 'CURRENT_SHIPPED_DECLARATIONS_NOT_RUNTIME_PARITY',
    'product': 'rekordbox', 'version': '7.2.20.0354', 'executable': str(EXE),
    'executable_bytes': EXE.stat().st_size, 'executable_sha256': exe_hash, 'summary': summary,
    'scan_scope': 'All files under models/locale/pad/MidiMappings/skins inventoried and hashed; locale English source keys/pad/MIDI names parsed; main executable named-term search capped128occurrences/needle, ASCII strings5..180chars. Binary counts are bounded samples. No UTF16/decompilation/ZIP extraction/database contents/model weights inspected.',
    'private_evidence_directory': 'local-evidence/rekordbox-2026-11-29/static/',
    'model_inventory': [r for r in source_files if r['inventory_group'] == 'models'],
    'observations': observations, 'full_parity_verified': False}
dump(OUT / 'new-version-overlay.json', overlay)
dump(PRIVATE / 'scan-summary.json', summary)
for row in observations:
    for declaration in row['short_declarations']:
        path = CONTENTS / declaration['source']
        label_bytes = declaration['label'].encode(declaration['encoding'])
        offset = declaration['byte_offset']
        with path.open('rb') as stream:
            stream.seek(offset)
            source = stream.read(max(len(label_bytes), 1000))
        assert source[:len(label_bytes)] == label_bytes or (declaration.get('offset_scope') == 'line_start' and label_bytes in source.splitlines()[0])
overlay['verification'] = {'executed': True, 'executable_sha256_matches_pinned_identity': True,
    'selected_declaration_locations_verified': sum(len(x['short_declarations']) for x in observations),
    'scope': 'Read-only installed bytes and catalog structure only; no behavior, entitlement, hardware or Open Play acceptance.'}
dump(OUT / 'new-version-overlay.json', overlay)
print(json.dumps(summary, indent=2))
