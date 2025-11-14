import random
import os
import sys

SIZE = 4

# ---------------- KEYBOARD INPUT (NO ENTER) ---------------- #
def get_key():
    try:
        # Windows
        import msvcrt
        ch = msvcrt.getch()
        if ch in [b'w', b'W']: return "w"
        if ch in [b'a', b'A']: return "a"
        if ch in [b's', b'S']: return "s"
        if ch in [b'd', b'D']: return "d"
        if ch in [b'q', b'Q']: return "q"
        return ""
    except ImportError:
        # Linux / macOS
        import sys, tty, termios
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)

        return ch.lower()

# ---------------- GAME LOGIC ---------------- #
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def spawn_tile(board):
    empty = [(r, c) for r in range(SIZE) for c in range(SIZE) if board[r][c] == 0]
    if empty:
        r, c = random.choice(empty)
        board[r][c] = 2 if random.random() < 0.9 else 4

def print_board(board):
    clear_screen()
    print("Move with W/A/S/D, press Q to quit.\n")
    for row in board:
        print("+----" * SIZE + "+")
        print("".join(f"|{v:^4}" if v != 0 else "|    " for v in row) + "|")
    print("+----" * SIZE + "+")

def compress(row):
    new_row = [n for n in row if n != 0]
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
        row = compress(row)
        row = merge(row)
        row = compress(row)
        new_board.append(row)
    return new_board

def move_right(board):
    new_board = []
    for row in board:
        row = row[::-1]
        row = compress(row)
        row = merge(row)
        row = compress(row)
        new_board.append(row[::-1])
    return new_board

def move_up(board):
    rotated = list(map(list, zip(*board)))
    moved = move_left(rotated)
    return list(map(list, zip(*moved)))

def move_down(board):
    rotated = list(map(list, zip(*board)))
    moved = move_right(rotated)
    return list(map(list, zip(*moved)))

def board_changed(a, b):
    return any(a[r][c] != b[r][c] for r in range(SIZE) for c in range(SIZE))

def moves_available(board):
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] == 0:
                return True
            if r < SIZE - 1 and board[r][c] == board[r+1][c]:
                return True
            if c < SIZE - 1 and board[r][c] == board[r][c+1]:
                return True
    return False

# ---------------- MAIN LOOP ---------------- #
def main():
    board = [[0]*SIZE for _ in range(SIZE)]
    spawn_tile(board)
    spawn_tile(board)

    while True:
        print_board(board)
        key = get_key()

        if key == "q":
            print("Thanks for playing!")
            sys.exit(0)

        if key not in ("w", "a", "s", "d"):
            continue

        old = [row[:] for row in board]

        if key == "w": board = move_up(board)
        if key == "s": board = move_down(board)
        if key == "a": board = move_left(board)
        if key == "d": board = move_right(board)

        if board_changed(old, board):
            spawn_tile(board)

        if not moves_available(board):
            print_board(board)
            print("Game Over.")
            break

if __name__ == "__main__":
    main()
