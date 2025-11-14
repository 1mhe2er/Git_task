import random
import os
import sys

SIZE = 4

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def spawn_tile(board):
    empty = [(r, c) for r in range(SIZE) for c in range(SIZE) if board[r][c] == 0]
    if not empty:
        return
    r, c = random.choice(empty)
    board[r][c] = 2 if random.random() < 0.9 else 4

def print_board(board):
    clear_screen()
    print("Use W/A/S/D to move, Q to quit.\n")
    for row in board:
        print("+----" * SIZE + "+")
        print("".join(f"|{v:^4}" if v != 0 else "|    " for v in row) + "|")
    print("+----" * SIZE + "+")

def compress(row):
    new_row = [num for num in row if num != 0]
    new_row += [0] * (SIZE - len(new_row))
    return new_row

def merge(row):
    for i in range(SIZE - 1):
        if row[i] != 0 and row[i] == row[i + 1]:
            row[i] *= 2
            row[i + 1] = 0
    return row

def move_left(board):
    new_board = []
    for row in board:
        compressed = compress(row)
        merged = merge(compressed)
        final = compress(merged)
        new_board.append(final)
    return new_board

def move_right(board):
    new_board = []
    for row in board:
        reversed_row = row[::-1]
        compressed = compress(reversed_row)
        merged = merge(compressed)
        final = compress(merged)
        new_board.append(final[::-1])
    return new_board

def move_up(board):
    rotated = list(map(list, zip(*board)))
    moved = move_left(rotated)
    return list(map(list, zip(*moved)))

def move_down(board):
    rotated = list(map(list, zip(*board)))
    moved = move_right(rotated)
    return list(map(list, zip(*moved)))

def board_changed(old, new):
    return any(old[r][c] != new[r][c] for r in range(SIZE) for c in range(SIZE))

def moves_available(board):
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] == 0:
                return True
            if r < SIZE - 1 and board[r][c] == board[r + 1][c]:
                return True
            if c < SIZE - 1 and board[r][c] == board[r][c + 1]:
                return True
    return False

def main():
    board = [[0] * SIZE for _ in range(SIZE)]
    spawn_tile(board)
    spawn_tile(board)

    while True:
        print_board(board)
        move = input("Move (W/A/S/D or Q): ").lower()

        if move == "q":
            print("Thanks for playing!")
            sys.exit(0)

        if move not in ("w", "a", "s", "d"):
            continue

        old_board = [row[:] for row in board]

        if move == "w":
            board = move_up(board)
        elif move == "s":
            board = move_down(board)
        elif move == "a":
            board = move_left(board)
        elif move == "d":
            board = move_right(board)

        if board_changed(old_board, board):
            spawn_tile(board)

        if not moves_available(board):
            print_board(board)
            print("Game Over!")
            break

if __name__ == "__main__":
    main()
