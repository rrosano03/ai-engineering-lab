# Conventions

## Repository layout

```
ai-engineering-lab/
├── README.md                    # featured projects + one row per module
├── docs/                        # evidence levels, conventions, templates
└── modules/
    └── mNN-<module-slug>/
        ├── README.md            # one row per project in the module
        └── mNN-dK-<project-slug>/
            ├── README.md
            ├── artifacts/       # prompts, code, data and outputs as submitted
            └── diagrams/        # Mermaid sources
```

- `mNN` is the module number (`m01` … `m12`). `dK` is the course number inside the module, following the program's numbering. If a course has no project, its number is skipped and nothing is renumbered.
- A module capstone uses `mNN-capstone-<project-slug>`. When it has its own repository, the folder holds only a link card.
- Slugs are lowercase, use hyphens and describe the problem domain and the technique (`m02-d4-prompt-evaluation-framework`). Course codes never appear in slugs on their own.
- A project only gets `artifacts/` or `diagrams/` folders when it has something to put in them.

## When a project gets its own repository

A project gets its own repository when **either** of these is true:

1. It is a module capstone with substantial documentation or artifacts.
2. It is a scripted experiment (E3) with runnable code, automated tests or evaluation scripts, and stored results.

All other projects stay in this repository. A project with its own repository still gets a short link card in its module folder (see [`templates/link-card.md`](templates/link-card.md)), so every module index stays complete.

## Language

- All documentation is in English.
- Prompts, datasets and outputs that were evaluated in Portuguese are kept **in Portuguese, unchanged**. An English translation may sit next to them, labeled: *"Translation for readability. The evaluated prompt is the Portuguese original."*
- File names for new documentation are in English. File names of submitted artifacts are kept as submitted, so the code that references them still works.

## Numbers and sources

- Every reported number comes from the original submission or from a stored artifact, and its source is cited: *"Source: original submission, p. 12"* or a path such as `artifacts/metrics_v2.json`.
- No new metrics are computed and presented as original results. A number recomputed during documentation must match the source. If it does not, the stored artifact's value is used and the difference is explained in a note.
- Currency values stay in their original currency. Nothing is converted.
- Model names, providers and dates are recorded as they appear in the source.

## Honest framing

- Every README states its scenario type, how it was run and what was not done (see [evidence levels](evidence-levels.md)).
- Words such as *deployed*, *production* and *in use* appear only in E4 projects, and there they carry the "client-reported" qualifier when there is no evidence. A listed term is also allowed when it is explicitly negated (for example, "not deployed").
- Capabilities are named only when they are implemented. A system with no retrieval is not described as RAG. A system with no tools or agent loop is not described as an agent. Fine-tuning is mentioned only when a model was actually fine-tuned.
- Proposed architectures and next steps go under **Not implemented**.
- Observations added while preparing this portfolio are marked **Author's note (post-hoc)**. These are the author's own observations. They never change the original results.
- The portfolio's organization, English translation, documentation and audit were done with AI assistance (Claude), under the author's direction and review. This is stated once in each repository's README.

## Originals, privacy and redaction

- Original PDF reports, slide decks and certificates are not published. Documentation refers to them as *"original submission (available on request)"*.
- Before anything is published, every file is read in full and checked for secrets, personal data, client data and course material that needs permission.
- Every text change made to a submitted artifact (for example, replacing a person's or company's name) is listed in a `REDACTIONS.md` file next to the artifacts. The list gives the file, what was replaced and why, and confirms that the metrics computed from the artifact did not change.
- `.env` files and API keys are never committed. A secret scan runs before every commit.

## Adding a project

1. Create `modules/mNN-<module-slug>/mNN-dK-<project-slug>/`.
2. Copy [`templates/project-readme.md`](templates/project-readme.md) into it as `README.md` and fill it in.
3. Add the submitted artifacts under `artifacts/` and any diagrams under `diagrams/`.
4. Add one row to the module README.
5. For a new module, copy [`templates/module-readme.md`](templates/module-readme.md) and add one row to the root README.
