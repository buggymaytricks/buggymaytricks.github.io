board = [-1] * 8
# board[2] = 6
print(board)
# print(board[7])
current_column = 1
def safe(row, col):
    for i in range(col):
        prev_rows = board[i]
        prev_column = i

        if prev_rows == -1:
            continue

        if abs(col-prev_column)==abs(row-prev_rows):
            return False

        elif row==prev_rows:
            return False

    return True

def solve(col):
    if col == 8:
        return True

    issafe = False
    for i in range(8):
        issafe = safe(i, col)
        if issafe:
            board[col] = i
            solved = solve(col+1)
            if not solved:
                board[col] = -1
                continue
            if solved:
                return True

    return False

print(solve(5))
print(board)
