# ігрове поле для гри в хрестики-нулики 
import colorama
import random

colorama.init(autoreset=True)

LEN_BOARD = 3
BOARD = []
BOARD_REVERSE = []
USER_1 = colorama.Fore.BLUE + "X" + colorama.Fore.RESET
USER_2 = colorama.Fore.RED + "O" + colorama.Fore.RESET

for _ in range(LEN_BOARD):
    row = []
    for _ in range(LEN_BOARD):
        row.append(" ")

    BOARD.append(row)
    BOARD_REVERSE.append(row.copy())

user = 1 
while True:
    board = []
    for row in BOARD:
        board.append("|".join(row))

    board_str = "\n-----\n".join(board)
    print("\n" + board_str)

    if [USER_1] * LEN_BOARD in BOARD or [USER_2] * LEN_BOARD in BOARD:
        print(f"\nГравець № {1 if user == 2 else 2} переміг!\n")
        break

    for i in range(LEN_BOARD):
        for j in range(LEN_BOARD):
            BOARD_REVERSE[i][j] = BOARD[j][i]

    if [USER_1] * LEN_BOARD in BOARD_REVERSE or [USER_2] * LEN_BOARD in BOARD_REVERSE:
        print(f"\nГравець № {1 if user == 2 else 2} виграв цей раунд!\n")
        break

    win_line_1 = []
    for i in range(LEN_BOARD):
        win_line_1.append(BOARD[i][i])

    win_line_2 = []
    for i in range(LEN_BOARD):
        win_line_2.append(BOARD[i][LEN_BOARD - i - 1])

    if (win_line_1 in [[USER_1] * LEN_BOARD, [USER_2] * LEN_BOARD] or
        win_line_2 in [[USER_1] * LEN_BOARD, [USER_2] * LEN_BOARD]):
        print(f"\nГравець № {1 if user == 2 else 2} виграв цей раунд!\n")
        break

    is_free = False
    for line in BOARD:
        if " " in line:
            is_free = True

    if not is_free:
        print("\nВиграла дружба 😎\n")
        break

    if user == 1:
        coord = input(f"\nГравець № {user} введи координату клітини через пробіл: ")
        x, y = coord.split()
    else:
        print("\nХід комп'ютера...")
        move_found = False
        x, y = 0, 0

        for target in [USER_2], [USER_1]:
            if move_found:
                break

            for r in range(LEN_BOARD):
                if BOARD[r].count(target) == 2 and BOARD[r].count(" ") == 1:
                    c = BOARD[r].index(" ")
                    x, y = c + 1, r + 1
                    move_found = True
                    break

            if not move_found:
                for c in range(LEN_BOARD):
                    col = [BOARD[r][c] for r in range(LEN_BOARD)]
                    if col.count(target) == 2 and col.count(" ") == 1:
                        r = col.index(" ")
                        x, y = c + 1, r + 1
                        move_found = True
                        break

            if not move_found:
                diag1 = [BOARD[i][i] for i in range(LEN_BOARD)]
                if diag1.count(target) == 2 and diag1.count(" ") == 1:
                    idx = diag1.index(" ")
                    x, y = idx + 1, idx + 1
                    move_found = True

            # Перевірка побічної діагоналі (справа наліво)
            if not move_found:
                diag2 = [BOARD[i][LEN_BOARD - 1 - i] for i in range(LEN_BOARD)]
                if diag2.count(target) == 2 and diag2.count(" ") == 1:
                    idx = diag2.index(" ")
                    x, y = (LEN_BOARD - 1 - idx) + 1, idx + 1
                    move_found = True

        if not move_found:
            if BOARD[1][1] == " ":
                x, y = 2, 2
                move_found = True

        if not move_found:
            corners = [(1, 1), (3, 1), (1, 3), (3, 3)]
            free_corners = [(cx, cy) for cx, cy in corners if BOARD[cy - 1][cx - 1] == " "]
            if free_corners:
                x, y = random.choice(free_corners)
                move_found = True

        if not move_found:
            free_cells = []
            for r in range(LEN_BOARD):
                for c in range(LEN_BOARD):
                    if BOARD[r][c] == " ":
                        free_cells.append((c + 1, r + 1))
            x, y = random.choice(free_cells)

    if BOARD[int(y) - 1][int(x) - 1] != " ":
        print(colorama.Fore.RED + "\nЦя клітина вже зайнята, Вибери іншу.\n")
        continue

    if user == 1:
        BOARD[int(y) - 1][int(x) - 1] = USER_1
        user = 2
    else:
        BOARD[int(y) - 1][int(x) - 1] = USER_2
        user = 1

print("\n----------------------------------------\n")
