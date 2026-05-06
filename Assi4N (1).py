def is_safe(board, row, col, n):

    # check column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # check left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # check right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


def solve(board, row, n):
    if row == n:
        print(board)
        return True

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1
            solve(board, row + 1, n)
            board[row][col] = 0   # backtrack

    return False


n = int(input("Enter N: "))
board = [[0]*n for _ in range(n)]

solve(board, 0, n)