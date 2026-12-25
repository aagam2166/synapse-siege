"""
Defines the game's static rules and configuration.

This module contains values shared across the game, including board geometry,
match timing, elixir generation, tower statistics, and tower positions.
Runtime state such as whether a tower is active or destroyed belongs to the
game state, not this configuration module.
"""

# Board configuration
BOARD_WIDTH = 18
BOARD_HEIGHT = 32
AREA = BOARD_WIDTH * BOARD_HEIGHT

# River and bridge configuration
RIVER_ROW = (16, 17)
BRIDGE_WIDTH = 2
LEFT_BRIDGE_COLUMNS = (3, 4)
RIGHT_BRIDGE_COLUMNS = (15, 16)

# Match configuration
TICK_SECONDS = 0.1
MATCH_DURATION_TICKS = 1800
OVERTIME_DURATION_TICKS = 1200

# Elixir configuration
STARTING_ELIXIR = 5
MAX_ELIXIR = 10
ELIXIR_REGEN_TICKS_1X = 28
ELIXIR_REGEN_TICKS_2X = 14
ELIXIR_DOUBLE_RATE_START_TICK = 1200

# King Tower configuration
KING_TOWER_HP = 2400
KING_TOWER_DAMAGE = 50
KING_TOWER_ATTACK_PERIOD = 10  # ticks
KING_TOWER_RANGE = 7

# Princess Tower configuration
PRINCESS_TOWER_HP = 1400
PRINCESS_TOWER_DAMAGE = 50
PRINCESS_TOWER_ATTACK_PERIOD = 8  # ticks
PRINCESS_TOWER_RANGE = 7.5

# Blue tower positions

# King Tower position (Blue)
BLUE_KING_TOWER_POSITION = {
    "row": (2, 5),
    "column": (8, 11),
}

# Left Princess Tower position (Blue)
BLUE_LEFT_PRINCESS_TOWER_POSITION = {
    "row": (6, 8),
    "column": (3, 5),
}

# Right Princess Tower position (Blue)
BLUE_RIGHT_PRINCESS_TOWER_POSITION = {
    "row": (6, 8),
    "column": (14, 16),
}

# Red tower positions

# King Tower position (Red)
RED_KING_TOWER_POSITION = {
    "row": (28, 31),
    "column": (8, 11),
}

# Left Princess Tower position (Red)
RED_LEFT_PRINCESS_TOWER_POSITION = {
    "row": (25, 27),
    "column": (3, 5),
}

# Right Princess Tower position (Red)
RED_RIGHT_PRINCESS_TOWER_POSITION = {
    "row": (25, 27),
    "column": (14, 16),
}
