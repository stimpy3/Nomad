# Nomad Project Log

A step-by-step record of what we did, so it can be traced later.
Related notes: [sohan-experience.md](sohan-experience.md)

## Steps done so far (3 December 2026)

1. Cloned the repository to the Desktop. It contained only the README.
2. Researched Crafter and published scores.
3. Created a private Python 3.11 environment (`.venv`) and installed Crafter 1.8.3 and pygame 2.6.1.
   - The first install failed with a Windows text-encoding error. Fix: set `$env:PYTHONUTF8 = "1"` before installing.
4. Added `requirements.txt` and `.gitignore`, committed and pushed them (commit `9d9ce43`).
5. Played the game by hand and wrote down what was learned.
6. Wrote `random_agent.py` and ran 100 games. Results are in `results/random_baseline.json`.
7. Compared the random agent with human play.
8. Decided that PPO is the first learning agent. **Not built yet.**

## Results so far

| Measure | Random (100 games) | Sohan (9 games, `--wait True`) |
|---|---|---|
| Average reward | 1.67 | 7.77 |
| Steps survived | 174 | 252 |
| Crafter score | 1.63% | 11.52% |

## Reward and penalties right now

This is Crafter's built-in reward. We have not changed it.

| Event | Reward |
|---|---|
| An achievement unlocked for the first time in a game (22 exist) | +1 |
| Health goes up | +0.1 per point |
| Health goes down | -0.1 per point |

If two achievements unlock on the very same step, the reward is still only +1.

A game ends when the agent dies, or after 10,000 steps (the default limit).

## What is NOT rewarded or penalised directly

- Staying alive for another step
- Dying (no extra penalty beyond the health lost)
- Repeating an achievement already unlocked in that game
- Collecting more of the same resource
- Food, drink and energy levels (they matter only once they change health)
- Walking and exploring
- Placing or crafting things beyond the first-time achievement
- Wasted or useless button presses
- Following a tip or an instruction

Decision: no survival bonus for now. Survival time is measured, not rewarded.
Possible later experiment: normal reward against normal reward plus a tiny survival bonus.

## What the agent sees

- A 64 x 64 colour picture, which includes the status and inventory icons
- 17 possible buttons

## Computer

| Part | Spec |
|---|---|
| Processor | AMD Ryzen 7 7445HS, 6 cores, 12 threads |
| Graphics | NVIDIA RTX 3050 Laptop, 6 GB |
| Memory | About 15 GB |
| Free disk | About 144 GB |

Measured game speed: about 200 steps per second (one game, random buttons, no learning).

Training may also be done on Kaggle (about 30 GPU hours per week according to third-party sources; check the profile page).

## What the later steps should add to PPO

These are expected benefits, not tested results. Add one at a time and compare each with plain PPO.

| Later step | Expected benefit |
|---|---|
| LLM planner | Sets priorities, such as "food is low, find a cow", and breaks goals into steps |
| Sohan's tips | Teaches things luck rarely finds, such as "make a stone pickaxe before looking for iron" |
| Vision-language model | Describes the screen in words, so the planner knows what is nearby |
| World model | Predicts what an action will lead to, so it can learn from imagined play and need fewer real steps |
| Memory | Remembers where water, tables and trees were |
| Instructions | Lets us give it a goal, such as "collect stone" |
| Second environment | Tests whether it learned general skills or only Crafter |

## PPO: how it was built

9. Installed PyTorch 2.11.0 (GPU version), Stable-Baselines3 2.9.2 and Gymnasium 1.4.0.
10. Wrote `crafter_env.py` (connects Crafter to PPO and notes how games end), `train_ppo.py` (training and testing) and `report.py` (results report).
11. Ran a short test (65,536 steps, 5.3 minutes, about 205 steps per second). It confirmed the pipeline works; it is too short to judge the agent. See `results/test/report.md`.
12. Ran 1 million steps (1,015,808 actually collected), `results/ppo_1m`. It took 147 minutes, about 115 steps per second, slower than the short test. Then tested the trained agent on 100 games.

## PPO results (one run, one seed)

| Measure | Random (100) | PPO, all training games | PPO, test after training (100) | Sohan (9) |
|---|---|---|---|---|
| Average reward | 1.67 | 4.88 | 7.28 | 7.77 |
| Achievements per game | 2.59 | 5.79 | 8.20 | 8.67 |
| Steps survived | 174 | 187 | 207 | 252 |
| Crafter score (%) | 1.63 | 7.08 | 10.30 | 11.52 |

"All training games" (games up to 1 million steps) is the number to compare with published scores. Sohan played with `--wait True`.

### Did well (half of test games or more)

wake_up 96, collect_sapling 96, collect_wood 95, place_plant 93, place_table 91, make_wood_sword 71, make_wood_pickaxe 67, collect_drink 53 (all %)

### Did badly

- eat_cow 48, defeat_zombie 45: under half
- collect_stone 28, place_stone 26, collect_coal 9
- make_stone_pickaxe 1, place_furnace 1
- Never in test games: stone sword, iron, iron tools, diamond, eat_plant, defeat_skeleton

### How test games ended (likely reasons, judged from the final moment; can overlap)

Zombie close 80%, no water 20%, no food 13%, arrow close 10%, skeleton close 5%, unclear 4%, no energy 2%, asleep 2%.

### Ideas for the next version

| Weakness seen | Idea to try |
|---|---|
| Collects stone but rarely makes a stone pickaxe | Planner or tip: after stone, take wood back to the table |
| Zombies nearby at most deaths | Tip: make a sword early, retreat or wall in when health is low |
| Water and food run out in some games | Planner that checks the meters first |
| One picture at a time, no memory | Give it memory of recent pictures or places |

We did not write the neural network or the PPO math ourselves. Both come from Stable-Baselines3. We wrote the connection, the settings, the recording and the report.

## The pipeline

Crafter picture -> CNN -> 17 button chances and a reward guess -> button press -> new picture and reward -> store -> after 16,384 steps, PPO updates the network -> repeat

## The neural network

Type: convolutional neural network (CNN), the "Nature CNN", Stable-Baselines3 `CnnPolicy`. 609,970 trainable numbers. The full printout is in `results/ppo_1m/network.txt`.

| Layer | What it does |
|---|---|
| Input | 64 x 64 colour picture, pixel values scaled to 0-1 |
| Convolution 1 | 32 filters, 8 x 8, step 4 |
| Convolution 2 | 64 filters, 4 x 4, step 2 |
| Convolution 3 | 64 filters, 3 x 3, step 1 |
| Fully connected | 1024 numbers in, 512 out |
| Policy output | 17 numbers, one per button |
| Critic output | 1 number, the expected reward |

The first four layers are shared by the policy and the critic.

## How it recognises pictures

Each filter slides across the picture and responds to a small pattern. Early layers tend to pick up colours and edges, later ones combinations of them. Nobody labels "tree" or "zombie"; the filters are adjusted only by what helps get reward and predict it.

It sees one picture at a time and has no memory of earlier ones.

## Pictures per second

One game step is one picture. With 8 games in parallel and learning time included: about 205 per second in the short test, and about 115 per second averaged over the full run.

## Training settings

| Setting | Value |
|---|---|
| Games in parallel | 8 |
| Steps per game before each update | 2048 |
| Batch size | 512 |
| Passes over each batch | 4 |
| Learning rate | 0.0003 |
| Discount (gamma) | 0.99 |
| GAE lambda | 0.95 |
| Clip range | 0.2 |
| Curiosity bonus (entropy) | 0.01 |

These settings were chosen once and not tuned.

## Where things are stored

| What | Where |
|---|---|
| Recent pictures | RAM only, overwritten after each update |
| One line per training game | `results/<run>/train_games.jsonl` |
| One line per test game | `results/<run>/eval_games.jsonl` |
| Saved models (not uploaded to GitHub) | `results/<run>/model.zip` and `checkpoints/` |
| Report of strengths and weaknesses | `results/<run>/report.md` |

## Watching PPO play (`watch_ppo.py`, 5 games)

| Game | Achievements | Steps | Likely reason it ended |
|---|---|---|---|
| 1 | 11 | 155 | Zombie close |
| 2 | 7 | 291 | No food, zombie close |
| 3 | 9 | 185 | Zombie close |
| 4 | 3 | 177 | Zombie close |
| 5 | 12 | 219 | Zombie close |

Average: 8.4 achievements, about 205 steps.

### PPO's visible mistakes (Sohan's observations), with likely causes and tips to try

The causes are explanations that fit the reward and network design; they have not been tested.

| Observed | Likely cause | Tip to try |
|---|---|---|
| Sleeps at random times, does not sleep at night | No reward for sleeping at the right time; `wake_up` pays only once per game | At night: eat, drink, shelter, then sleep |
| Plants saplings as soon as it spawns, then forgets them | Collecting and planting are quick +1 rewards; no memory of the plant | Plant only in a protected place you can return to |
| Makes a second table 2-3 blocks from the first | No penalty for waste; no memory of the table; buttons are picked by chance | If a table is close, use it |
| Makes a furnace, then goes back to collecting wood | No plan for what the furnace is for | After a furnace, work toward iron tools |
| Ignores zombies until close, takes hits before fighting | Danger costs reward only once hit | Deal with or avoid zombies early |
| Weak against mobs | Reacts late | Make a sword first; wall in when health is low |
| Struggles or repeats useless presses when no tree is in view, or on stone and bare grass | No memory and no reward for exploring; no penalty for useless presses | Explore in one direction until something useful appears |
| Gets stuck on a stone patch | Without a pickaxe stone blocks the way; no memory of dead ends | Go around, or make a pickaxe first |

### Zombie "breathing room" quirk

Sohan saw that game 2 lasted longest (291 steps, but only 7 achievements) because zombies got stuck and the agent stood still.

Checked in Crafter's code: a zombie has no path finding. It steps straight toward the player. If the player is in a straight line behind a single block, the zombie mostly stands there; it only gets free when it makes an occasional random move or the player moves.

Decision to consider: do not teach this as a tip or reward it. It only works because of this game's simple zombie movement and would not carry over to a second environment. Record it when it explains a long survival. Normal shelter-building is a more general skill.

## How the pieces of Nomad fit together

### Components and their jobs

| Component | What information it receives | What it does |
|---|---|---|
| Game / environment | Actions from Nomad | Shows the game, carries out actions and gives rewards |
| Observation | Current game screen | Provides the picture Nomad needs to understand |
| CNN | Picture pixels | Extracts useful visual patterns and turns them into numbers (features) |
| Actor | The CNN's features | Calculates probabilities for the possible actions, such as move left, move right, do or sleep |
| Critic | The CNN's features | Estimates how much future reward Nomad can expect from here |
| PPO | Actions, rewards, the Critic's estimates and the Actor's probabilities | Works out how good or bad the actions were and how the network's weights should change |
| Optimizer (Adam, the Stable-Baselines3 default) | Gradients calculated during training | Actually changes the network's weights |

### What PPO does

| PPO's job | What it does |
|---|---|
| Collect experience | Stores pictures, actions taken, rewards received and the Critic's predictions |
| Calculate return | Adds up the discounted future reward; sooner rewards count more |
| Calculate advantage | Compares what happened with what the Critic expected: better or worse? |
| Update Actor | Encourages actions that did better than expected and discourages those that did worse |
| Update Critic | Improves its prediction of future reward |
| Update CNN | Improves the visual features that help the Actor and Critic |
| Clipping | Stops the policy changing too much in one update |

### How everything connects

1. The game gives a picture.
2. The CNN extracts visual features.
3. The Actor gives action probabilities and an action is chosen. The Critic estimates the expected future reward.
4. The game carries out the action and returns the next picture and a reward.
5. PPO calculates returns, advantages and losses.
6. The optimizer updates the weights, so the CNN, Actor and Critic improve.
7. This repeats across many game experiences.

### The distinction to remember

- CNN: what visual information can I extract?
- Actor: what action should I take?
- Critic: how much future reward do I expect?
- PPO: how should I learn from my experience?
- Optimizer: actually change the weights.

When playing after training, Nomad mainly needs the CNN and the Actor. PPO and the Critic are needed for training.

## Experiment 2: does memory help? (set up 3 December 2026, not run yet)

Plain PPO against Recurrent PPO (`sb3-contrib` 2.9.2): CNN -> LSTM (256, shared) -> actor and critic. Same game, reward, 1 million steps and training settings. The network design is the only intended change (the LSTM also changes the network size).

- Run on Kaggle with `kaggle/nomad_memory.ipynb` (built by `kaggle/make_notebook.py`).
- Today: memory, seed 0. Then repeat: seeds 1 and 2, both methods. Plain seed 0 should be rerun on Kaggle too, so every run uses the same machine.
- Compare mean and spread across seeds, not a single run.
- Local test of the memory version: it runs, at about 112 steps per second (too short to judge the agent).

### Plain PPO baseline habits (saved laptop model, 100 new test games, `results/ppo_1m_habits`)

| Habit | Value |
|---|---|
| Tables placed per game | 2.33 |
| Extra tables (one already within 3 tiles) per game | 0.46 |
| Saplings planted per game | 2.03 |
| Share of night spent asleep (%) | 0.4 (night means daylight below 0.5) |
| Daytime steps asleep per game | 14.6 |
| Average reward / achievements / steps | 7.24 / 8.15 / 208 |
| Crafter score over these 100 games (%) | 11.96 |

The same model scored 10.30% in its first 100 test games. So test scores move by more than a point from chance alone, and small differences between methods mean little.

## How memory (LSTM) works

A normal CNN does not remember earlier pictures. An LSTM gives the network a way to carry information forward.

### How it might help Nomad (not yet tested)

| Problem | Possible help |
|---|---|
| Forgotten saplings | Remember something seen earlier |
| Double tables | Remember that it already built a table |
| Getting stuck | Remember recent observations and perhaps recognise that it keeps repeating something unsuccessful |

To remember its own actions, the LSTM has to infer them from the pictures: our setup feeds it only picture features, not the previous button or reward.

### The three gates

| Gate | What it decides | Illustration |
|---|---|---|
| Forget gate | What old information to discard | Forget an old location that is no longer useful |
| Input gate | What new information to store | Remember that a sapling was seen nearby |
| Output gate | What from memory to use now | Use the sapling information when deciding where to move |

The illustrations are simplified. The gates work on numbers, not named things.

### Flow

Picture 1 -> CNN extracts features -> LSTM updates memory
Picture 2 -> CNN extracts new features -> LSTM combines them with old memory -> Actor and Critic decide using current and remembered information

### How it learns what to remember

Nobody tells it what to remember.

1. At the start the LSTM has no useful memory behaviour.
2. It processes sequences of game observations.
3. PPO judges the resulting actions using rewards and advantages.
4. Backpropagation and the optimizer update the LSTM's weights too.

### Weights and temporary memory are different

| Thing | Purpose | Lifetime |
|---|---|---|
| Weights | Learned: how to remember, forget and use information | Saved in the model file |
| Cell state (C) | Longer-running memory across game steps | Temporary, empty at the start of each game |
| Hidden state (H) | The currently useful information, passed to the next layer and the next step | Temporary, empty at the start of each game |

### Nomad's parts

| Part | What it is |
|---|---|
| CNN | Neural network layers that process the picture and extract visual features |
| LSTM (memory version) | Neural network layer that carries information across steps |
| Actor | Has its own learned weights and outputs action probabilities. In our code it is one output layer on top of the shared CNN (and LSTM) |
| Critic | Has its own learned weights and predicts expected future reward. Also one output layer on the same shared base |
| PPO | The training algorithm: defines the objective used to update all of these weights through backpropagation and an optimizer |

The Actor and Critic are not predefined rules. They learn by adjusting their weights during training.

## Not done yet

- Repeat PPO with other seeds to see how much the score varies
- Language model, vision-language model, world model, second environment
