# Results: ppo_1m

| Measure | First 10% of training | Last 10% of training | All training games | Test after training |
|---|---|---|---|---|
| Games | 534 | 534 | 5340 | 100 |
| Average reward | 1.80 | 7.06 | 4.88 | 7.28 |
| Steps survived | 170 | 209 | 187 | 207 |
| Achievements per game | 2.71 | 7.97 | 5.79 | 8.20 |
| Crafter score (%) | 1.76 | 11.26 | 7.08 | 10.30 |

The official Crafter score uses all training games (1 million step budget).

## How often each achievement was unlocked (%)

| Measure | First 10% of training | Last 10% of training | All training games | Test after training |
|---|---|---|---|---|
| collect_coal | 0.0 | 7.9 | 1.9 | 9.0 |
| collect_diamond | 0.0 | 0.0 | 0.0 | 0.0 |
| collect_drink | 18.2 | 53.4 | 46.4 | 53.0 |
| collect_iron | 0.0 | 0.0 | 0.0 | 0.0 |
| collect_sapling | 62.7 | 92.5 | 90.2 | 96.0 |
| collect_stone | 0.0 | 26.2 | 9.6 | 28.0 |
| collect_wood | 30.3 | 95.1 | 77.3 | 95.0 |
| defeat_skeleton | 0.0 | 1.3 | 0.5 | 0.0 |
| defeat_zombie | 0.0 | 40.4 | 16.6 | 45.0 |
| eat_cow | 0.4 | 47.2 | 20.1 | 48.0 |
| eat_plant | 0.0 | 0.0 | 0.0 | 0.0 |
| make_iron_pickaxe | 0.0 | 0.0 | 0.0 | 0.0 |
| make_iron_sword | 0.0 | 0.0 | 0.0 | 0.0 |
| make_stone_pickaxe | 0.0 | 1.3 | 0.3 | 1.0 |
| make_stone_sword | 0.0 | 1.3 | 0.2 | 0.0 |
| make_wood_pickaxe | 0.7 | 61.6 | 28.8 | 67.0 |
| make_wood_sword | 0.2 | 66.3 | 31.9 | 71.0 |
| place_furnace | 0.0 | 2.6 | 0.9 | 1.0 |
| place_plant | 58.4 | 91.4 | 88.5 | 93.0 |
| place_stone | 0.0 | 23.8 | 7.7 | 26.0 |
| place_table | 7.5 | 90.1 | 63.0 | 91.0 |
| wake_up | 92.9 | 94.4 | 94.8 | 96.0 |

## Where it did well and badly (final agent)

- Usually manages (half of games or more): collect_drink, collect_sapling, collect_wood, make_wood_pickaxe, make_wood_sword, place_plant, place_table, wake_up
- Sometimes manages: collect_coal, collect_stone, defeat_zombie, eat_cow, make_stone_pickaxe, place_furnace, place_stone
- Never managed: collect_diamond, collect_iron, defeat_skeleton, eat_plant, make_iron_pickaxe, make_iron_sword, make_stone_sword

## How games ended (final agent)

Likely reasons judged from the final moment. One game can have several.

| Reason | Share of games (%) |
|---|---|
| zombie close | 80.0 |
| no water | 20.0 |
| no food | 13.0 |
| arrow close | 10.0 |
| skeleton close | 5.0 |
| unclear | 4.0 |
| no energy | 2.0 |
| was asleep | 2.0 |
