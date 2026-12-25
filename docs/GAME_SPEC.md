"""
Rulebook of the game, explanantion of how how thingss behave.
eg how troops move, edge cases etc.
"""



# GAME SPECS

## BOARD
- The board is a 32×18 grid.
- The river is placed between the two sides of the board.
- Bridges are positioned according to the starting arenas.

## ELIXIR
- The game starts with 5 elixir.
- Maximum elixir is 10.
- Elixir generation ticks and 2x/3x generation rates are yet to be defined.

## TOWERS

### KING TOWER
- Has stats for HP, damage and range.
- Has a `king_tower_active` property.
- If destroyed, its HP is set to 0.

### PRINCESS TOWER
- Has the same stats as the King Tower, except for the active property.
- Each player has left and right Princess Towers.
- If destroyed, its HP is set to 0.

## WIN CONDITION
- If either player's King Tower is destroyed, the game ends immediately and the opponent wins.
- If the match reaches its 2-minute duration, the player who destroyed the most towers wins.
- If both players have destroyed an equal number of towers, the match enters overtime.
- During overtime, elixir generation is doubled.
- The first player to destroy at least one tower wins.
- If neither player wins during overtime, the player with the least remaining tower HP wins.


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


# Game Specification

## 1. Observation

The agent receives an observation of the current game state at every decision step. The observation contains information about the game tick, the agent's own resources and hand, both players' towers, and all currently active troops.

The observation is represented as a Python dictionary with the following structure:

```python
{
    "game": {
        "tick": int
    },
    "player": {
        "id": int,
        "elixir": int,
        "hand": list[str]
    },
    "towers": {
        "own": {
            "king": {...},
            "left_princess": {...},
            "right_princess": {...}
        },
        "enemy": {
            "king": {...},
            "left_princess": {...},
            "right_princess": {...}
        }
    },
    "troops": {
        "own": [...],
        "enemy": [...]
    }
}
```

### Game information
- `tick`: Current game tick.

### Player information
- `id`: Player identifier (`0` or `1`).
- `elixir`: Current elixir available to the agent, represented as an integer.
  The game engine maintains elixir as a floating-point value, but the
  observation exposes it rounded down using `floor(elixir)`.
- `hand`: List of cards currently available to play. The hand contains
  exactly four cards.

### Tower information
Each tower contains:
- `hp`: Current tower health.
- `target`: ID of the troop currently being targeted, or `null` if it has no target.
- `active`: Whether the king tower is active. This field applies to king towers only.

### Troop information
Each troop contains:
- `id`: Unique troop identifier.
- `card`: Card type.
- `position`: Current board position, represented by `row` and `column`.
- `hp`: Current troop health.
- `target`: Current target, represented as either a troop ID or a tower ID, or `null` if there is no target.

### Observation constraints
- The agent can observe its own elixir and hand, but not the opponent's elixir or hand.
- Both friendly and enemy towers and troops are observable.
- Troop positions are expressed from the observing player's perspective. The agent always sees its own side at the bottom of the board.
- Columns are not mirrored.
- Troop IDs are unique across both teams.

## 2. Actions

At each decision step, the agent must return exactly one action.

There are two supported action types:

### Wait
The agent chooses to do nothing for the current tick.

```python
{"type": "wait"}
```

### Play
The agent chooses a card from its current hand and deploys it at a specified board cell.

```python
{
    "type": "play",
    "hand_index": int,
    "position": {
        "row": int,
        "column": int
    }
}
```

- `hand_index`: Zero-based index of the card in the agent's current hand (`0` to `3`).
- `row` and `column`: Target deployment cell on the board.
- The selected card must be present in the current hand.
- The deployment position must be within the board boundaries.
- The game rules determine whether a deployment position is legal and whether the agent has sufficient elixir.
- Invalid actions should not result in an unintended deployment.

## 3. Reward

The agent receives a terminal reward based on the match outcome.

| Match outcome | Reward |
|---|---:|
| Win | +1 |
| Loss | -1 |

There are no draws in the game.

The reward is assigned at the end of the match. The reward values
are defined by the interface constants `WIN_REWARD` and `LOSS_REWARD`.

