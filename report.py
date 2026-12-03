"""Turn a training run into a readable report of what went well and badly.

Run:  .\\.venv\\Scripts\\python.exe report.py results/ppo_1m
"""

import json
import sys
from collections import Counter
from pathlib import Path

import crafter.constants
import numpy as np

from random_agent import crafter_score

NAMES = list(crafter.constants.achievements)


def load(path):
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def summarise(games):
    rates = {n: 100 * float(np.mean([n in g["achievements"] for g in games])) for n in NAMES}
    return {
        "games": len(games),
        "reward": float(np.mean([g["reward"] for g in games])),
        "steps": float(np.mean([g["steps"] for g in games])),
        "unlocked": float(np.mean([len(g["achievements"]) for g in games])),
        "score": crafter_score(np.array(list(rates.values()))),
        "rates": rates,
        "endings": Counter(r for g in games for r in g["ending"]),
    }


def main():
    run = Path(sys.argv[1])
    # PPO collects in blocks and can overshoot, so cut at the 1 million step budget.
    train = [g for g in load(run / "train_games.jsonl") if g["train_step"] <= 1_000_000]
    test = load(run / "eval_games.jsonl")
    tenth = max(1, len(train) // 10)
    columns = {
        "First 10% of training": summarise(train[:tenth]),
        "Last 10% of training": summarise(train[-tenth:]),
        "All training games": summarise(train),
    }
    if test:
        columns["Test after training"] = summarise(test)

    lines = [f"# Results: {run.name}", ""]
    header = "| Measure | " + " | ".join(columns) + " |"
    rule = "|---" * (len(columns) + 1) + "|"
    lines += [header, rule]
    for label, key, fmt in [("Games", "games", "{}"), ("Average reward", "reward", "{:.2f}"),
                            ("Steps survived", "steps", "{:.0f}"),
                            ("Achievements per game", "unlocked", "{:.2f}"),
                            ("Crafter score (%)", "score", "{:.2f}")]:
        lines.append(f"| {label} | " + " | ".join(fmt.format(c[key]) for c in columns.values()) + " |")
    lines += ["", "The official Crafter score uses all training games (1 million step budget).",
              "", "## How often each achievement was unlocked (%)", "", header, rule]
    for name in NAMES:
        lines.append(f"| {name} | " + " | ".join(f"{c['rates'][name]:.1f}" for c in columns.values()) + " |")

    final = columns.get("Test after training", columns["Last 10% of training"])
    good = [n for n in NAMES if final["rates"][n] >= 50]
    weak = [n for n in NAMES if 0 < final["rates"][n] < 50]
    never = [n for n in NAMES if final["rates"][n] == 0]
    lines += ["", "## Where it did well and badly (final agent)", "",
              f"- Usually manages (half of games or more): {', '.join(good) or 'none'}",
              f"- Sometimes manages: {', '.join(weak) or 'none'}",
              f"- Never managed: {', '.join(never) or 'none'}",
              "", "## How games ended (final agent)", "",
              "Likely reasons judged from the final moment. One game can have several.", "",
              "| Reason | Share of games (%) |", "|---|---|"]
    for reason, count in final["endings"].most_common():
        lines.append(f"| {reason} | {100 * count / final['games']:.1f} |")

    (run / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
