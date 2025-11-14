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

def print_board(board, score):
    clear_screen()
    print("=========== 2048 ===========")
    print(f" SCORE: {score}")
    print("============================\n")
    for row in board:
        print("+----" * SIZE + "+")
        print("".join(f"|{v:^4}" if v != 0 else "|    " for v in row) + "|")
    print("+----" * SIZE + "+")
    print("\nMove with W/A/S/D, press Q to quit.\n")

def compress(row):
    new_row = [n for n in row if n != 0]
    new_row += [0] * (SIZE - len(new_row))
    return new_row

def merge(row):
    score_gain = 0
    for i in range(SIZE - 1):
        if row[i] != 0 and row[i] == row[i + 1]:
            row[i] *= 2
            row[i + 1] = 0
            score_gain += row[i]
    return row, score_gain

def move_left(board):
    new_board = []
    score_gain = 0
    for row in board:
        row = compress(row)
        row, gained = merge(row)
        score_gain += gained
        row = compress(row)
        new_board.append(row)
    return new_board, score_gain

def move_right(board):
    new_board = []
    score_gain = 0
    for row in board:
        row = row[::-1]
        row = compress(row)
        row, gained = merge(row)
        score_gain += gained
        row = compress(row)
        new_board.append(row[::-1])
    return new_board, score_gain

def move_up(board):
    rotated = list(map(list, zip(*board)))
    moved, gained = move_left(rotated)
    return list(map(list, zip(*moved))), gained

def move_down(board):
    rotated = list(map(list, zip(*board)))
    moved, gained = move_right(rotated)
    return list(map(list, zip(*moved))), gained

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
    score = 0

    spawn_tile(board)
    spawn_tile(board)

    while True:
        print_board(board, score)
        key = get_key()

        if key == "q":
            print("Thanks for playing!")
            sys.exit(0)

        if key not in ("w", "a", "s", "d"):
            continue

        if key == "w": board, gained = move_up(board)
        if key == "s": board, gained = move_down(board)
        if key == "a": board, gained = move_left(board)
        if key == "d": board, gained = move_right(board)

        score += gained

        # ALWAYS spawn new tile after ANY key press
        spawn_tile(board)

        if not moves_available(board):
            print_board(board, score)
            print("Game Over.")
            break

if __name__ == "__main__":
    main()
    

