# Changelog

## 2.0.4 · December 5, 2026

- Add 156 reviewed display passages covering reporting, lien requests, settlement, and plan notes across 35 jurisdiction pages.
- Surface managed-care summaries in Arkansas, Iowa, Mississippi, and Washington. Update existing summaries with evidence labels in Georgia, Maryland, New Jersey, New York, Vermont, and Wisconsin.
- Preserve the normalized research, original assertion text, structured contacts, and CSV table contents.

## 2.0.3 · December 2, 2026

- Clarify four Arkansas managed-care plan notes while retaining the published contact details, qualifiers and open questions.
- Support display wording for managed-care route notes alongside the original text.

## 2.0.2 · December 2, 2026

- Clarify Alabama's existing HMS file access requirements, attribute the SOLARIS case-number observation, and spell out the permission form's expiration options.

## 2.0.1 · December 2, 2026

- Qualify when SOLARIS returned the HMS case ID in the New Jersey practitioner’s experience.

## 2.0.0 · December 1, 2026

- Publish normalized JSON and 57 scalar CSV tables.
- Include 237 reviewed instruction wording changes on exact public bindings.
- Carry forward the v1.0.2 research facts, sources, dates and qualifications.

## 1.0.2 — November 30, 2026

Updated project attribution.

## 1.0.1 — November 16, 2026

Patch release for automated publishing. Version-tag pushes now validate the tagged snapshot and metadata, build the dataset ZIP/checksums, and publish through a dependent GitHub Actions job. Required branch CI and release-gate tests protect the review and publication paths. Release documentation now follows protected-main pull requests.

Dataset facts, source records, evidence dates, scope qualifications and collection counts are unchanged from v1.0.0. Only release identity and packaging/support files change. External sources were not reverified for this patch.

## 1.0.0 — November 16, 2026

First public database release under ODbL 1.0: 51 jurisdictions, 60 managed-care route records, 436 sources, 21 portals, 358 practitioner answer sections and 230 open questions.

Preserves the current canonical research snapshot, including later managed-care contact corrections and the Louisiana UHC Optum/Katch distinction. Existing-case workflows, plan/program limits, document dates, unresolved questions and practitioner attribution remain explicit.

Public packaging adds release metadata, removes 368 capture-file path fields pointing to undistributed evidence, and replaces 45 occurrences of private-portal evidence URLs with public provenance notes. No source IDs, fact values, verification dates or claim/program qualifications are promoted by packaging. CSVs are regenerated from this JSON rather than copied from historical workbook exports.
