
"""
PURPOSE: Defines what the agent can see and do.
The game engine and the Gymnasium environment must follow this interface.

CONTAINS:
    - HAND_SIZE
    - ACTION TYPES
    - WIN_REWARD, LOSS_REWARD, DRAW_REWARD
    - EXAMPLE OBSERVATION
"""

# Number of cards available in the player's hand
HAND_SIZE = 4


# Action types
WAIT = "wait"
PLAY = "play"


# Terminal rewards
WIN_REWARD = 1
LOSS_REWARD = -1
DRAW_REWARD = 0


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
#         "elixir": int,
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


# Illustrative observation.
# Some values (tick, positions, and target assignments)
# are provisional and will be finalized with the game rules.

EXAMPLE_OBSERVATION = {
    "game": {
        "tick": 120
    },

    "player": {
        "id": 0,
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
                "position": {"row": 10, "column": 8},
                "hp": 690,
                "target": None
            },
            {
                "id": 2,
                "card": "knight",
                "position": {"row": 12, "column": 8},
                "hp": 690,
                "target": None
            }
        ],

        "enemy": [
            {
                "id": 3,
                "card": "archer",
                "position": {"row": 21, "column": 9},
                "hp": 125,
                "target": {
                    "type": "troop",
                    "id": 1
                }
            }
        ]
    }
}
