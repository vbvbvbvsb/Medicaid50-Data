"""Validate the public dataset and build deterministic release assets. MIT licensed."""
import argparse
import gzip
import hashlib
import json
import re
import zipfile
from pathlib import Path
from urllib.parse import urlsplit

from schema_check import validate_schema

ROOT = Path(__file__).resolve().parents[1]
PAYLOAD = (
    'CHANGELOG.md', 'CITATION.cff', 'CONTRIBUTING.md', 'LICENSE', 'LICENSE-CODE',
    'NOTICE', 'README.md', 'RELEASE_NOTES.md', 'datapackage.json', 'provenance.json',
    'validation.json', 'docs/data-dictionary.md', 'docs/methodology.md',
    'docs/releasing.md', 'docs/source-provenance.md',
    'data/csv-manifest.json', 'data/csv.zip', 'data/instruction-wording.json',
    'data/normalized.json.gz', 'data/public.schema.json', 'data/tables.json',
    'data/website-view.json',
)
PRIVATE = re.compile(rb'workspace-439221|/Users/|file://|localhost|127\.0\.0\.1|\.sites-runtime/|gh[opusr]_[A-Za-z0-9]{20,}|\b\d{3}-\d{2}-\d{4}\b', re.I)
CODES = set('AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY'.split())


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return json.loads((ROOT / path).read_bytes())


def revision(record):
    return record['id'], record['revision']


def public_bytes(raw, name):
    assert not PRIVATE.search(raw), (name, 'private reference or sensitive-value pattern')


def validate():
    raw = gzip.decompress((ROOT / 'data/normalized.json.gz').read_bytes())
    public_bytes(raw, 'normalized JSON')
    graph = json.loads(raw)
    provenance = read('provenance.json')
    version = provenance['release_version']
    graph_sha = sha(raw)
    assert graph['datasetVersion'] == version == read('datapackage.json')['version']
    assert graph['snapshot']['id'] == f'medicaid50-public:{version}'
    assert graph_sha == provenance['normalized_sha256']
    tables = read('data/tables.json')
    index = {name: {revision(record): record for record in graph[name]} for name in tables['rootTables']}
    assert all(len(by_ref) == len(graph[name]) == len({record['id'] for record in graph[name]})
               for name, by_ref in index.items())
    selected = [(ref['collection'], *revision(ref)) for ref in graph['snapshot']['selectedRevisions']]
    assert sorted(selected) == sorted((name, *key) for name, records in index.items() for key in records)
    codes = {row['code'] for row in graph['jurisdictions']}
    assert len(graph['jurisdictions']) == len(CODES) and codes == CODES

    def references(value, schema, path):
        if 'x-ref-collection' in schema:
            assert revision(value) in index[schema['x-ref-collection']], (path, 'unresolved reference')
        if schema.get('x-any-ref'):
            assert revision(value) in index[value['collection']], (path, 'unresolved collection reference')
        if schema.get('x-jurisdiction-code'):
            assert value in codes, (path, 'unknown jurisdiction')

    validate_schema(graph, read('data/public.schema.json'), check=references)
    for row in graph['sourceObservations']:
        if row['url'] is not None:
            url = urlsplit(row['url'])
            assert url.scheme in {'http', 'https'} and url.hostname and not url.username and not url.password

    views = read('data/website-view.json')
    assert views['normalizedSha256'] == graph_sha
    assert views['metadata']['public_release']['version'] == version
    wording = read('data/instruction-wording.json')
    assert wording['normalizedSha256'] == graph_sha and wording['edition'] == provenance['wording_edition']
    def display_fields(value, path=''):
        if isinstance(value, dict):
            for key, item in value.items():
                if key == 'displayText':
                    if re.fullmatch(r'/managed_care_routes/[0-9]+', path):
                        yield f'{path}/note', (item, value['note'])
                    else:
                        yield path, (item, value.get('value', value.get('text')))
                else:
                    yield from display_fields(item, f'{path}/{key}')
        elif isinstance(value, list):
            for position, item in enumerate(value):
                yield from display_fields(item, f'{path}/{position}')

    projected_wording = dict(display_fields(views))
    display = {}
    seen_ids = set()
    seen_blocks = set()
    for passage in wording['passages']:
        assert passage['id'] not in seen_ids and passage['jurisdiction'] in codes and passage['text']
        seen_ids.add(passage['id'])
        for binding in passage['bindings']:
            key = revision(binding['instructionRef'])
            position = binding['blockIndex']
            assert type(position) is int and position >= 0 and (key, position) not in seen_blocks
            seen_blocks.add((key, position))
            item = index['instructions'][key]
            block = item['blocks'][position]
            ref = binding['assertionRef']
            assert block['kind'] == 'paragraph' and block['assertionRefs'] == [ref]
            fact = index['assertions'][revision(ref)]
            assert passage['jurisdiction'] in fact['scope']['jurisdictionCodes']
            pointer = fact['fieldKey']
            assert pointer not in display
            display[pointer] = passage['text']
            assert projected_wording.get(pointer) == (passage['text'], block['text']), pointer

    assert projected_wording.keys() == display.keys()
    validation = read('validation.json')
    assert validation['release_version'] == version
    assert validation['instruction_wording'] == {'passages': len(seen_ids), 'bindings': len(display)}
    assert validation['collections'] == {key: len(records) for key, records in index.items()}
    manifest = read('data/csv-manifest.json')
    assert (manifest['datasetVersion'], manifest['schemaVersion'], manifest['snapshotId'], manifest['audience']) == (
        version, graph['schemaVersion'], graph['snapshot']['id'], 'public'
    )
    assert {entry['path'] for entry in manifest['files']} == {table['name']+'.csv' for table in tables['tables']}
    with zipfile.ZipFile(ROOT / 'data/csv.zip') as archive:
        assert sorted(archive.namelist()) == sorted(['manifest.json', *(entry['path'] for entry in manifest['files'])])
        assert archive.read('manifest.json') == (ROOT / 'data/csv-manifest.json').read_bytes()
        for entry in manifest['files']:
            contents = archive.read(entry['path'])
            assert len(contents) == entry['bytes'] and sha(contents) == entry['sha256'], entry['path']
            public_bytes(contents, entry['path'])
    for name in ('data/website-view.json', 'data/instruction-wording.json', 'provenance.json'):
        public_bytes((ROOT / name).read_bytes(), name)
    print(f'PASS: {version}, {len(codes)} jurisdictions, {len(seen_ids)} wording revisions, {len(display)} bindings, {len(manifest["files"])} CSV tables')
    return version


def checksums():
    return ''.join(f'{sha((ROOT / name).read_bytes())}  {name}\n' for name in sorted(PAYLOAD))


def build(version):
    dist = ROOT / 'dist'
    dist.mkdir(exist_ok=True)
    asset = dist / f'Medicaid50-Data-v{version}.zip'
    with zipfile.ZipFile(asset, 'w') as archive:
        for name in sorted((*PAYLOAD, 'SHA256SUMS')):
            entry = zipfile.ZipInfo(f'Medicaid50-Data-v{version}/{name}')
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, (ROOT / name).read_bytes())
    (dist / 'SHA256SUMS').write_text(f'{sha(asset.read_bytes())}  {asset.name}\n')
    print(f'Built {asset.name}')


def main():
    if not __debug__:
        raise RuntimeError('Run without Python optimization')
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument('--check', action='store_true')
    action.add_argument('--build', action='store_true')
    action.add_argument('--refresh-checksums', action='store_true')
    options = parser.parse_args()
    version = validate()
    sums = checksums()
    if options.refresh_checksums:
        (ROOT / 'SHA256SUMS').write_text(sums)
    else:
        assert (ROOT / 'SHA256SUMS').read_text() == sums, 'Checksum mismatch'
    if options.build:
        build(version)


if __name__ == '__main__':
    main()
