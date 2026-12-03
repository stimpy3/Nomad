"""Connects Crafter to the PPO library, and notes how each game ended.

Crafter uses an older interface; Stable-Baselines3 expects the "gymnasium" one.
The game, its rewards and its pictures are NOT changed here.
"""

import crafter
import crafter.constants
import gymnasium as gym
import numpy as np


class CrafterGym(gym.Env):
    def __init__(self, seed):
        self._seed = seed
        self._make(seed)
        self.observation_space = gym.spaces.Box(0, 255, (64, 64, 3), np.uint8)
        self.action_space = gym.spaces.Discrete(17)

    def _make(self, seed):
        self._env = crafter.Env(seed=seed)

    def reset(self, *, seed=None, options=None):
        super().reset(seed=seed)
        if seed is not None and seed != self._seed:
            self._seed = seed
            self._make(seed)
        obs = self._env.reset()
        self._reward = 0.0
        self._steps = 0
        # Habits we want to compare between agents.
        self._habits = dict(tables_placed=0, extra_tables=0, saplings_placed=0,
                            night_steps=0, night_sleep_steps=0, day_sleep_steps=0)
        return obs, {}

    def step(self, action):
        name = crafter.constants.actions[int(action)]
        player, world = self._env._player, self._env._world
        wood, sapling = player.inventory["wood"], player.inventory["sapling"]
        table_close = "table" in world.nearby(player.pos, 3)[0]
        obs, reward, done, info = self._env.step(int(action))
        habits = self._habits
        if name == "place_table" and player.inventory["wood"] < wood:
            habits["tables_placed"] += 1
            habits["extra_tables"] += int(table_close)
        if name == "place_plant" and player.inventory["sapling"] < sapling:
            habits["saplings_placed"] += 1
        night = world.daylight < 0.5
        habits["night_steps"] += int(night)
        if player.sleeping:
            habits["night_sleep_steps" if night else "day_sleep_steps"] += 1
        self._reward += reward
        self._steps += 1
        dead = info["discount"] == 0
        extra = {}
        if done:
            extra["game"] = {
                "reward": round(float(self._reward), 2),
                "steps": self._steps,
                "achievements": sorted(
                    name for name, n in info["achievements"].items() if n > 0),
                "died": bool(dead),
                "ending": self._ending(info) if dead else ["time limit"],
                "habits": dict(self._habits),
            }
        return obs, float(reward), bool(dead), bool(done and not dead), extra

    def _ending(self, info):
        """Likely reasons for a death, judged from the final moment."""
        player = self._env._player
        world = self._env._world
        if world[player.pos][0] == "lava":
            return ["lava"]
        reasons = []
        for item, label in [("food", "no food"), ("drink", "no water"),
                            ("energy", "no energy")]:
            if info["inventory"][item] <= 0:
                reasons.append(label)
        _, nearby = world.nearby(player.pos, 2)
        names = {type(obj).__name__ for obj in nearby}
        for name, label in [("Zombie", "zombie close"),
                            ("Skeleton", "skeleton close"),
                            ("Arrow", "arrow close")]:
            if name in names:
                reasons.append(label)
        if player.sleeping:
            reasons.append("was asleep")
        return reasons or ["unclear"]
