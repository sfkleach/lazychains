from lazychains import chain
from collections import deque

def solve( maze, initial_location, target_location ):
    """
    This is a simple algorithm for example purposes only. It returns the
    chain of moves, most recent first, or None if there is no solution.
    """
    paths = deque( [ (initial_location, chain() ) ] )
    done = { initial_location }
    while paths:
        ( loc, moves ) = paths.pop()
        for move in "LRUD":
            loc1 = maze( loc, move )
            if loc1 is not None and loc1 not in done:
                done.add(loc1)
                new_moves = moves.new( move )   # Extend the trail, leaving moves unchanged
                if loc1 == target_location:
                    return new_moves            # Found a solution
                else:
                    paths.appendleft( ( loc1, new_moves ) )
    return None

MAZE = [
    "###########",
    "#        ##",
    "## ##### ##",
    "## ##X## ##",
    "## ##    ##",
    "## ########"
]

INITIAL = (5, 2)
FINAL = (3, 5)
MOVES = { "L": (0, -1), "R": (0, 1), "D": (1, 0), "U": (-1, 0) }

def simple_maze(loc, move):
    (row, col) = loc
    try:
        (rx, cx) = MOVES[move]
        row += rx
        col += cx
        if MAZE[ row ][ col ] == "#":
            return None
        return (row, col)
    except IndexError:
        return None
