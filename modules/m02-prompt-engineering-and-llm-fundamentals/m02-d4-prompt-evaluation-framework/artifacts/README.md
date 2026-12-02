# Artifacts

The eight submitted files are byte-identical to the submitted package and keep their original Portuguese names, so the script still finds them. Nothing was redacted. The only file added here is `prompts.en.md`.

| File | Content |
|---|---|
| `casos.json` | The 10 test cases (`id`, `categoria`, `gabarito` = gold label, `mensagem`) and prompt v1 (`system_v1`, `user_v1`) |
| `prompt_v2.txt` | Full text of prompt v2 |
| `resultados_v1.py`, `resultados_v2.py` | The model's answers, 30 per version, as `(case, run, fenced, raw_json)` tuples |
| `avaliar.py` | Evaluator: computes M1–M5 and writes `metricas_<version>.json` (standard library only) |
| `metricas_v1.json`, `metricas_v2.json` | Stored metrics: per run (`linhas`), per case (`resumo`) and overall (`total`) |
| `LEIA-ME.txt` | The package's original read-me (Portuguese) |
| `prompts.en.md` | English translation of both prompts (added for readability) |

**The answer files are transcriptions, not raw API logs.** The runs took place in an agent session, so no client code or request log exists.
- `resultados_v2.py` declares that its answers were transcribed literally.
- `resultados_v1.py` declares that the fields used by the metrics were transcribed literally. Where the justification feeds no metric, it is abbreviated; 24 of the 30 v1 records store it as `"x"`.
- `fenced = True` marks the 12 v1 answers that arrived inside a ```` ```json ```` code block. The stored string is the JSON without the fence.
