# Medicaid50 Data 2.0.0

This release promotes the reviewed rc.2 package. It introduces normalized JSON and scalar CSV tables.
The website view preserves the published v1.0.2 display
fields, with updated release metadata. The research snapshot remains
November 16, 2026. Source dates, scope limits and unresolved questions carry
forward. Private workspace material is excluded. Sources were not reverified.

The normalized data is in `data/normalized.json.gz` and its schema is
`data/public.schema.json`. The graph revision numbers identify the frozen
input role. They do not indicate a new evidence review. For flat exports, use
`data/csv.zip`, the table definitions in `data/tables.json` and the file and
escape manifest in `data/csv-manifest.json`. That manifest identifies literal
null markers and escaped spreadsheet values.
The separate website view is a display projection paired to the graph checksum.

This candidate includes 237 approved November 30 wording revisions on 349
instruction blocks. Apply `data/instruction-wording.json` only to the
referenced snapshot checksum, instruction revision, block index and
assertion revision. The website view includes these passages in
`displayText`. The normalized assertions and flat tables retain the
original public wording, evidence and scope.

The primary download path moves from `data/medicaid_reporting_directory.json`
to `data/normalized.json.gz`. The normalized record shapes differ from v1.
Keep using the archived v1.0.2 download if your code expects the old paths
or columns. Existing v1.0.2 assets are copied separately by the website.

The database is available under ODbL 1.0. See LICENSE and NOTICE.
