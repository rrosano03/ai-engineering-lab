# Redactions and changes

This folder holds the submitted package. File names, folders and content are unchanged, so the scripts still find their inputs.

## Changed files

| File | Change | Occurrences |
|---|---|---|
| — | No submitted file was edited. | 0 |

All copied files were read in full before publication. For the 4 files in `prompts/finais/`, a script confirmed that each one equals its template in `prompts/` with `dados/pacote_dados_llm.md` substituted for `{{PACOTE_DE_DADOS}}`. For `dados/vendas_2025.csv` (11,158 synthetic rows), the header, a sample of rows and every distinct value of the text columns were checked. It holds store codes, city names, product types and payment methods, and no personal data.

The copied tree was searched case-insensitively for the author's names, `/Users/`, `@`, `sk-`, `api_key` and `token=`, and nothing matched. The paths `/home/claude/juiz/` in `avaliacao/rubrica_avaliacao.md` were kept: they are sandbox paths in the agent environment where the judge ran, not paths on the author's machine.

Nothing was edited, so every metric computed from these files is identical to the submission.

## Omitted

| File | Reason |
|---|---|
| `README.md` (Portuguese) | Contains the author's full legal name and the course provider's name. Its content (overview, results table, run commands) is covered by the English `../README.md`. |
| `relatorio/Relatorio_MicroCapstone_M2D2.pdf` | Original PDF reports are not published (see `docs/conventions.md`). It also has the author's full legal name in every page footer. Cited as "original submission, p. N" and available on request. |

## Added

| File | Reason |
|---|---|
| `requirements.txt` | The package names its dependencies only in the omitted README, and that list leaves out `numpy`. This file lists the third-party imports of `scripts/*.py`, plus `tabulate` (needed by `pandas.DataFrame.to_markdown`). The versions are the ones tested on 2 Dec 2026 with Python 3.12.13; the submission did not record its own. |
| `REDACTIONS.md` | This file. |

## Provenance

The author keeps the course ZIP unmodified. The files above were copied from it without changes.

- SHA-256: `cfa2f090068f2edef500ee697216564d99f803afae618741de56a46b18c5a0d3`
