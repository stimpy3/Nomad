"""Watch the trained PPO agent play Crafter in a window.

Run:  .\\.venv\\Scripts\\python.exe watch_ppo.py --games 5
Keys: Space = pause, Up/Down = faster/slower, N = next game, Esc = quit
"""

import argparse
import random

import crafter.constants
import numpy as np
import pygame
from stable_baselines3 import PPO
from stable_baselines3.common.utils import set_random_seed

from crafter_env import CrafterGym

SIZE = 600


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="results/ppo_1m/model.zip")
    parser.add_argument("--games", type=int, default=5)
    parser.add_argument("--fps", type=int, default=5, help="game steps per second")
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()

    seed = random.randrange(1_000_000) if args.seed is None else args.seed
    set_random_seed(seed)
    model = PPO.load(args.model, device="cpu")
    env = CrafterGym(seed=seed)

    pygame.init()
    screen = pygame.display.set_mode((SIZE, SIZE))
    clock = pygame.time.Clock()
    fps, running = args.fps, True

    for number in range(1, args.games + 1):
        obs, _ = env.reset()
        print(f"\n=== Game {number} of {args.games} ===", flush=True)
        done, paused, skip, seen, info = False, False, False, set(), {}
        while running and not done and not skip:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_SPACE:
                        paused = not paused
                    elif event.key == pygame.K_UP:
                        fps = min(60, fps + 2)
                    elif event.key == pygame.K_DOWN:
                        fps = max(1, fps - 2)
                    elif event.key == pygame.K_n:
                        skip = True

            button = ""
            if not paused and running and not skip:
                action, _ = model.predict(obs.copy(), deterministic=False)
                obs, _, dead, timeout, info = env.step(action)
                done = dead or timeout
                button = crafter.constants.actions[int(action)]
                player = env._env._player
                for name, count in player.achievements.items():
                    if count > 0 and name not in seen:
                        seen.add(name)
                        print(f"Achievement ({len(seen)}/22): {name}", flush=True)

            frame = env._env.render((SIZE, SIZE))
            screen.blit(pygame.surfarray.make_surface(np.transpose(frame, (1, 0, 2))), (0, 0))
            pygame.display.flip()
            state = "PAUSED" if paused else button
            pygame.display.set_caption(f"PPO game {number}/{args.games}  |  {state}  |  speed {fps}")
            clock.tick(fps)

        if not running:
            break
        if done:
            game = info["game"]
            print(f"Game over after {game['steps']} steps. Achievements: "
                  f"{len(game['achievements'])}. Likely reason: {', '.join(game['ending'])}",
                  flush=True)
            pygame.time.wait(2000)

    pygame.quit()


if __name__ == "__main__":
    main()
