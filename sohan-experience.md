# Sohan's Experience Playing Crafter

Date: 3 December 2026

## What I discovered

- You can't walk across stones. You have to break them first.
- To hit zombies, you have to face them.
- You have to upgrade your tools as soon as possible.
- You have to sleep. Make sure you sleep at night.
- Slaying zombies is not our main goal.
- I can make a house to protect myself when my health is low.
- I need to keep track of food, because running out takes away my health.

## My night strategy

The day and night cycle is short, so:

1. Find wood fast.
2. Find a patch of stone, burrow inside and hide at night so monsters can't get me.
3. Sleep there.
4. Wake up when there are fewer monsters and get back to work.

After learning this I reported reaching 14 achievements within 2 more games.

What I was bad at: I realised I had no food and water while I was sealed in. Fill up on both before hiding, and try to seal in next to water.

## My scores

From 9 finished games played with `--wait True` (the game waits for a key press). An unfinished tenth game is left out.

| Measure | Random agent (100 games) | Me (9 games) |
|---|---|---|
| Average reward | 1.67 | 7.77 |
| Achievements per game | 2.59 | 8.67 |
| Steps survived | 174 | 252 |
| Crafter score | 1.63% | 11.52% |

My best games unlocked 11 of 22 achievements (this happened twice). Across all 9 games I unlocked 14 different ones.

| Achievement | Games out of 9 |
|---|---|
| collect_wood, place_table, make_wood_pickaxe, make_wood_sword, collect_stone | 9 |
| collect_sapling | 6 |
| eat_cow, collect_coal | 5 |
| collect_drink, wake_up, defeat_zombie | 4 |
| place_furnace, place_stone | 2 |
| defeat_skeleton | 1 |

Never unlocked: place_plant, eat_plant, make_stone_pickaxe, make_stone_sword, collect_iron, make_iron_pickaxe, make_iron_sword, collect_diamond.

Nine games is a small sample, and waiting for key presses gave me time to think.

## Ideas for the agent

- It needs a reward signal.
- It should keep track of food and water.
- It should keep upgrading its items.
- We can give it tips, such as how to survive and how to fight.

## Notes for the agent

- Stone needs a pickaxe to break.
- Defeating a zombie is only 1 of the game's 22 achievements, but zombies still have to be handled to stay alive.
- The agent has to learn the same things: which way it is facing, what blocks its path, when to upgrade and when to sleep.
