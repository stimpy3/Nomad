"""Random agent: presses random buttons in Crafter and records how it does.

This is the baseline. Any real agent we build has to beat these numbers.

Run:  .\\.venv\\Scripts\\python.exe random_agent.py
"""

import argparse
import json
from pathlib import Path

import crafter
import numpy as np


def play_one_game(env, rng):
    """Play until the agent dies or time runs out."""
    env.reset()
    total_reward = 0.0
    steps = 0
    done = False
    while not done:
        action = int(rng.integers(env.action_space.n))  # pick any button
        _, reward, done, info = env.step(action)
        total_reward += reward
        steps += 1
    return total_reward, steps, info["achievements"]


def crafter_score(success_rates):
    """Official score: a geometric mean of the success rates (in percent)."""
    return float(np.exp(np.mean(np.log(1 + success_rates))) - 1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--games", type=int, default=100)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--out", default="results/random_baseline.json")
    args = parser.parse_args()

    rng = np.random.default_rng(args.seed)
    env = crafter.Env(seed=args.seed)

    rewards, lengths, unlocked = [], [], []
    for game in range(1, args.games + 1):
        reward, steps, achievements = play_one_game(env, rng)
        rewards.append(reward)
        lengths.append(steps)
        unlocked.append({name: count > 0 for name, count in achievements.items()})
        if game % 10 == 0:
            print(f"Played {game}/{args.games} games")

    # For each achievement: in what percent of games was it unlocked?
    rates = {
        name: 100 * float(np.mean([game[name] for game in unlocked]))
        for name in unlocked[0]
    }
    summary = {
        "games": args.games,
        "seed": args.seed,
        "total_steps": int(sum(lengths)),
        "average_reward": float(np.mean(rewards)),
        "average_steps_survived": float(np.mean(lengths)),
        "crafter_score": crafter_score(np.array(list(rates.values()))),
        "success_rates_percent": rates,
    }

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print()
    print(f"Average reward:         {summary['average_reward']:.2f}")
    print(f"Average steps survived: {summary['average_steps_survived']:.0f}")
    print(f"Crafter score:          {summary['crafter_score']:.2f}%")
    print()
    print("How often each achievement was unlocked:")
    for name, rate in sorted(rates.items(), key=lambda item: -item[1]):
        print(f"  {name:<20} {rate:5.1f}%")
    print(f"\nSaved to {out}")


if __name__ == "__main__":
    main()
