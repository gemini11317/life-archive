# Architecture: files are the interface

Life Archive has no central service, no message queue, and no
request-file mechanism. The only interface between the AIs is **files in
private storage**: each AI writes its own directory, and the others read
files to take over. Whether an upstream stage is ready is determined by
whether the files and the manifest actually exist, never by any party's
verbal assurance.

> English edition. The Chinese edition is
> [architecture.md](architecture.md). Both editions describe the same
> architecture, including the v0.2.0 rules on stage deadlines and
> readiness gates, schema versioning, unified test markers, and the
> limitations of blind review.

## Data flow

```
One week of material from each AI
      │  (each writes its own inbox directory)
      ▼
01_Inbox ──► Orchestrator: privacy filtering ──► de-identified summaries
                                        │
                                        ▼
                              Classifier model: classification / de-duplication /
                              merge suggestions / timeline
                                        │
                                        ▼
                              Orchestrator: review and decide ──► 02_Processed (event file)
                                        │
                    ┌───────────────────┴───────────────────┐
                    ▼                                       ▼
            Writer AI: journal + self-observation   Reviewer AI: blind independent analysis
            (03_Weekly / 04_Reflection)             (04_Reflection)
                    │                                       │
                    └──────────► Reviewer AI: cross-review ◄┘
                                        │
                                        ▼
                              Orchestrator: digest + mark disagreements ──► presentation layer (optional)
                                        │
                                        ▼
                              Operations report: verify outputs landed, costs, anomalies
```

Key points:

- The classifier model sits **wrapped by privacy filtering** in the data
  flow: de-identified summaries go in, classification suggestions come
  out, and only after orchestrator review do they become events.
- Writer and reviewer read the same batch of events in parallel; before
  blind review is complete, the reviewer AI does not look at the writer
  AI's output, preserving independence.
- The digest does not adjudicate disagreements: the disagreement itself
  is part of the output.

## Directory structure

The storage medium is unrestricted (private cloud drive, local directory,
encrypted volume — all work); the six top-level directories are part of
the protocol:

```
Life Archive/
├── 01_Inbox/          # Inbox: each AI's raw material, each in its own subdirectory
│   ├── orchestrator/  #   Orchestrator AI
│   ├── writer/        #   Writer AI
│   └── reviewer/      #   Reviewer AI
├── 02_Processed/      # Processed: structured event files, timeline
├── 03_Weekly/         # Weekly journal (versions coexist; manifest marks the current one)
├── 04_Reflection/     # Self-observation, blind analysis, cross-review
├── 05_Archive/        # Historical archive: complete output packages for past weeks
└── 06_System/         # Protocol, run notes, authorization and budget records, ledger
```

Rules:

- **Each AI writes only its own directory.** Writing across directories
  is a protocol violation — it makes "who produced what" unauditable.
- `01_Inbox` is split by AI, so the material source is fixed the moment
  the file lands, not reconstructed from memory afterwards.
- `06_System` holds the protocol itself and the run records: protocol
  version, cost budget, and the ledger for every run. When the system
  changes its rules, change the protocol here first, then change
  behaviour.
- All directories are private by default and are not shared. The
  presentation layer is the only outward face, and it reads only the
  aggregated outputs.

## File-as-interface conventions

1. **Readiness determination:** downstream stages recognize only file
   existence plus manifest registration. If a file has not arrived, it
   has not arrived: label it missing and continue; do not block the
   whole week, and do not ghost-write it.
2. **No overwriting:** revisions write new versioned files (incremented
   suffix); the manifest marks `current` / `superseded`. Historical
   outputs are read-only.
3. **Increment-friendly:** late material only adds events and re-produces
   affected outputs; event IDs are globally unique and never recycled
   (see section 4 of [protocol.en.md](protocol.en.md)).
4. **Source and author are separate:** which AI the material came from
   and which AI wrote the report are recorded separately. Conflating
   them makes blind review meaningless.
5. **Test isolation:** rehearsal data carries test markers, lives outside
   the production directories or in a clearly isolated subdirectory, and
   never enters the formal weekly issue or the presentation layer. See
   the unified test-marker rule below.
6. **Ledger first:** every run writes a ledger entry (inputs, outputs,
   token usage, anomalies). A run without a ledger entry is treated as
   not having happened.

## Stage deadlines and readiness gates (v0.2.0)

Reference times are local time; shift them to fit your routine, but keep
the ordering and the gates.

| Stage | Reference deadline / start | Gate before a formal output |
|---|---|---|
| `collect` | Monday 01:30 deadline | Material files present in each inbox directory |
| `preprocess` | Starts Monday 02:00, 03:15 deadline | Only de-identified summaries reach the classifier; event file produced and readable |
| `write` | Monday 05:00 deadline | Event file present; outputs registered in the manifest |
| `blind_review` | Monday 05:30 deadline; may run in parallel with `write` | Same event file; writer output not seen |
| `cross_review` | Monday 06:00 deadline | Prerequisite: `write` and `blind_review` are both `current` and registered in the manifest |
| `digest` | Monday 06:30 | Hard gate: formal digest only when a `current` `cross_review` exists; otherwise only a provisional digest labelled `partial`, never presented as the formal edition; re-produce with an incremented version once complete |
| `ops_report` | Monday 07:30 check | Verify outputs actually landed; list costs and anomalies |

If any stage times out or is missing, label the affected outputs
`partial` / `degraded`, continue with the downstream parts that are
unaffected, and do not ghost-write the missing output. Readiness is
always file existence plus manifest registration — a stage that claims
to be done but has no registered, readable file is not done.

## Schema versioning (v0.2.0)

- Data files carry a `schema_version` field (e.g. `"1.0"`); each schema's
  `$id` contains a version segment.
- Breaking changes bump the major version; old data is validated against
  the version it declares.
- The validator resolves the declared version to the matching schema, so
  archived weeks remain checkable after the protocol evolves.

## Unified test markers (v0.2.0)

- `environment=test` must always be accompanied by `fictional=true`
  (example data) or another explicit test marker.
- Test data never enters production digests or the presentation layer,
  and production files must not carry test markers.
- The validator enforces this: mismatched or unmarked test data fails
  validation rather than silently leaking into production outputs.

## Limitations of blind review (v0.2.0)

The parallel writer/reviewer layout and the blind-before-cross ordering
reduce single-model bias and detail-spillover risk, but they cannot
guarantee objectively correct conclusions. Models may share training
biases; keeping disagreements side by side preserves divergence, it does
not adjudicate truth. Independence also does not fix an incomplete event
file: coverage gaps and privacy filtering shape both sides equally. See
section 11 of [protocol.en.md](protocol.en.md).

## Degradation and failures

- Classifier model unavailable or budget cap reached → the orchestrator
  classifies itself, and the ledger marks the degradation.
- An AI absent (material never arrived) → continue with existing
  coverage; the coverage gap goes into the source note and the data
  coverage dimension.
- A stage missing its deadline → affected outputs are labelled
  `partial` / `degraded`; unaffected downstream work continues; the
  missing output is never ghost-written. A `partial` digest must be
  re-produced as a new, incremented version once the hard gate is met.
- After syncing outputs to the presentation layer, read back and verify;
  if the read-back disagrees, the storage-layer files win — re-sync, and
  do not edit files to match the presentation.
- Silent failures (task triggered but output never landed) are surfaced
  by the operations report the same day, with a "re-run or defer"
  choice; they are never quietly swallowed.
