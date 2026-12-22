"""
PURPOSE: stores the definition of every card/troop.
It should 
""""""
PURPOSE: Stores and manages all the rules of the game so other files 
can import necessary values from here.

It should contain things like:
    - board size
    - match length in ticks, and how long one tick is in seconds
    - elixir: starting, maximum, ticker per +1
    - tower HP, attack damage, attack period, range (princess and king)
    - tower positions on the board for each player
    - other important rules

"""
# Board configuration
BOARD_WIDTH = 18
BOARD_HEIGHT = 32
AREA=BOARD_WIDTH*BOARD_HEIGHT

#River and Bridge configuration
RIVER_ROW=(16,17)
BRIDGE_WIDTH=2
LEFT_BRIDGE_COLUMNS = (3, 4)
RIGHT_BRIDGE_COLUMNS = (15, 16)

# Match configuration
MATCH_DURATION_TICKS = 1800
OVERTIME_DURATION_TICKS = 600

# Elixir configuration
STARTING_ELIXIR = 5
MAX_ELIXIR = 10
ELIXIR_REGEN_TICKS_1x= 28
ELIXIR_REGEN_TICKS_2x= 14

# King Tower configuration
KING_TOWER_HP = 2400
KING_TOWER_DAMAGE = 50
KING_TOWER_ATTACK_PERIOD = 10 #ticks
KING_TOWER_RANGE = 7
RED_KING_TOWER_ACTIVE=0
RED_KING_TOWER_DESTROYED=0
BLUE_KING_TOWER_ACTIVE=0
BLUE_KING_TOWER_DESTROYED=0

# Princess Tower configuration
PRINCESS_TOWER_HP = 1400
PRINCESS_TOWER_DAMAGE = 50
PRINCESS_TOWER_ATTACK_PERIOD = 8 #ticks
PRINCESS_TOWER_RANGE = 7.5
BLUE_LEFT_TOWER_DESTROYED=0
BLUE_RIGHT_TOWER_DESTROYED=0
RED_LEFT_TOWER_DESTROYED=0
RED_RIGHT_TOWER_DESTROYED=0

#BLUE TOWERS:

# King Tower positions Blue
BLUE_KING_TOWER_POSITION ={
    "row":(2,5),
    "column":(8,11)
}

# Left Princess Tower positions Blue
BLUE_LEFT_PRINCESS_TOWER_POSITION ={
    "row":(6,8),
    "column":(3,5)
}

# Right Princess Tower positions Blue
BLUE_RIGHT_PRINCESS_TOWER_POSITION ={
    "row":(6,8),
    "column":(14,16)
}

#RED TOWERS:

# King Tower positions Red
RED_KING_TOWER_POSITION ={
    "row":(28,31),
    "column":(8,11)
}

# Left Princess Tower positions Red
RED_LEFT_PRINCESS_TOWER_POSITION ={
    "row":(25,27),
    "column":(3,5)
}

# Right Princess Tower positions Red
RED_RIGHT_PRINCESS_TOWER_POSITION ={
    "row":(25,27),
    "column":(14,16)
}