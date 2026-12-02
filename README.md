# Medicaid50 Data

A sourced research database of Medicaid casualty and third-party liability (TPL) reporting routes for personal injury (PI) and workers’ compensation (WC), covering all 50 U.S. states and the District of Columbia.

**Version 2.0.0 · Released December 1, 2026 · [ODbL 1.0](LICENSE)**

| Collection | Records |
| --- | ---: |
| Jurisdictions | 51 |
| Managed-care routes | 60 |
| Source records | 436 |
| Portal records | 21 |
| Candidate portals | 4 |
| Practitioner answer sections | 358 |
| Open practitioner questions | 230 |

These counts describe different units. All 51 jurisdictions have an established initial PI route and initial WC route under the dataset’s scoped evidence standard. Some determinations incorporate explicitly attributed practitioner confirmations. This does not establish every plan’s handling, every downstream workflow, or a universal legal clearance. The 60 managed-care records have known contact routes; case-specific follow-through remains necessary.

## Download and use

Download the versioned ZIP from [GitHub Releases](https://github.com/vbvbvbvsb/Medicaid50-Data/releases). Read the [normalized JSON](data/normalized.json.gz) with the [public schema](data/public.schema.json), or extract the [57 CSV tables](data/csv.zip) and use their [table definitions](data/tables.json) and [manifest](data/csv-manifest.json).

```python
import gzip
import json

with gzip.open('data/normalized.json.gz', 'rt', encoding='utf-8') as stream:
    research = json.load(stream)
new_jersey = next(row for row in research['jurisdictions'] if row['code'] == 'NJ')
print(new_jersey)
```

The [reviewed wording](data/instruction-wording.json) supplies 237 display edits bound to exact instruction and assertion revisions. Read each instruction with its scope, evidence references and limitations. The [website view](data/website-view.json) includes the approved prose in `displayText` and retains the original fact values and evidence information.

The [v1.0.2 release](https://github.com/vbvbvbvsb/Medicaid50-Data/releases/tag/v1.0.2) provides the original directory JSON and CSV file layouts.

## Currency and evidence

The underlying research snapshot was packaged November 16, 2026. The normalized export retains the public evidence dates. Check each assertion’s `reviewedOn`, the source observations and the stated document and service dates. The dataset’s `datasetVersion` identifies the release. External links were not all rechecked for this release.

The snapshot contains canonical bundled research. It does not include the private application, hosted database edits, saved reviews, case files, correspondence attachments, research captures, credentials or the private repository’s history. Six practitioner-evidence source records point to [public provenance notes](docs/source-provenance.md), which distinguish reported practice from independently accessible evidence. These notes do not republish the underlying private materials.

This is research information, not legal advice. Confirm the current recipient, program, claim type, notice/service requirements and secure submission channel before acting. Use the actual case demand for payment instructions. No account creation, notice filing, payment or authenticated transaction is represented by this release.

## License and attribution

The database is made available under the [Open Data Commons Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). See [LICENSE](LICENSE) and [NOTICE](NOTICE). Attribution, share-alike and access-to-derivative-database provisions apply as specified in that license; commercial use is permitted.

Suggested attribution:

> Contains information from [Medicaid50 Data](https://github.com/vbvbvbvsb/Medicaid50-Data), Victor Broccoli, Esq., version 2.0.0 (December 1, 2026), made available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/).

ODbL licenses the database rights held by the licensor. It does not grant rights in third-party websites, forms, documents, correspondence, trademarks or independently copyrighted contents. Links and references identify evidence; they are not claims that the linked material is ODbL licensed. The small validation/export utilities are separately [MIT licensed](LICENSE-CODE).

## Validate and package the release

Python 3.11 or newer; no third-party packages required. Run without Python’s `-O` flag because the validator uses assertions.

```sh
python3 scripts/release.py --check
python3 scripts/release.py --build
```

`--check` validates the schema, jurisdiction coverage, revision references, wording bindings, CSV archive and checksums. `--build` packages the validated files into a deterministic ZIP with asset checksums under `dist/`. External facts are outside these checks.

[GitHub Actions](https://github.com/vbvbvbvsb/Medicaid50-Data/actions/workflows/validate.yml) validates pushes and pull requests, and supports manual runs. It checks the schema, source references, CSV archives and checksums, then builds the release archive. Pushing a stable version tag also publishes the validated ZIP and asset checksums to GitHub Releases after the tag/version and main-history gates pass; see [release instructions](docs/releasing.md).

See [data dictionary](docs/data-dictionary.md), [methodology](docs/methodology.md), [contribution guidance](CONTRIBUTING.md), [changelog](CHANGELOG.md), and [release instructions](docs/releasing.md). Report corrections with a source, scope and date; do not include client information.
