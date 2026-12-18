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