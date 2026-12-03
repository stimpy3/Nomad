"""Train a PPO agent on Crafter, then test it and record what happened.

Short test:  .\\.venv\\Scripts\\python.exe train_ppo.py --name test --steps 50000 --eval-games 10
Full run:    .\\.venv\\Scripts\\python.exe train_ppo.py --name ppo_1m --steps 1000000
With memory: add  --memory   (Recurrent PPO: CNN -> LSTM -> actor and critic)
Test only:   --name <new> --eval-only <model.zip>
Continue:    add  --resume results/ppo_1m/checkpoints/<file>.zip
"""

import argparse
import json
import time
from pathlib import Path

import numpy as np
import torch
from sb3_contrib import RecurrentPPO
from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import BaseCallback, CallbackList, CheckpointCallback
from stable_baselines3.common.logger import configure
from stable_baselines3.common.utils import set_random_seed
from stable_baselines3.common.vec_env import SubprocVecEnv

from crafter_env import CrafterGym

# Our chosen training settings. Anything not listed is the library default.
SETTINGS = dict(
    learning_rate=3e-4,
    n_steps=2048,       # steps each game collects before learning
    batch_size=512,
    n_epochs=4,         # passes over each batch of experience
    gamma=0.99,         # how much later rewards count
    gae_lambda=0.95,
    clip_range=0.2,     # the "proximal" limit
    ent_coef=0.01,      # small bonus for staying curious
)


# The memory version: one LSTM shared by the actor and the critic.
MEMORY = dict(lstm_hidden_size=256, shared_lstm=True, enable_critic_lstm=False)


class RecordGames(BaseCallback):
    """Writes one line per finished training game."""

    def __init__(self, path):
        super().__init__()
        self.path = path

    def _on_step(self):
        for info in self.locals["infos"]:
            if "game" in info:
                row = {"train_step": self.num_timesteps, **info["game"]}
                with self.path.open("a", encoding="utf-8") as f:
                    f.write(json.dumps(row) + "\n")
        return True


def make_env(seed):
    return lambda: CrafterGym(seed)


def evaluate(model, games, path):
    """Play fresh worlds with the trained agent, without learning."""
    env = CrafterGym(seed=12345)
    set_random_seed(0)
    with path.open("w", encoding="utf-8") as f:
        for number in range(games):
            obs, _ = env.reset()
            done = False
            memory, new_game = None, np.ones(1, dtype=bool)  # memory starts empty
            while not done:
                action, memory = model.predict(
                    obs.copy(), state=memory, episode_start=new_game, deterministic=False)
                new_game = np.zeros(1, dtype=bool)
                obs, _, dead, timeout, info = env.step(action)
                done = dead or timeout
            f.write(json.dumps(info["game"]) + "\n")
            f.flush()
            if (number + 1) % 10 == 0:
                print(f"Tested {number + 1}/{games} games", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", required=True)
    parser.add_argument("--steps", type=int, default=1_000_000)
    parser.add_argument("--envs", type=int, default=8)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--eval-games", type=int, default=100)
    parser.add_argument("--resume")
    parser.add_argument("--memory", action="store_true")
    parser.add_argument("--eval-only")
    args = parser.parse_args()
    algorithm = RecurrentPPO if args.memory else PPO
    policy = "CnnLstmPolicy" if args.memory else "CnnPolicy"

    out = Path("results") / args.name
    out.mkdir(parents=True, exist_ok=True)
    if args.eval_only:
        evaluate(algorithm.load(args.eval_only, device="cpu"), args.eval_games,
                 out / "eval_games.jsonl")
        return
    if (out / "train_games.jsonl").exists() and not args.resume:
        raise SystemExit(f"{out} already has a run. Pick another --name.")

    set_random_seed(args.seed)
    env = SubprocVecEnv([make_env(args.seed * 1000 + i) for i in range(args.envs)])
    device = "cuda" if torch.cuda.is_available() else "cpu"

    if args.resume:
        model = algorithm.load(args.resume, env=env, device=device)
        remaining = max(0, args.steps - model.num_timesteps)
    else:
        model = algorithm(policy, env, seed=args.seed, device=device,
                          policy_kwargs=MEMORY if args.memory else None, **SETTINGS)
        remaining = args.steps
    model.set_logger(configure(str(out), ["stdout", "csv"]))

    (out / "network.txt").write_text(str(model.policy), encoding="utf-8")
    config = {
        "steps": args.steps, "games_in_parallel": args.envs, "seed": args.seed,
        "device": device, "policy": policy, "settings": SETTINGS,
        "memory": MEMORY if args.memory else None,
        "network_parameters": sum(p.numel() for p in model.policy.parameters()),
    }
    (out / "config.json").write_text(json.dumps(config, indent=2), encoding="utf-8")

    callbacks = CallbackList([
        RecordGames(out / "train_games.jsonl"),
        CheckpointCallback(save_freq=max(1, 100_000 // args.envs),
                           save_path=str(out / "checkpoints"), name_prefix="ppo"),
    ])
    start = time.time()
    before = model.num_timesteps
    model.learn(remaining, callback=callbacks, reset_num_timesteps=not args.resume)
    seconds = time.time() - start
    model.save(out / "model")
    env.close()

    done_steps = model.num_timesteps - before
    config.update(steps_done=model.num_timesteps, training_minutes=round(seconds / 60, 1),
                  steps_per_second=round(done_steps / seconds, 1))
    (out / "config.json").write_text(json.dumps(config, indent=2), encoding="utf-8")
    print(f"Training took {seconds / 60:.1f} minutes ({done_steps / seconds:.0f} steps/s)")

    evaluate(model, args.eval_games, out / "eval_games.jsonl")
    print("Done")


if __name__ == "__main__":
    main()
