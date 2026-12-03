# Results: test

| Measure | First 10% of training | Last 10% of training | All training games | Test after training |
|---|---|---|---|---|
| Games | 38 | 38 | 380 | 10 |
| Average reward | 1.23 | 2.10 | 1.73 | 1.40 |
| Steps survived | 175 | 180 | 171 | 177 |
| Achievements per game | 2.16 | 3.05 | 2.65 | 2.30 |
| Crafter score (%) | 1.38 | 1.68 | 1.72 | 1.77 |

The official Crafter score uses all training games (1 million step budget).

## How often each achievement was unlocked (%)

| Measure | First 10% of training | Last 10% of training | All training games | Test after training |
|---|---|---|---|---|
| collect_coal | 0.0 | 0.0 | 0.0 | 0.0 |
| collect_diamond | 0.0 | 0.0 | 0.0 | 0.0 |
| collect_drink | 7.9 | 15.8 | 13.4 | 40.0 |
| collect_iron | 0.0 | 0.0 | 0.0 | 0.0 |
| collect_sapling | 50.0 | 81.6 | 63.7 | 10.0 |
| collect_stone | 0.0 | 0.0 | 0.0 | 0.0 |
| collect_wood | 15.8 | 26.3 | 25.0 | 50.0 |
| defeat_skeleton | 0.0 | 0.0 | 0.0 | 0.0 |
| defeat_zombie | 0.0 | 0.0 | 0.0 | 0.0 |
| eat_cow | 0.0 | 0.0 | 0.5 | 0.0 |
| eat_plant | 0.0 | 0.0 | 0.0 | 0.0 |
| make_iron_pickaxe | 0.0 | 0.0 | 0.0 | 0.0 |
| make_iron_sword | 0.0 | 0.0 | 0.0 | 0.0 |
| make_stone_pickaxe | 0.0 | 0.0 | 0.0 | 0.0 |
| make_stone_sword | 0.0 | 0.0 | 0.0 | 0.0 |
| make_wood_pickaxe | 0.0 | 0.0 | 0.3 | 0.0 |
| make_wood_sword | 0.0 | 0.0 | 0.8 | 10.0 |
| place_furnace | 0.0 | 0.0 | 0.0 | 0.0 |
| place_plant | 39.5 | 78.9 | 60.5 | 10.0 |
| place_stone | 0.0 | 0.0 | 0.0 | 0.0 |
| place_table | 5.3 | 7.9 | 6.6 | 20.0 |
| wake_up | 97.4 | 94.7 | 94.5 | 90.0 |

## Where it did well and badly (final agent)

- Usually manages (half of games or more): collect_wood, wake_up
- Sometimes manages: collect_drink, collect_sapling, make_wood_sword, place_plant, place_table
- Never managed: collect_coal, collect_diamond, collect_iron, collect_stone, defeat_skeleton, defeat_zombie, eat_cow, eat_plant, make_iron_pickaxe, make_iron_sword, make_stone_pickaxe, make_stone_sword, make_wood_pickaxe, place_furnace, place_stone

## How games ended (final agent)

Likely reasons judged from the final moment. One game can have several.

| Reason | Share of games (%) |
|---|---|
| zombie close | 80.0 |
| was asleep | 40.0 |
| no water | 20.0 |
| no food | 10.0 |
| unclear | 10.0 |
