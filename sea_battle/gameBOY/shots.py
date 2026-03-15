from .constants import BOARD_SIZE, SHIP, WATER, HIT, MISS
def parse_shot(text):
    text = text.strip().lower()
    if not (2 <= len(text) <= 3) or not ('a' <= text[0] <= 'j'): return None
    try:
        col, row = ord(text[0]) - ord('a'), int(text[1:]) - 1
        return (row, col) if 0 <= row < BOARD_SIZE else None
    except: return None
def apply_shot(board, shot):
    r, c = shot
    if board[r][c] == WATER: board[r][c] = MISS; return "miss"
    if board[r][c] == SHIP: board[r][c] = HIT; return "hit"
    return "repeat"