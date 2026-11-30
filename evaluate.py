#!/usr/bin/env python3
"""Evaluate TutorMelayu datasets before/after, honestly and reproducibly.

Metrics (computed from the files, nothing hand-written):
- n: number of examples
- unique_instructions: distinct instructions (lowercased, stripped)
- duplicate_rate: 1 - unique/n
- avg_output_words / min_output_words: answer length in words
- short_answers: answers under 10 words
- has_system_prompt: share of rows with a non-empty system field
- has_difficulty: share of rows with a difficulty label
- topic_balance: min/max share across the 6 categories (worst topic share)
- language_coverage: number of distinct languages
- avg_instruction_words: prompt length

Run: python3 evaluate.py  -> prints table, writes data/evaluation.json
"""
import json, math, os
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")


def load(name):
    rows = []
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def words(s):
    return len(s.split())


def metrics(rows):
    n = len(rows)
    instr = [r["instruction"].strip().lower() for r in rows]
    uniq = len(set(instr))
    outs = [r["output"] for r in rows]
    topics = Counter(r["category"] for r in rows)
    shares = [c / n for c in topics.values()]
    return {
        "n": n,
        "unique_instructions": uniq,
        "duplicate_rate": round(1 - uniq / n, 3),
        "avg_output_words": round(sum(words(o) for o in outs) / n, 1),
        "min_output_words": min(words(o) for o in outs),
        "short_answers_lt10_words": sum(1 for o in outs if words(o) < 10),
        "has_system_prompt_pct": round(100 * sum(1 for r in rows if r.get("system")) / n, 1),
        "has_difficulty_pct": round(100 * sum(1 for r in rows if r.get("difficulty")) / n, 1),
        "topic_counts": dict(sorted(topics.items())),
        "min_topic_share_pct": round(100 * min(shares), 1),
        "max_topic_share_pct": round(100 * max(shares), 1),
        "languages": sorted({r["language"] for r in rows}),
        "avg_instruction_words": round(sum(words(r["instruction"]) for r in rows) / n, 1),
    }


def main():
    before = metrics(load("original_dataset.jsonl"))
    after = metrics(load("improved_dataset.jsonl"))
    result = {"before": before, "after": after}
    with open(os.path.join(DATA, "evaluation.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    keys = ["n", "unique_instructions", "duplicate_rate", "avg_output_words",
            "min_output_words", "short_answers_lt10_words", "has_system_prompt_pct",
            "has_difficulty_pct", "min_topic_share_pct", "max_topic_share_pct",
            "avg_instruction_words"]
    print(f"{'metric':<28}{'before':>10}{'after':>10}")
    for k in keys:
        print(f"{k:<28}{str(before[k]):>10}{str(after[k]):>10}")
    print("languages before:", before["languages"], " after:", after["languages"])
    print("topics before:", before["topic_counts"])
    print("topics after: ", after["topic_counts"])
    print("Wrote data/evaluation.json")


if __name__ == "__main__":
    main()
