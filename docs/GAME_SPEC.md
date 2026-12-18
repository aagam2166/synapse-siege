"""
Rulebook of the game, explanantion of how how thingss behave.
eg how troops move, edge cases etc.
"""

#GAMESPECS:
BOARD:
    {
        The board is a 32*18 grid,with the river placed in between the board and bridges positioned according to the games starting arenas.
    }
ELIXIR:
    {
        The game starts with 5 elixirs and max elixier is set to 10.Havent updated tick count for the elixir and 2x and 3x times for the elixir generation.
    }
TOWERS:
    {
        KING TOWER:
            {
                Has stats of hp,damage,range,king tower active? specs for the king tower.Also has if destroyed set to 0
            }
        PRINCESS TOWER:
            {
                Has same stats as the king tower except the is active stat.Also has if destroyed set to 0 for the left and right of each colour.
            }
    }
WIN CONDITION:
    {
        If king tower of any of the player has been destroyed,the game ends immediately and the opponent wins.
        If the match has reached its end duration (2 minutes) the one who has destroyed the most towers wins.
        If after 2 minutes and the number of towers destroyed by both players is equal then the match heads into over time where the elixir generation rate is doubled and whoever destroys atleast one tower before the time ends wins.
        If even after overtime no player has won then the one with the least hp in any of the remaining towers wins.
    }