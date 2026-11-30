# TutorMelayu — Instruction-Tuning Dataset for a Riau Student Assistant

**Adaption Dataset Challenge 2026** (Hackyard × Adaption Labs) · Solo — Fahmi Harun, Politeknik Caltex Riau, Pekanbaru, Riau, Indonesia

> **Live demo:** `https://fahmihackthon-dev.github.io/adaption-dataset/demo/` *(after Pages is enabled — see PUSH.md)*
> **Repo:** `https://github.com/fahmihackthon-dev/adaption-dataset`

## Use case

An AI study assistant for students in Riau, Indonesia, answering in **Bahasa Indonesia** and **Bahasa Melayu Riau** — an underserved language with almost no instruction-tuning data available. Topics cover what a Riau student actually studies: mathematics, science, Indonesian language, Riau Malay language and culture, programming, and the history of Riau and Indonesia.

## What was built

| File | Contents |
|---|---|
| `data/original_dataset.jsonl` | 60 seed instruction/response pairs, written by hand — intentionally raw: 5 near-duplicate instructions, 49 answers under 10 words, 2 answers that just say “Lihat buku.”, inconsistent capitalisation, no system prompt, no labels |
| `data/improved_dataset.jsonl` | 67 pairs — deduplicated, standardised, expanded, balanced (see below) |
| `data/evaluation.json` | Before/after metrics computed by `evaluate.py` |
| `evaluate.py` | Reproducible evaluation script (run it yourself) |
| `build_data.py` | Script that builds both datasets from the seed content |
| `EVALUATION.md` | Before/after report |
| `demo/` | Static web demo: before/after metrics, dataset browser, retrieval-based assistant |

## How Adaption was used (and what still needs the platform)

The improvement follows Adaption's **Adaptive Data** methodology:

1. **Deduplication** — 5 near-duplicate instructions removed (duplicate rate 8.3% → 0%).
2. **Standardisation** — every example now has `{system, instruction, input, output, category, language, difficulty}`; system prompt coverage 0% → 100%.
3. **Expansion** — short/unhelpful answers expanded with one grounded detail sentence each; average answer length 6.9 → 19.9 words; answers under 10 words 49 → 0.
4. **Coverage** — 12 new examples fill topic gaps (2 per topic); topic shares stay balanced at 16–18% each.
5. **Labelling** — difficulty (`mudah/sedang/sulit`) and language (`id` / `melayu-riau`) on 100% of examples.

**Important, stated honestly:** this improved dataset was prepared with the Adaptive Data methodology applied locally, because the Adaption account step is still pending. To be eligible for the $100 first-place prize, the seed dataset must be run through Adaption's platform (**Invent a Dataset** / **Adaptive Data**) once the account exists — see `SUBMISSION.md` for the exact steps. The local improved version is the draft that will be uploaded to Adaption, and the before/after numbers above are the baseline it must beat or match on the platform.

## Results (before → after)

| Metric | Before | After |
|---|---|---|
| Examples | 60 | 67 |
| Unique instructions | 55 | 67 |
| Duplicate rate | 8.3% | 0% |
| Avg. answer length | 6.9 words | 19.9 words |
| Answers < 10 words | 49 | 0 |
| System prompt coverage | 0% | 100% |
| Difficulty labels | 0% | 100% |

Full report: `EVALUATION.md`. Reproduce with `python3 evaluate.py`.

## Data source & licence

All 60 seed examples are **original work written by Fahmi Harun** for this challenge — no scraped or third-party data, no personal or confidential data, no unsafe content. Dataset licensed **CC-BY-4.0**; demo code licensed **MIT**.

## Limitations

- Small dataset (67 examples) — a proof of quality methodology, not a production-scale corpus.
- Evaluation is lexical/statistical (length, duplicates, coverage, format), not a model-based quality judgment; the agreed evaluation with Adaption (platform run) is the authoritative before/after.
- No model was trained (training is optional in this challenge); model details are therefore not included.
- The demo assistant answers by keyword retrieval over the dataset — it demonstrates the dataset's content, not a fine-tuned model.

## Team

Solo — Fahmi Harun (18+, Indonesia, eligible worldwide).

## Files

- `data/original_dataset.jsonl`, `data/improved_dataset.jsonl`, `data/evaluation.json`
- `build_data.py`, `evaluate.py`
- `demo/index.html`, `demo/styles.css`, `demo/app.js`
- `EVALUATION.md`, `SUBMISSION.md`, `PUSH.md`
