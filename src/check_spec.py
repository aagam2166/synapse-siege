"""
PURPOSE: To test whether the rules and cards defined make sense or not

CONTAINS small functions like:
    ticks_to_kill_tower(card) - how long a card alone takes to destroy a princess tower
    ticks_to_cross_board(card) - how long it takes to walk from its side to the enemy tower
    cards_affordable_per_minute() - how many cards a player can afford at the elixir rate

    Use this functions to judge whether the result is sensible for the match duration

"""


"""
Sanity checks

These are theoretical calculations, not full combat simulations.
Movement, enemy troops and tower retaliation are not simulated.
"""

import math

from siege.cards import CARDS
from siege import rules


def ticks_to_kill_tower(card, tower_hp):
    """Calculate ticks required to destroy a tower."""

    hits = math.ceil(tower_hp / card["damage"])

    return hits * card["attack_every"]


def ticks_to_cross_board(card, path_cells):
    """Calculate ticks required to travel a given path."""

    return math.ceil(round(path_cells / card["speed"], 10))


def damage_per_second(card, tick_seconds):
    """Calculate damage dealt per second."""

    attack_interval = card["attack_every"] * tick_seconds

    return card["damage"] / attack_interval


def check_cards():
    """ checking the cards are balanced and make sense"""
    tower_hp = getattr(rules, "PRINCESS_TOWER_HP", 1400)
    match_ticks = getattr(rules, "MATCH_DURATION_TICKS", 1800)

    
    if match_ticks is None or match_ticks is Ellipsis:
        match_ticks = 1800

    tick_seconds = 0.1
    path_cells = 20

    print("SYNAPSE SIEGE - CARD SANITY CHECKS")
    print("-" * 60)
    print(f"Princess Tower HP: {tower_hp}")
    print(f"Match duration: {match_ticks} ticks")
    print(f"Benchmark path length: {path_cells} cells")
    print(f"Seconds per tick (assumed): {tick_seconds}")
    print("-" * 60)

    for name, card in CARDS.items():

        kill_ticks = ticks_to_kill_tower(card, tower_hp)
        cross_ticks = ticks_to_cross_board(card, path_cells)
        dps = damage_per_second(card, tick_seconds)

        total_ticks = kill_ticks + cross_ticks

        print(f"\nCard: {name}")

        print(f"  DPS: {dps:.2f}")

        print(f"  Tower destruction: {kill_ticks} ticks")

        print(f"  Travel time: {cross_ticks} ticks")

        print(f"  Total estimated time: {total_ticks} ticks")

        print(f"  Match duration used: "
              f"{100 * total_ticks / match_ticks:.2f}%")

        if total_ticks >= match_ticks:
            print("  WARNING: Estimate exceeds match duration.")


if __name__ == "__main__":
    check_cards()
