# Life Archive Protocol (consolidated edition)

This is the generalized, consolidated edition of the protocol: roles can be
substituted, storage can be substituted, and the timetable can be shifted,
but items marked as **hard constraints** should not be relaxed — they are
what separates this system from "asking an AI to write a diary."

> English edition. The Chinese edition is [protocol.md](protocol.md).
> Both editions describe the same protocol, including the v0.2.0 rules on
> stage deadlines and readiness gates, schema versioning, unified test
> markers, and the limitations of blind review.

## 1. Roles and division of labour

| Role | Responsibilities | Does not do |
|---|---|---|
| Orchestrator AI | Collection, scheduling, privacy filtering, calling the classifier model, reviewing classification results, aggregating the three parties' outputs, syncing the presentation layer, operations checks | Does not ghost-write the weekly journal or self-observation; does not adjudicate disagreements on behalf of the other models |
| Classifier model | Classification, de-duplication, merge suggestions, and timeline organization over de-identified summaries | Does not see source material; does not write the journal, observation, or analysis; its output must be reviewed by the orchestrator |
| Writer AI | Writes the weekly journal and the nine-dimension self-observation from the event file | Does not import details from its own conversational memory; does not invent facts beyond the event file |
| Reviewer AI | First blind review (independent analysis of the same events), then cross-review of the writer AI's output | Does not look at the writer AI's conclusions during blind review; does not require the writer AI to revise |

Reference implementation: orchestrator Muse, classifier Qwen (Flash for
classification/de-duplication, Plus for the timeline), writer ChatGPT,
reviewer Gemini. When substituting models, keep the role boundaries
unchanged. The protocol is model-agnostic: any models that respect these
boundaries can fill the roles.

Each AI writes only to its own directory (see
[architecture.en.md](architecture.en.md)). There is no request-file
mechanism: whether an upstream stage is ready is determined by the actual
existence of files and the manifest, never by verbal assurances.

## 2. Weekly rhythm, stage deadlines, and readiness gates

Each Monday, process the previous complete ISO calendar week (Monday
00:00 to Sunday 24:00). Reference timetable (local time zone; shift it to
fit your routine):

| Time | Stage | Performed by |
|---|---|---|
| Monday 00:30 | Collect: each AI writes last week's material into its own inbox directory | Each AI |
| Monday 02:00 | Preprocess: privacy filtering → classification/de-duplication → review → event file (business deadline 03:15) | Orchestrator + classifier model |
| Monday early morning | Write: weekly journal and self-observation | Writer AI |
| Monday morning | Review: blind independent analysis + cross-review | Reviewer AI |
| Monday 06:30 | Digest and sync: aggregate the three parties' outputs, mark disagreements, sync the presentation layer | Orchestrator |
| Monday 07:30 | Operations report: verify outputs actually landed, costs and anomaly list | Orchestrator |

### Stage deadlines and readiness gates (v0.2.0)

The reference times below are in local time. Each stage has a deadline;
downstream stages check readiness gates before they may produce a formal
(non-partial) output.

| Stage | Reference deadline / start | Readiness gate |
|---|---|---|
| `collect` | Monday 01:30 deadline | Material files actually present in each AI's inbox directory |
| `preprocess` | Starts Monday 02:00, 03:15 deadline | Privacy-filtered, de-identified summaries only go to the classifier; the event file is produced and readable |
| `write` | Monday 05:00 deadline | Event file present; journal and self-observation registered in the manifest |
| `blind_review` | Monday 05:30 deadline; may run in parallel with `write` | Same event file as `write`; reviewer has not seen the writer's output |
| `cross_review` | Monday 06:00 deadline | **Prerequisite:** both `write` and `blind_review` are `current` in the manifest and registered there |
| `digest` | Monday 06:30 | **Hard gate:** a formal digest may be produced only when a `current` `cross_review` exists. If it is missing, only a provisional digest explicitly labelled `partial` may be produced; it must not be presented as the formal edition. Once the missing piece arrives, re-produce the digest with an incremented version |
| `ops_report` | Monday 07:30 check | Verify every stage's output actually landed, and list costs and anomalies |

Hard constraints:

- **Two-way obligation reconciliation:** completion of each step is
  established by the output file actually existing and being readable
  back, not by the task having been "triggered." Silent failures (the
  task ran, the output never landed) must surface in the operations
  report the same day.
- When material coverage is incomplete (an AI absent, some days without
  records), state the coverage honestly; do not ghost-write or fill gaps.
- **Timeout or missing stage:** if any stage misses its deadline or is
  missing, label the affected outputs `partial` / `degraded` and continue
  with the downstream parts that are unaffected. Do not ghost-write the
  missing stage's output. A `partial` digest is provisional only (see the
  `digest` hard gate above); when the missing output arrives, produce a
  new version with an incremented version suffix rather than overwriting.

## 3. Event model

A week of life is first broken down into structured events, which then go
into writing and review. Event fields are defined in
[../schemas/event.schema.json](../schemas/event.schema.json); the core
fields are:

- `event_ref`: event ID (rules in section 4)
- `event_date` / `time_of_day`: date and part of day (morning /
  afternoon / evening / late night / unknown)
- `title` / `detail`: one-line title and details
- `tag`: category (work / life / interests / health / social / other;
  customizable)
- `source_ai`: the AI the material came from (recorded separately from
  the report author)
- `evidence`: evidence summary (de-identified; emptied when it carries a
  sensitive marker, with full evidence kept only in the private layer)
- `emotion_explicit`: emotions the user explicitly expressed (verbatim or
  close paraphrase)
- `emotion_inferred`: emotions inferred by a model (must be kept
  separate from explicit expression and labelled as inference)
- `privacy`: privacy level (`private` / `summary-only`, etc.)

Hard constraints:

- Do not fabricate facts, emotions, or motives. If `emotion_inferred` is
  an inference, write it as an inference; it must not be mixed into
  factual narration.
- No psychological diagnosis, and no numeric scores (no pseudo-precision
  such as "happiness index this week: 7.2").
- Missing does not mean it did not happen: days without records are
  labelled as coverage gaps, not written up as "nothing happened that
  day."

## 4. Event ID rules

- Suggested format: `LA-YYYYMMDD-NNN` (date + sequence within the day).
- **Globally unique, never recycled:** a deleted event's ID is never
  assigned to a new event.
- **Split:** when one event splits into two, the original ID gains a
  letter suffix (e.g. `LA-20260105-003A`, `LA-20260105-003B`).
- **Merge:** when several events merge into one, keep the earliest ID;
  the other IDs are marked merged-into in the ledger and never reused.

## 5. Privacy filtering checklist

What goes to the classifier model is always only **privacy-filtered,
de-identified summaries**. The following must never enter any classifier
model call, and must never be written into any shareable layer:

- Complete raw chat transcripts, verbatim evidence
- Real names (the user's own and third parties')
- Contact details (phone numbers, email addresses, account IDs)
- Precise addresses
- Credentials, tokens, subscription links, proxy configurations
- Device serial numbers and other sensitive device identifiers
- Identifiable third-party private information (anything that can pin
  down a specific other person)

Other privacy rules:

- All archive files are private by default and are not shared.
- **Production and test are strictly separated:** rehearsal / fictional
  data carries test markers and never enters the formal weekly issue,
  long-term trends, or the presentation layer; production files carry no
  test prefix. See the unified test-marker rule in section 10.
- Material source and report author are recorded separately (who supplied
  the material and who wrote the report are two different things).

## 6. Budget and degradation

- Classifier model calls have a cost cap; reference values: **weekly cap
  ¥5, monthly cap ¥20** (adjust to your model's pricing; the magnitude
  should be small enough that "even if it runs away, it does not
  matter").
- When the cap is reached, costs cannot be verified, or the API errors,
  **degrade to the orchestrator AI doing the classification itself**; do
  not force through, and do not retry into a runaway.
- Costs follow the provider's console billing; while unsettled, write
  "to be reconciled" — **do not fabricate amounts**. Record token usage
  for every call in the ledger.
- A stronger classifier model is used only when the regular model is
  clearly insufficient, never by default.

## 7. Output versioning rules

- **Never overwrite historical outputs:** a revision produces a new
  versioned file with an incremented suffix (e.g.
  `weekly-journal-v2.md`); the old version is kept.
- `manifest.json` records each output's current version and superseded
  relationships; see
  [../schemas/manifest.schema.json](../schemas/manifest.schema.json).
  `superseded_by` must point to an existing output of the same kind with
  a higher version; manifest references must be files that actually
  exist inside the archive directory — directory references and paths
  escaping the directory are rejected (validator-enforced).
- `week` must be a real ISO week, with `period_start`/`period_end`
  exactly its Monday and Sunday (validator-enforced).
- The run ledger records each step's inputs, outputs, usage, and
  anomalies; see
  [../schemas/run-ledger.schema.json](../schemas/run-ledger.schema.json).
- Incremental processing (e.g. an AI submitting material late) only adds
  or changes the affected events and outputs; it does not re-run the
  whole week. The event ID rules apply equally to increments.

## 8. Style rules (weekly journal and self-observation)

- **No metadata in the body:** audit information such as candidate
  counts, event counts, coverage scope, `partial` markers, basis notes,
  and third-person disclaimers goes only into the source note and system
  status, never into the journal body.
- **Subtitles keep only a literary line:** no event counts or coverage
  status.
- **Follow the main thread; avoid a day-by-day log:** write the shape of
  the week with selection and emphasis, not a daily inventory.
- The self-observation is organized along nine dimensions: emotional
  tone and change, energy and agency, interests and satisfaction, sources
  of stress, thinking patterns, gaps between behaviour and intention,
  counter-evidence, multi-model disagreements, and data coverage.
- **Disagreements are kept side by side:** when writer and reviewer
  interpretations differ, present both views separately, labelled as a
  disagreement; do not adjudicate, and do not blend them into one vague
  sentence.
- Missing items are labelled missing, never ghost-written; model opinions
  are kept separate from facts.

## 9. Presentation layer (optional)

The presentation layer reads only the aggregated outputs; it does not
automatically read back the raw storage. After syncing, read back and
verify (page counts, item counts, and titles must match); an old snapshot
does not prove a successful sync. The presentation layer permanently
excludes test data.

## 10. Schema versioning and unified test markers (v0.2.0)

### Schema version management

- Data files carry a `schema_version` field (e.g. `"1.0"`), and each
  schema's `$id` contains a version segment.
- A breaking change bumps the major version. Existing data is validated
  against the version it declares, not against the newest schema.
- Non-breaking additions (new optional fields, new enum values that old
  readers can ignore) bump the minor version and must not invalidate
  previously valid data.

### Unified test markers

- `environment=test` must always be accompanied by `fictional=true`
  (for example data) or another explicit test marker; a bare
  `environment=test` without such a marker is invalid. Conversely,
  `environment=production` must never appear together with
  `fictional=true` (bidirectional isolation, enforced by both the
  schemas and the validator).
- Test data never enters production digests, long-term trends, or the
  presentation layer.
- This is enforced by the validator: files that mix test markers with
  production outputs, or production files carrying test markers, fail
  validation. The protocol rule and the validator rule must agree; if
  they ever disagree, fix one of them rather than working around it.

## 11. Limitations of blind review (v0.2.0)

Multi-model blind review can reduce single-model bias and the risk of
detail spillover (a model importing facts from outside the event file),
but it **cannot guarantee that conclusions are objectively correct**:

- Models may share training biases, so independent agreement is not proof
  of truth, and independent disagreement is not proof of error.
- Keeping disagreements side by side preserves the divergence for the
  reader; it does not adjudicate which interpretation is true.
- The blind reviewer's independence covers only what it has not seen
  (the writer's output). It does not make the underlying event file
  complete or unbiased: coverage gaps and privacy filtering shape both
  sides equally.
- Treat all interpretive output — journal, self-observation, blind
  analysis, cross-review — as interpretation, not as diagnosis or
  verdict.
