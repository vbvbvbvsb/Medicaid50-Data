# Data dictionary

The normalized research dataset is `data/normalized.json.gz`. Decompress it
to read the JSON governed by `data/public.schema.json`.

| Field | Content |
| --- | --- |
| `schemaVersion`, `datasetVersion`, `snapshot` | Contract, dataset release and exact selected record revisions |
| `jurisdictions`, `programs` | State and District of Columbia identities and scoped programs |
| `assertions` | Original values, missingness, scope, operational testing and review dates |
| `instructions` | Ordered instruction blocks and references to supporting assertions and evidence |
| `contacts`, `channels`, `routes` | Scoped recipients, known contact methods and qualified or held routes |
| `sources`, `sourceObservations`, `evidenceLinks` | Stable source IDs, dated observations and links to assertions |
| `questions` | Open public research questions and their scoped references |

Resolve references by collection, record ID and revision. Check claim type,
program, task, case stage, service dates and the original qualification
together. Preserve unknown fields and route holds. A graph revision
identifies a selected input record and does not imply a new review date.

## Display wording

`data/instruction-wording.json` ties each approved edit to the uncompressed
graph’s SHA-256 and an exact instruction revision, zero-based block index
and assertion revision. Apply the display wording only when the checksum and
bindings match. The website view contains the original public display values
and approved `displayText` alongside them.

## Tables and integrity

The `data/csv.zip` archive contains 57 UTF-8 scalar CSV tables and their
manifest. `data/tables.json` defines columns, relationship tables and keys.
The manifest reports member checksums and escaping of literal null markers
and spreadsheet-sensitive values. Keep relationship ordinals and scalar
types when reconstructing nested data.

`provenance.json` records the published input and graph checksum.
`validation.json` records package checks. The root `SHA256SUMS` covers the
release payload. GitHub Releases provides a separate ZIP checksum.
