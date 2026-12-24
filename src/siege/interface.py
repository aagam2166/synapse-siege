
"""
PURPOSE: Defines what the agent can see and do.
The game engine and the Gymnasium environment must follow this interface.

CONTAINS:
    - HAND_SIZE
    - ACTION TYPES
    - WIN_REWARD, LOSS_REWARD
    - EXAMPLE OBSERVATION
"""
from .cards import CARDS
from .rules import (
    BOARD_WIDTH,
    BOARD_HEIGHT,
    MAX_ELIXIR,
    KING_TOWER_HP,
    PRINCESS_TOWER_HP,
)

# Number of cards available in the player's hand
HAND_SIZE = 4


# Action types
WAIT = "wait"
PLAY = "play"


# Terminal rewards
WIN_REWARD = 1
LOSS_REWARD = -1


# Action format:
# Wait: {"type": "wait"}
# Play a card: {"type": "play", "hand_index": int,
#               "position": {"row": int, "column": int}}

def wait_action() -> dict:
    return {"type": WAIT}


# hand_index is 0-based (0 to HAND_SIZE - 1).
# row must be between 0 and BOARD_HEIGHT - 1.
# column must be between 0 and BOARD_WIDTH - 1.

def play_action(hand_index: int, row: int, column: int) -> dict:
    """Construct a play action using player-relative coordinates."""

    if type(hand_index) is not int or not (0 <= hand_index < HAND_SIZE):
        raise ValueError("Invalid hand index")

    if type(row) is not int or not (0 <= row < BOARD_HEIGHT):
        raise ValueError("Invalid row")

    if type(column) is not int or not (0 <= column < BOARD_WIDTH):
        raise ValueError("Invalid column")

    return {
        "type": PLAY,
        "hand_index": hand_index,
        "position": {
            "row": row,
            "column": column
        }
    }

# OBSERVATION STRUCTURE:
#
# {
#     "game": {
#         "tick": int
#     },
# 
#    # Player 0 = Blue
#    # Player 1 = Red
#     "player": {
#         "id": int,
#         "elixir": int, # Floor of the engine's floating-point elixir
#         "hand": list
#     },
#
#     "towers": {
#         "own": {
#             "king": {
#                 "hp": int,
#                 "active": bool,
#                 "target": int or None
#             },
#             "left_princess": {
#                 "hp": int,
#                 "target": int or None
#             },
#             "right_princess": {
#                 "hp": int,
#                 "target": int or None
#             }
#         },
#         "enemy": {
#             # Same structure as own towers
#         }
#     },
#
#     "troops": {
#         "own": [
#             {
#                 "id": int,
#                 "card": str,
#                 "position": {"row": int, "column": int},
#                 "hp": int,
#                 "target": {
#                     "type": str,  # "troop" or "tower"
#                     "id": int or str
#                 } or None
#             }
#         ],
#         "enemy": [
#             # Same structure as own troops
#         ]
#     }
# }
# Tower target IDs:
# "own_king", "own_left_princess", "own_right_princess"
# "enemy_king", "enemy_left_princess", "enemy_right_princess"


# Illustrative observation.
# Some values (tick, positions, and target assignments)
# are provisional and will be finalized with the game rules.

EXAMPLE_OBSERVATION = {
    "game": {
        "tick": 120
    },

    "player": {
    "id": 0,  # 0 = Blue, 1 = Red
    "elixir": 5,
    "hand": ["knight", "archer", "giant", "berserker"]
    },

    "towers": {
        "own": {
            "king": {
                "hp": 2400,
                "active": False,
                "target": None
            },
            "left_princess": {
                "hp": 1400,
                "target": None
            },
            "right_princess": {
                "hp": 1400,
                "target": None
            }
        },

        "enemy": {
            "king": {
                "hp": 2400,
                "active": False,
                "target": None
            },
            "left_princess": {
                "hp": 1400,
                "target": None
            },
            "right_princess": {
                "hp": 1400,
                "target": None
            }
        }
    },

    "troops": {
        "own": [
            {
                "id": 1,
                "card": "knight",
                "position": {"row": 21, "column": 8},
                "hp": 690,
                "target": None
            },
            {
                "id": 2,
                "card": "knight",
                "position": {"row": 19, "column": 8},
                "hp": 690,
                "target": None
            }
        ],

        "enemy": [
            {
                "id": 3,
                "card": "archer",
                "position": {"row": 10, "column": 9},
                "hp": 125,
                "target": {
                    "type": "troop",
                    "id": 1
                }
            }
        ]
    }
}

# Coordinate convention:
# Agents always see their own side at the bottom of the board.
# Player 0's observations are vertically mirrored.
# Player 1's observations retain the global row orientation.
# Columns are never mirrored.

def to_agent_position(player_id: int, row: int, column: int) -> dict:
    """Convert global coordinates to player-relative coordinates."""

    if type(player_id) is not int or player_id not in (0, 1):
        raise ValueError("player_id must be 0 or 1")

    if type(row) is not int or not (0 <= row < BOARD_HEIGHT):
        raise ValueError("Invalid row")

    if type(column) is not int or not (0 <= column < BOARD_WIDTH):
        raise ValueError("Invalid column")

    if player_id == 0:
        row = BOARD_HEIGHT - 1 - row

    return {"row": row, "column": column}


def to_global_position(player_id: int, row: int, column: int) -> dict:
    """Convert player-relative coordinates to global coordinates."""

    return to_agent_position(player_id, row, column)

def validate_observation(observation: dict) -> bool:
    """
    Validate an observation against the agent interface.

    Returns True if valid.
    Raises ValueError if any field is invalid.
    """

    def require(condition, message):
        if not condition:
            raise ValueError(message)

    def is_int(value):
        return isinstance(value, int) and not isinstance(value, bool)

    require(isinstance(observation, dict), "Observation must be a dictionary")

    # Top-level structure
    require(
        all(key in observation for key in ("game", "player", "towers", "troops")),
        "Missing top-level observation fields"
    )

    # Game
    game = observation["game"]
    require(isinstance(game, dict), "game must be a dictionary")
    require("tick" in game, "Missing game.tick")
    require(is_int(game["tick"]) and game["tick"] >= 0, "Invalid game.tick")

    # Player
    player = observation["player"]
    require(isinstance(player, dict), "player must be a dictionary")

    require(
        is_int(player.get("id")) and player["id"] in (0, 1),
        "player.id must be 0 or 1"
    )

    # The engine stores elixir as a float, but the observation
    # exposes floor(elixir), so the agent must receive an integer.

    require(
        is_int(player.get("elixir"))
        and 0 <= player["elixir"] <= MAX_ELIXIR,
        "Invalid player.elixir"
    )

    hand = player.get("hand")
    require(isinstance(hand, list), "player.hand must be a list")
    require(len(hand) == HAND_SIZE, "Hand must contain exactly HAND_SIZE cards")
    require(
        all(isinstance(card, str) and card in CARDS for card in hand),
        "Hand contains an unknown card"
    )

    # Towers
    towers = observation["towers"]
    require(isinstance(towers, dict), "towers must be a dictionary")

    tower_names = ("king", "left_princess", "right_princess")

    tower_ids = {
        f"{side}_{name}"
        for side in ("own", "enemy")
        for name in tower_names
    }

    for side in ("own", "enemy"):
        require(side in towers, f"Missing towers.{side}")
        require(
            isinstance(towers[side], dict),
            f"towers.{side} must be a dictionary"
        )

        for name in tower_names:
            require(name in towers[side], f"Missing {side}.{name}")

            tower = towers[side][name]
            require(
                isinstance(tower, dict),
                f"{side}.{name} must be a dictionary"
            )

            max_hp = KING_TOWER_HP if name == "king" else PRINCESS_TOWER_HP

            hp = tower.get("hp")
            require(
                is_int(hp) and 0 <= hp <= max_hp,
                f"Invalid HP for {side}.{name}"
            )

            require(
                "target" in tower,
                f"Missing target for {side}.{name}"
            )

            target = tower["target"]
            require(
                target is None or (is_int(target) and target > 0),
                f"Invalid target for {side}.{name}"
            )

            if name == "king":
                require(
                    isinstance(tower.get("active"), bool),
                    f"{side}.king.active must be a boolean"
                )

    # Troops
    troops = observation["troops"]
    require(isinstance(troops, dict), "troops must be a dictionary")

    own_troop_ids = set()
    enemy_troop_ids = set()

    for side in ("own", "enemy"):
        require(side in troops, f"Missing troops.{side}")
        require(
            isinstance(troops[side], list),
            f"troops.{side} must be a list"
        )

        for troop in troops[side]:
            require(
                isinstance(troop, dict),
                "Each troop must be a dictionary"
            )

            troop_id = troop.get("id")
            require(
                is_int(troop_id) and troop_id > 0,
                "Troop ID must be a positive integer"
            )

            require(
                troop_id not in own_troop_ids
                and troop_id not in enemy_troop_ids,
                "Duplicate troop ID"
            )

            if side == "own":
                own_troop_ids.add(troop_id)
            else:
                enemy_troop_ids.add(troop_id)

            card = troop.get("card")
            require(
                isinstance(card, str) and card in CARDS,
                "Unknown troop card"
            )

            hp = troop.get("hp")
            require(
                is_int(hp) and 0 < hp <= CARDS[card]["hp"],
                f"Invalid HP for troop {troop_id}"
            )

            position = troop.get("position")
            require(
                isinstance(position, dict),
                "Troop position must be a dictionary"
            )

            row = position.get("row")
            column = position.get("column")

            require(
                is_int(row) and 0 <= row < BOARD_HEIGHT,
                f"Invalid row for troop {troop_id}"
            )

            require(
                is_int(column) and 0 <= column < BOARD_WIDTH,
                f"Invalid column for troop {troop_id}"
            )

            require(
                "target" in troop,
                f"Missing target for troop {troop_id}"
            )

            target = troop["target"]

            if target is not None:
                require(
                    isinstance(target, dict),
                    "Troop target must be a dictionary"
                )

                require(
                    target.get("type") in ("troop", "tower"),
                    "Invalid troop target type"
                )

                target_id = target.get("id")

                if target["type"] == "troop":
                    require(
                        is_int(target_id) and target_id > 0,
                        "Troop target ID must be a positive integer"
                    )
                else:
                    require(
                        isinstance(target_id, str) and target_id in tower_ids,
                        "Invalid tower target ID"
                    )

    # Validate troop targets and target ownership
    for side in ("own", "enemy"):
        for troop in troops[side]:
            target = troop["target"]

            if target is None:
                continue
            
            if CARDS[troop["card"]]["targets"] == "towers":
                require(
                    target["type"] == "tower",
                    f"{troop['card']} can only target towers"
                )

            if target["type"] == "troop":
                target_id = target["id"]

                if side == "own":
                    require(
                        target_id in enemy_troop_ids,
                        f"Own troop {troop['id']} must target an enemy troop"
                    )
                else:
                    require(
                        target_id in own_troop_ids,
                        f"Enemy troop {troop['id']} must target an own troop"
                    )

            elif target["type"] == "tower":
                target_id = target["id"]

                if side == "own":
                    require(
                        target_id.startswith("enemy_"),
                        f"Own troop {troop['id']} must target an enemy tower"
                    )
                else:
                    require(
                        target_id.startswith("own_"),
                        f"Enemy troop {troop['id']} must target an own tower"
                    )

    # Validate tower targets
    for name in tower_names:
        own_target = towers["own"][name]["target"]
        enemy_target = towers["enemy"][name]["target"]

        if own_target is not None:
            require(
                own_target in enemy_troop_ids,
                f"Own {name} must target an enemy troop"
            )

        if enemy_target is not None:
            require(
                enemy_target in own_troop_ids,
                f"Enemy {name} must target an own troop"
            )

    return True