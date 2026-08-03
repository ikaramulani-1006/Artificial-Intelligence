N = 8
board = []
for i in range(N):
    row = []
    for j in range(N):
        row.append("_")
    board.append(row)

def is_safe(r, c):
    
    for i in range(r):
        if board[i][c] == "Q":
            return False
        
    i = r - 1
    j = c - 1
    while i >= 0 and j >= 0:
        if board[i][j] == "Q":
            return False
        i -= 1
        j -= 1

    i = r - 1
    j = c + 1
    while i >= 0 and j < N:
        if board[i][j] == "Q":
            return False
        i -= 1
        j += 1
    return True

def dfs(r):
    if r == N:
        for row in board:
            print(" ".join(row))
        return True

    for col in range(N):
        if is_safe(r, col):
            board[r][col] = "Q"
            if dfs(r + 1):
                return True
            board[r][col] = "_"  
    return False
dfs(0)