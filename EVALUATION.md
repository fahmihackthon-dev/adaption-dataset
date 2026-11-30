# EVALUATION — TutorMelayu, Before vs After

Method: `python3 evaluate.py` computes every number below directly from
`data/original_dataset.jsonl` and `data/improved_dataset.jsonl`. Nothing here
is hand-written. Reproduce with `python3 evaluate.py` (writes
`data/evaluation.json`).

## Summary table

| Metric | Before (original, 60) | After (improved, 67) | Change |
|---|---:|---:|---|
| Examples | 60 | 67 | +7 (+12 new, −5 duplicates removed) |
| Unique instructions | 55 | 67 | +12 |
| Duplicate rate | 8.3% | 0.0% | −8.3 pp |
| Avg. answer length | 6.9 words | 19.9 words | +13.0 words (+188%) |
| Shortest answer | 1 word (“96.”) | 11 words | — |
| Answers < 10 words | 49 | 0 | −49 |
| System prompt coverage | 0% | 100% | +100 pp |
| Difficulty labels | 0% | 100% | +100 pp |
| Topic share (min–max) | 16.7%–16.7% | 16.4%–17.9% | balanced |
| Languages | id, melayu-riau | id, melayu-riau | unchanged |
| Avg. instruction length | 5.7 words | 6.3 words | +0.6 |

## What changed and why

1. **Deduplication.** 5 near-duplicate instructions (pecahan ×2, fotosintesis ×2,
   pantun ×2, variabel ×2, kemerdekaan ×2) — one copy kept, the rest removed.
   Duplicate rate 8.3% → 0%.
2. **Answer expansion.** 49 answers were under 10 words, including two that
   just said “Lihat buku.” Every short/unhelpful answer was expanded with one
   grounded detail sentence (a worked step, a formula, an example, or the
   actual answer where the original dodged the question). Average answer
   length 6.9 → 19.9 words; shortest answer 1 → 11 words.
3. **Standardisation.** Every example now carries a system prompt
   (“Kamu TutorMelayu…”), plus `category`, `language`, and `difficulty`
   labels — coverage 0% → 100% on both.
4. **Coverage.** 12 new examples (2 per topic) fill gaps the seed left thin:
   percentages/discounts, floating ice, herbivore–carnivore–omnivore,
   verbs, sentence repair, respectful Malay greetings, the ruyung–sagu
   proverb, strings, a summation loop, the national anthem's composer, and
   the Strait of Malacca.
5. **Balance kept.** Topic shares stay within 16.4–17.9% — no topic dominates.

## What this evaluation does NOT claim

- These are dataset-quality metrics (length, uniqueness, coverage, format),
  not a measurement of how much better a model trained on the data would be.
- The authoritative before/after evaluation is the one run on Adaption's
  platform (Invent a Dataset / Adaptive Data) after the account is created —
  see `SUBMISSION.md`. These local numbers are the baseline that run must
  beat or match.
- No model was trained, so there are no model benchmark numbers to report.
