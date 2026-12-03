# Results: ppo_1m_habits

| Measure | Test after training |
|---|---|
| Games | 100 |
| Average reward | 7.24 |
| Steps survived | 208 |
| Achievements per game | 8.15 |
| Crafter score (%) | 11.96 |

The official Crafter score uses all training games (1 million step budget).

## How often each achievement was unlocked (%)

| Measure | Test after training |
|---|---|
| collect_coal | 11.0 |
| collect_diamond | 0.0 |
| collect_drink | 53.0 |
| collect_iron | 0.0 |
| collect_sapling | 96.0 |
| collect_stone | 32.0 |
| collect_wood | 92.0 |
| defeat_skeleton | 3.0 |
| defeat_zombie | 36.0 |
| eat_cow | 48.0 |
| eat_plant | 0.0 |
| make_iron_pickaxe | 0.0 |
| make_iron_sword | 0.0 |
| make_stone_pickaxe | 1.0 |
| make_stone_sword | 1.0 |
| make_wood_pickaxe | 64.0 |
| make_wood_sword | 65.0 |
| place_furnace | 4.0 |
| place_plant | 96.0 |
| place_stone | 29.0 |
| place_table | 90.0 |
| wake_up | 94.0 |

## Where it did well and badly (final agent)

- Usually manages (half of games or more): collect_drink, collect_sapling, collect_wood, make_wood_pickaxe, make_wood_sword, place_plant, place_table, wake_up
- Sometimes manages: collect_coal, collect_stone, defeat_skeleton, defeat_zombie, eat_cow, make_stone_pickaxe, make_stone_sword, place_furnace, place_stone
- Never managed: collect_diamond, collect_iron, eat_plant, make_iron_pickaxe, make_iron_sword

## How games ended (final agent)

Likely reasons judged from the final moment. One game can have several.

| Reason | Share of games (%) |
|---|---|
| zombie close | 80.0 |
| no water | 24.0 |
| no food | 14.0 |
| skeleton close | 11.0 |
| arrow close | 10.0 |
| unclear | 8.0 |
| was asleep | 6.0 |
| no energy | 4.0 |

## Habits in test games

| Habit | Value |
|---|---|
| Tables placed per game | 2.33 |
| Extra tables (one already within 3 tiles) per game | 0.46 |
| Saplings planted per game | 2.03 |
| Share of night spent asleep (%) | 0.4 |
| Daytime steps asleep per game | 14.6 |
