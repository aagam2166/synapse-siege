"""
Rulebook of the game, explanantion of how how thingss behave.
eg how troops move, edge cases etc.
"""

# GAME SPECS

## BOARD
- The board is a 32×18 grid.
- The river is placed between the two sides of the board.
- Bridges are positioned according to the starting arenas.

## MATCH LENGTH
- A regular match lasts 3 minutes (1,800 ticks).
- If overtime is required, it lasts up to 2 minutes (1,200 ticks).
- Each tick represents 0.1 seconds.

## ELIXIR
- The game starts with 5 elixir.
- Maximum elixir is 10.
- During the first 2 minutes (the first 1,200 ticks), elixir regenerates by 1 every 28 ticks.
- During the last minute of regular time and throughout overtime, elixir regenerates by 1 every 14 ticks (2× generation).

## TOWERS

### KING TOWER
- Has stats for HP, damage, attack period, and range.
- If destroyed, its HP is set to 0.

### PRINCESS TOWER
- Has the same combat stats as the King Tower, except for its configured HP, attack period, and range.
- Each player has left and right Princess Towers.
- If destroyed, its HP is set to 0.

## WIN CONDITION
- If either player's King Tower is destroyed, the game ends immediately and the opponent wins.
- When regular match time expires, the player who destroyed the most towers wins.
- If both players have destroyed an equal number of towers, the match enters overtime.
- In overtime, the first player to destroy a tower wins. If nobody does, the player whose towers have more total HP remaining wins. If that is exactly equal, the winner is chosen by a coin flip using the game's random seed. There are no draws.
