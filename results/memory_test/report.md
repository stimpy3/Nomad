# Results: memory_test

| Measure | First 10% of training | Last 10% of training | All training games | Test after training |
|---|---|---|---|---|
| Games | 18 | 18 | 188 | 5 |
| Average reward | 1.71 | 1.16 | 1.46 | 2.30 |
| Steps survived | 170 | 159 | 170 | 149 |
| Achievements per game | 2.67 | 2.06 | 2.38 | 3.20 |
| Crafter score (%) | 1.62 | 1.43 | 1.62 | 1.83 |

The official Crafter score uses all training games (1 million step budget).

## How often each achievement was unlocked (%)

| Measure | First 10% of training | Last 10% of training | All training games | Test after training |
|---|---|---|---|---|
| collect_coal | 0.0 | 0.0 | 0.0 | 0.0 |
| collect_diamond | 0.0 | 0.0 | 0.0 | 0.0 |
| collect_drink | 11.1 | 0.0 | 12.2 | 20.0 |
| collect_iron | 0.0 | 0.0 | 0.0 | 0.0 |
| collect_sapling | 61.1 | 33.3 | 52.1 | 60.0 |
| collect_stone | 0.0 | 0.0 | 0.0 | 0.0 |
| collect_wood | 27.8 | 22.2 | 22.3 | 80.0 |
| defeat_skeleton | 0.0 | 0.0 | 0.0 | 0.0 |
| defeat_zombie | 0.0 | 0.0 | 0.5 | 0.0 |
| eat_cow | 0.0 | 0.0 | 0.0 | 0.0 |
| eat_plant | 0.0 | 0.0 | 0.0 | 0.0 |
| make_iron_pickaxe | 0.0 | 0.0 | 0.0 | 0.0 |
| make_iron_sword | 0.0 | 0.0 | 0.0 | 0.0 |
| make_stone_pickaxe | 0.0 | 0.0 | 0.0 | 0.0 |
| make_stone_sword | 0.0 | 0.0 | 0.0 | 0.0 |
| make_wood_pickaxe | 0.0 | 5.6 | 0.5 | 0.0 |
| make_wood_sword | 0.0 | 0.0 | 0.0 | 0.0 |
| place_furnace | 0.0 | 0.0 | 0.0 | 0.0 |
| place_plant | 61.1 | 33.3 | 48.9 | 40.0 |
| place_stone | 0.0 | 0.0 | 0.0 | 0.0 |
| place_table | 11.1 | 16.7 | 7.4 | 20.0 |
| wake_up | 94.4 | 94.4 | 93.6 | 100.0 |

## Where it did well and badly (final agent)

- Usually manages (half of games or more): collect_sapling, collect_wood, wake_up
- Sometimes manages: collect_drink, place_plant, place_table
- Never managed: collect_coal, collect_diamond, collect_iron, collect_stone, defeat_skeleton, defeat_zombie, eat_cow, eat_plant, make_iron_pickaxe, make_iron_sword, make_stone_pickaxe, make_stone_sword, make_wood_pickaxe, make_wood_sword, place_furnace, place_stone

## How games ended (final agent)

Likely reasons judged from the final moment. One game can have several.

| Reason | Share of games (%) |
|---|---|
| zombie close | 60.0 |
| was asleep | 40.0 |
| skeleton close | 20.0 |
| arrow close | 20.0 |
| unclear | 20.0 |

## Habits in test games

| Habit | Value |
|---|---|
| Tables placed per game | 0.20 |
| Extra tables (one already within 3 tiles) per game | 0.00 |
| Saplings planted per game | 0.40 |
| Share of night spent asleep (%) | 15.9 |
| Daytime steps asleep per game | 26.0 |
