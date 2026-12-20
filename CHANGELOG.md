# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.1] - 2026-12-20

### Fixed

- Validator now enforces the digest hard gate: a formal digest
  (`current`, not `partial`) requires a valid `current` cross-review;
  otherwise it may only be labelled `partial`.
- `superseded_by` must point to an existing product of the same kind
  with a higher version (previously only the number was compared).
- `week` must be a real ISO week and `period_start`/`period_end`
  exactly its Monday and Sunday.
- Manifest references must be files that actually exist inside the
  archive directory; directory references, absolute paths, and paths
  escaping the directory (including via symlinks) are rejected.
- Production/test isolation is now bidirectional: `production` together
  with `fictional=true` is rejected by the validator and by the
  manifest, run-ledger, and weekly-events schemas.
- Fictional run ledger timeline corrected: cross-review v1 now finds
  the journal v1 issue before journal v2 is produced, followed by
  cross-review v2 confirming the fix (previously journal v2 finished
  before the cross-review that supposedly prompted it).

### Added

- One deliberately failing fixture per fix above under
  `tests/fixtures/invalid-*/`; the validator's default run asserts
  each is rejected, so CI covers them all.

## [0.2.0] - 2026-12-20

### Added

- `schemas/weekly-events.schema.json`: schema for the weekly event file
  as a whole, complementing the per-event schema.
- Stage deadlines and readiness gates in the protocol and architecture
  docs (reference local times): `collect` by Monday 01:30 →
  `preprocess` starting 02:00, due 03:15 → `write` due 05:00 and
  `blind_review` due 05:30 (may run in parallel with `write`) →
  `cross_review` due 06:00 (prerequisite: `write` and `blind_review`
  both `current` and registered in the manifest) → `digest` at 06:30
  (hard gate: a formal digest requires a `current` `cross_review`;
  otherwise only a provisional digest labelled `partial`, never
  presented as the formal edition, re-produced with an incremented
  version once complete) → `ops_report` check at 07:30. Any stage that
  times out or is missing is labelled `partial` / `degraded`; unaffected
  downstream work continues and nothing is ghost-written.
- Complete fictional example week: blind review, cross-review, digest,
  and run-ledger example files alongside the existing journal,
  self-observation, events, and manifest.
- Collector and orchestrator prompt templates, completing the prompt set
  alongside classifier, writer, blind reviewer, and cross-review.
- Python validation script (`scripts/validate.py`), a GitHub Actions
  workflow that runs it, and deliberately failing test cases that prove
  the validator rejects invalid data.
- English editions of the protocol and architecture docs
  (`docs/protocol.en.md`, `docs/architecture.en.md`), including the
  v0.2.0 rules.
- `CONTRIBUTING.md` and `SECURITY.md` (bilingual, Chinese/English).
- Blind-review limitations statement: multi-model blind review can
  reduce single-model bias and detail-spillover risk, but cannot
  guarantee objectively correct conclusions; models may share training
  biases, and preserving disagreement is not adjudicating truth.

### Changed

- Unified `schema_version` handling: data files declare
  `schema_version` (e.g. `"1.0"`), schema `$id`s contain a version
  segment, breaking changes bump the major version, and old data is
  validated against its declared version.
- Unified test/fictional markers: `environment=test` must be accompanied
  by `fictional=true` (example data) or another explicit test marker;
  test data never enters production digests or the presentation layer,
  and the validator enforces this.
- Quick Start is now model-agnostic: roles are described by boundary and
  responsibility, with any specific models named only as a reference
  implementation.

### Fixed

- Fictional example manifest now passes manifest schema validation
  (schema/manifest mismatch in the example data corrected).

## [0.1.0] - Initial release

### Added

- Life Archive protocol (`docs/protocol.md`): roles and division of
  labour, weekly rhythm, event model, event ID rules, privacy filtering
  checklist, budget and degradation, output versioning, style rules, and
  the optional presentation layer.
- Architecture doc (`docs/architecture.md`): files-as-interface design,
  data flow, six-directory layout, and degradation/failure handling.
- JSON Schemas for events, manifest, and run ledger
  (`schemas/event.schema.json`, `schemas/manifest.schema.json`,
  `schemas/run-ledger.schema.json`).
- Prompt templates for the classifier, weekly writer, blind reviewer,
  and cross-review roles.
- Fictional example week (`examples/fictional-week/`): events, manifest,
  weekly journal, and self-observation, all clearly marked fictional.
- Bilingual README (Chinese/English) with Quick Start.
- MIT license.
