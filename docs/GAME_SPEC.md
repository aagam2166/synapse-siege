"""
Rulebook of the game, explanantion of how how thingss behave.
eg how troops move, edge cases etc.
"""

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