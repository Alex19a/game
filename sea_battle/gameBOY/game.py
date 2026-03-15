from .board import create_board, render_board, has_ships_left
from .ships import random_place_fleet
from .shots import parse_shot, apply_shot
def play():
    boards = [create_board(), create_board()]
    for b in boards: random_place_fleet(b)
    p = 0
    while True:
        enemy = 1 - p
        print(f"\n--- ИГРОК {p+1} ---"); render_board(boards[enemy], False)
        shot = parse_shot(input("Координаты (A5): "))
        if not shot: continue
        res = apply_shot(boards[enemy], shot)
        if res == "repeat": continue
        if not has_ships_left(boards[enemy]): print(f"ПОБЕДА ИГРОКА {p+1}!"); break
        if res == "miss": p = enemy; input("Мимо! Enter...")