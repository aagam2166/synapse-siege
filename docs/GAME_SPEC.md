"""
Rulebook of the game, explanantion of how how thingss behave.
eg how troops move, edge cases etc.
"""


## Cards

The game initially contains four cards: Knight,
Archer, Giant and Berserker.

| Card | Cost | HP | Damage | Attack interval (ticks) | Speed (cells/tick) | Range |
|---|---:|---:|---:|---:|---:|---:|
| Knight | 3 | 690 | 79 | 12 | 1/10 | 1 |
| Archer | 2 | 125 | 42 | 9 | 1/10 | 5 |
| Giant | 5 | 1550 | 100 | 15 | 1/13 | 1 |
| Berserker | 4 | 540 | 295 | 16 | 1/7 | 1 |

Knight: Balanced troop
Archer: low health but has long range
Giant: high health troop that targets towers
Berserker: fast troop with high damage

Statistics are taken from starting-level reference
values on the Liquipedia Clash Royale Wiki.

Level 3 reference HP and damage values for Giant
and Berserker were divided by 1.21 to estimate
equivalent Level 1 values and then rounded.(Scale down)

## Movement and Targeting


### Movement

 Troops move horizontally or vertically across the grid.
 Troops move towards their selected enemy target.
 Troops must use bridges to cross the river.
 Troops cannot move through living towers.
 Movement speed is determined by each card's statistics.
 Troops stop moving when their target is within
  attack range.

### Targeting

 Knight, Archer and Berserker prioritize enemy troops
  within attack range. Otherwise, they advance
  towards the nearest enemy tower.
 Giant ignores enemy troops and targets towers only.
 The distance is measured between cell centres, a target is in range if the distance is at most the card's range, and a tie goes to the lowest troop id.

### Combat

 Troops attack according to their attack interval (attack every)
 The first attack occurs after one full attack
  interval in range.
 Damage is subtracted from the target's HP.
 Troops with zero or negative HP are removed.


### Card deployment

 Cards can only be played on the player's own
  side of the battlefield.
 Deployment on river cells or living towers
  is not allowed.
Players must have sufficient elixir.
The selected card must be available in their hand.
Invalid deployments do not consume elixir.
