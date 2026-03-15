import random
from .constants import BOARD_SIZE, SHIP, FLEET
def _ship_cells(start, length, horiz):
    r, c = start
    return [(r, c+i) if horiz else (r+i, c) for i in range(length)]
def _can_place(board, cells):
    for r, c in cells:
        if not (0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE): return False
        for i in range(r-1, r+2):
            for j in range(c-1, c+2):
                if 0 <= i < BOARD_SIZE and 0 <= j < BOARD_SIZE and board[i][j] == SHIP: return False
    return True
def random_place_fleet(board):
    for length in FLEET:
        placed = False
        while not placed:
            cells = _ship_cells((random.randint(0,9), random.randint(0,9)), length, random.choice([True, False]))
            if _can_place(board, cells):
                for r, c in cells: board[r][c] = SHIP
                placed = True