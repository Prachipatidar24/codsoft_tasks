import math
HUMAN = 'X'
AI = 'O'
EMPTY = ' '
def print_board(board):
    print("\n")
    for row in board:
        print('|'.join(row))
        print('-' * 5)
def check_winner(board):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != EMPTY:
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != EMPTY:
            return board[0][i]
    if board[0][0] == board[1][1] == board[2][2] != EMPTY:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != EMPTY:
        return board[0][2]
    return None
def is_board_full(board):
    return all(cell != EMPTY for row in board for cell in row)
def get_available_moves(board):
    moves = []
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                moves.append((i, j))
    return moves
def minimax(board, depth, is_maximizing):
    winner = check_winner(board)
    if winner == AI:
        return 1
    elif winner == HUMAN:
        return -1
    elif is_board_full(board):
        return 0
    if is_maximizing:
        best_score = -math.inf
        for (i, j) in get_available_moves(board):
            board[i][j] = AI
            score = minimax(board, depth + 1, False)
            board[i][j] = EMPTY
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for (i, j) in get_available_moves(board):
            board[i][j] = HUMAN
            score = minimax(board, depth + 1, True)
            board[i][j] = EMPTY
            best_score = min(score, best_score)
        return best_score
def get_best_move(board):
    best_score = -math.inf
    move = None
    for (i, j) in get_available_moves(board):
        board[i][j] = AI
        score = minimax(board, 0, False)
        board[i][j] = EMPTY
        if score > best_score:
            best_score = score
            move = (i, j)
    return move
def main():
    board = [[EMPTY for _ in range(3)] for _ in range(3)]
    print("Welcome to Tic-Tac-Toe!")
    print_board(board)
    while True:
        while True:
            try:
                row = int(input("Enter your move row (0-2): "))
                col = int(input("Enter your move column (0-2): "))
                if 0 <= row <= 2 and 0 <= col <= 2:
                    if board[row][col] == EMPTY:
                        board[row][col] = HUMAN
                        break
                    else:
                        print("Cell already occupied. Try again.")
                else:
                    print("Invalid input. Try again.")
            except ValueError:
                print("Invalid input. Enter numbers between 0 and 2.")
        print_board(board)
        winner = check_winner(board)
        if winner or is_board_full(board):
            break
        print("AI is making a move...")
        ai_move = get_best_move(board)
        if ai_move:
            board[ai_move[0]][ai_move[1]] = AI
            print_board(board)
        winner = check_winner(board)
        if winner or is_board_full(board):
            break
    if check_winner(board) == HUMAN:
        print("Congratulations! You win!")
    elif check_winner(board) == AI:
        print("AI wins! Better luck next time.")
    else:
        print("It's a tie!")
if __name__ == "__main__":
    main()