# Life Archive · 人间存档

[中文版](README.md)

A private, multi-AI personal life-archiving protocol: instead of asking one AI to remember you, it assigns several AIs different jobs and lets them keep each other honest while they write your life archive.

This repository contains the protocol, prompt templates, data schemas, and a fully fictional example week. It contains no real personal data.

## Why multi-AI checks and balances, not single-AI memory

Most "AI memory" tools solve the same problem: unify your conversations across AI services into one searchable store, so every AI shares one memory of you. That is a **memory layer** — its goal is to make AIs understand you better and stop making you repeat yourself.

Life Archive solves a different problem: **who records what your week actually looked like, and how do you keep that record from being skewed by any single model's bias, hallucination, or flattery?**

- **The single-AI journal problem**: one AI is the source material, the author, and the judge. If it misremembers, nobody catches it. If it overstates your emotions, nobody stops it. If it invents a detail for the sake of prose, you cannot tell.
- **The multi-AI approach**: collection, classification, writing, and review are split across different AIs. The classifier only ever sees de-identified summaries after privacy filtering. The writer works only from the structured event file. The reviewer first does a blind review (independent analysis of the same events, without seeing the writer's conclusions), then a cross-review. Where their interpretations disagree, both are **kept side by side** — never adjudicated, never merged into one "correct answer."
- **Event-level structure**: a week of life is first broken down into individual events — each with an ID, a date, evidence, and emotion annotations (explicitly expressed vs. inferred, kept separate). Missing data is marked as missing, never invented; "not recorded" does not mean "did not happen."

In one line: memory-layer tools let AIs remember you; Life Archive lets several AIs watch each other while they archive you.

## The four roles (replaceable)

Roles are abstract; the reference implementations in parentheses can be swapped for any comparable model:

| Role | Responsibility | Reference implementation |
|---|---|---|
| Orchestrator AI | Collection, scheduling, privacy filtering, classifier calls, verification, digest, presentation, operations | Muse |
| Classifier model | Classification, deduplication, merge suggestions, and timeline organization over de-identified summaries | Qwen Flash / Plus |
| Writer AI | Weekly journal and nine-dimension self-observation | ChatGPT |
| Reviewer AI | Blind independent analysis + cross-review | Gemini |

Key constraints: the classifier **only processes de-identified summaries after privacy filtering** and never sees raw text; the writer and reviewer work only from the event file and must not import details from their own conversational memory.

## Weekly rhythm

Every Monday, the previous complete ISO week (Monday to Sunday) is processed:

1. **Collection**: each AI writes the material from its own interactions with the user that is worth archiving into its own inbox directory.
2. **Preprocessing**: the orchestrator applies privacy filtering; the classifier classifies and deduplicates the de-identified summaries and suggests merges; the orchestrator verifies and decides, producing the structured event file.
3. **Writing and review**: the writer produces the weekly journal and self-observation from the event file; the reviewer blind-reviews the same events, then cross-reviews the journal.
4. **Digest and presentation**: the orchestrator combines the three parties' outputs, marks disagreements, syncs to the presentation layer; an operations report verifies the outputs actually landed.

See [docs/protocol.md](docs/protocol.md) for the detailed schedule and [docs/architecture.md](docs/architecture.md) for data flow and directory structure. (Docs are currently in Chinese; translations welcome.)

## Quick start

This is a protocol repository, not an out-of-the-box app. The minimal path:

1. Read [docs/protocol.md](docs/protocol.md) to understand the division of labor, the privacy checklist, and the event model.
2. Create the six directories from [docs/architecture.md](docs/architecture.md) in your own private storage (cloud drive or local folder).
3. Give the four templates in [prompts/](prompts/) to the corresponding AIs and fill in the placeholders.
4. Rehearse one week with fictional data first: [examples/fictional-week/](examples/fictional-week/) is a complete example (person and events entirely fictional) — follow its format to produce your own first week.
5. Field definitions for events, manifests, and run ledgers are in [schemas/](schemas/).

## Repository layout

```
.
├── README.md                  # Chinese README
├── README.en.md               # This file
├── LICENSE                    # MIT
├── docs/
│   ├── protocol.md            # Protocol: roles, weekly rhythm, event model, privacy & budget rules
│   └── architecture.md        # Architecture: data flow, directories, files-as-interface
├── prompts/
│   ├── classifier.md          # Classifier prompt template
│   ├── weekly-writer.md       # Writer AI (journal + self-observation) prompt template
│   ├── blind-reviewer.md      # Reviewer AI blind-review prompt template
│   └── cross-review.md        # Reviewer AI cross-review prompt template
├── schemas/
│   ├── event.schema.json      # Event field definitions
│   ├── manifest.schema.json   # Weekly output manifest definitions
│   └── run-ledger.schema.json # Run ledger definitions
└── examples/
    └── fictional-week/        # Fully fictional example week
        ├── events.json
        ├── weekly-journal.md
        ├── self-observation.md
        └── manifest.json
```

## Privacy principles

- **Private by default**: archive files are never shared or published; this repository contains only the protocol and a fictional example.
- **Summaries only, never raw text**: what goes to the classifier is always a de-identified summary. Real names, contact details, precise addresses, credentials, subscription links, device serial numbers, and identifiable third-party information never enter any model call.
- **Production and test data strictly separated**: rehearsal data never enters the real weekly journal, trends, or presentation layer.
- **No fabrication**: no invented facts, emotions, or motives; no psychological diagnosis; no numeric scoring. Missing items are marked missing, not ghost-written.
- **Budget caps**: classifier calls have weekly/monthly budget caps; hitting a cap degrades gracefully to orchestrator-only processing. Unverified costs are recorded as "to be reconciled," never invented.

See the privacy-filtering section of [docs/protocol.md](docs/protocol.md) for the full checklist.

## License

MIT, see [LICENSE](LICENSE).
