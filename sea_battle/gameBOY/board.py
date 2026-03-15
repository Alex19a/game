from .constants import BOARD_SIZE, SHIP, WATER
def create_board(): return [[WATER]*BOARD_SIZE for _ in range(BOARD_SIZE)]
def render_board(board, show_ships=True):
    print("    A B C D E F G H I J")
    for i, row in enumerate(board):
        res = [WATER if not show_ships and c == SHIP else c for c in row]
        print(f"{i+1:2} | {' '.join(res)}")
def has_ships_left(board): return any(SHIP in row for row in board)