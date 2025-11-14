import random
import os
import sys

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
        import tty, termios
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)
        return ch.lower()


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


# ---------------- BOARD SIZE SELECTION ---------------- #
def choose_board_size():
    clear_screen()
    print("==== 2048 BOARD SIZE SELECT ====\n")
    print("Enter board size (e.g., 3, 4, 5, 6...)")
    print("Default: 4\n")

    while True:
        try:
            size = input("Board size: ").strip()
            if size == "":
                return 4
            size = int(size)
            if size < 2 or size > 20:
                print("Invalid size! Choose between 2 and 20.")
            else:
                return size
        except ValueError:
            print("Please enter a valid number.")


# ---------------- GAME LOGIC ---------------- #
def spawn_tile(board, SIZE):
    empty = [(r, c) for r in range(SIZE) for c in range(SIZE) if board[r][c] == 0]
    if empty:
        r, c = random.choice(empty)
        board[r][c] = 2 if random.random() < 0.9 else 4


def print_board(board, score, SIZE):
    clear_screen()
    print("=========== 2048 ===========")
    print(f" SCORE: {score}")
    print(f" BOARD: {SIZE} x {SIZE}")
    print("============================\n")

    for row in board:
        print("+----" * SIZE + "+")
        print("".join(f"|{v:^4}" if v != 0 else "|    " for v in row) + "|")
    print("+----" * SIZE + "+")
    print("\nMove with W/A/S/D, press Q to quit.\n")


def compress(row, SIZE):
    new_row = [n for n in row if n != 0]
    new_row += [0] * (SIZE - len(new_row))
    return new_row


def merge(row, SIZE):
    score_gain = 0
    for i in range(SIZE - 1):
        if row[i] != 0 and row[i] == row[i + 1]:
            row[i] *= 2
            row[i + 1] = 0
            score_gain += row[i]
    return row, score_gain


def move_left(board, SIZE):
    new_board = []
    score_gain = 0
    for row in board:
        row = compress(row, SIZE)
        row, gained = merge(row, SIZE)
        score_gain += gained
        row = compress(row, SIZE)
        new_board.append(row)
    return new_board, score_gain


def move_right(board, SIZE):
    new_board = []
    score_gain = 0
    for row in board:
        row = row[::-1]
        row = compress(row, SIZE)
        row, gained = merge(row, SIZE)
        score_gain += gained
        row = compress(row, SIZE)
        new_board.append(row[::-1])
    return new_board, score_gain


def move_up(board, SIZE):
    rotated = list(map(list, zip(*board)))
    moved, gained = move_left(rotated, SIZE)
    return list(map(list, zip(*moved))), gained


def move_down(board, SIZE):
    rotated = list(map(list, zip(*board)))
    moved, gained = move_right(rotated, SIZE)
    return list(map(list, zip(*moved))), gained


def moves_available(board, SIZE):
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
    SIZE = choose_board_size()

    board = [[0]*SIZE for _ in range(SIZE)]
    score = 0

    spawn_tile(board, SIZE)
    spawn_tile(board, SIZE)

    while True:
        print_board(board, score, SIZE)
        key = get_key()

        if key == "q":
            print("Thanks for playing!")
            sys.exit(0)

        if key not in ("w", "a", "s", "d"):
            continue

        if key == "w": board, gained = move_up(board, SIZE)
        if key == "s": board, gained = move_down(board, SIZE)
        if key == "a": board, gained = move_left(board, SIZE)
        if key == "d": board, gained = move_right(board, SIZE)

        score += gained

        # Always spawn a new tile every key press
        spawn_tile(board, SIZE)

        if not moves_available(board, SIZE):
            print_board(board, score, SIZE)
            print("GAME OVER.")
            break


if __name__ == "__main__":
    main()
