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

See [docs/protocol.en.md](docs/protocol.en.md) for the detailed schedule and readiness gates, and [docs/architecture.en.md](docs/architecture.en.md) for data flow and directory structure.

## Quick start (no specific AI required)

This is a protocol repository, not an out-of-the-box app. All four roles are abstract: orchestration, classification, writing, and review can be played by any AI product, a local model, or even you pasting prompts manually; storage can be any private cloud drive, local folder, or encrypted volume. The minimal path:

1. Read [docs/protocol.en.md](docs/protocol.en.md) for the division of labor, privacy checklist, event model, and readiness gates.
2. Create the six directories from [docs/architecture.en.md](docs/architecture.en.md) in your own private storage, all set to private.
3. Give the six templates in [prompts/](prompts/) (collector / orchestrator / classifier / weekly-writer / blind-reviewer / cross-review) to whichever AIs play those roles and fill in the placeholders. No automation scheduler is required: trigger each stage manually every Monday in the protocol's order — files on disk are the handoff.
4. Rehearse one week with fictional data first: [examples/fictional-week/](examples/fictional-week/) is a complete example (person and events entirely fictional, including blind review, cross-review, digest, and run ledger) — follow its format to produce your own first week.
5. Field definitions are in [schemas/](schemas/); run `python scripts/validate.py` (needs `pip install jsonschema`) to validate your output.

One limitation up front: multi-model blind review can reduce single-model bias, but cannot guarantee objectively correct conclusions (see protocol §11 in the English edition).

## Repository layout

```
.
├── README.md / README.en.md
├── CHANGELOG.md / CONTRIBUTING.md / SECURITY.md / LICENSE
├── docs/        # protocol & architecture (Chinese + English)
├── prompts/     # six role prompt templates
├── schemas/     # event / weekly-events / manifest / run-ledger
├── scripts/validate.py   # validator (also run in CI)
├── tests/       # intentionally-invalid fixture
└── examples/fictional-week/  # fully fictional complete example week
```

## Privacy principles

- **Private by default**: archive files are never shared or published; this repository contains only the protocol and a fictional example.
- **Summaries only, never raw text**: what goes to the classifier is always a de-identified summary. Real names, contact details, precise addresses, credentials, subscription links, device serial numbers, and identifiable third-party information never enter any model call.
- **Production and test data strictly separated**: rehearsal data never enters the real weekly journal, trends, or presentation layer.
- **No fabrication**: no invented facts, emotions, or motives; no psychological diagnosis; no numeric scoring. Missing items are marked missing, not ghost-written.
- **Budget caps**: classifier calls have weekly/monthly budget caps; hitting a cap degrades gracefully to orchestrator-only processing. Unverified costs are recorded as "to be reconciled," never invented.

See the privacy-filtering section of [docs/protocol.en.md](docs/protocol.en.md) for the full checklist, and [SECURITY.md](SECURITY.md) for the boundary between protocol protection and technical enforcement.

## License

MIT, see [LICENSE](LICENSE).
