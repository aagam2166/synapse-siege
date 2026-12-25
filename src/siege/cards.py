"""
PURPOSE: definition of every card/troop

It should contain things like:
    - CARDS: a dict, one entry per card, with the keys
      cost, hp, damage, attack_every (ticks), speed (cells per tick),
      range (cells), targets ("ground" / "any" / "towers")

    - DECK: the list of card names a player can have in hand (start with 3-4)
"""


"""
Card definitions 
Current reference tower HP:
    Princess Tower: 1400
    King Tower: 2400

Units:
    cost         : elixir required to deploy
    hp           : initial troop health
    damage       : damage per successful attack
    attack_every : ticks between consecutive attacks
    speed        : cells travelled per tick
    range        : maximum attack distance in cells
    targets      : "any" or "towers"

Timing assumption:
    1 tick = 0.1 seconds (ive assumed this for not,might change later)

These are initial balance values and may change after testing.
"""

CARDS = {
    # all rounder balanced troop good for both defense and attack
    "knight": {
        "cost": 3,
        "hp": 690,
        "damage": 79,
        "attack_every": 12,
        "speed": 1 / 10,
        "range": 1,
        "targets": "any",
    },

    # Low health troop with ranged attack,(defensive role)
    "archer": {
        "cost": 2,
        "hp": 125,
        "damage": 42,
        "attack_every": 9,
        "speed": 1 / 10,
        "range": 5,
        "targets": "any",
    },

    # High health troop with slower attack speed
    "giant": {
        "cost": 5,
        "hp": 1550,
        "damage": 100,
        "attack_every": 15,
        "speed": 1 / 13,
        "range": 1,
        "targets": "towers",
    },

    # high damage troop but low health and fastest speed
    "berserker": {
        "cost": 4,
        "hp": 540,
        "damage": 295,
        "attack_every": 16,
        "speed": 1 / 7,
        "range": 1,
        "targets": "any",
    },
}

# all the cards a player can have 
DECK = list(CARDS.keys())
