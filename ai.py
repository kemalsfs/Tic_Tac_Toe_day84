import random

WIN_COMBINATIONS = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
]


def check_win(board, player):
    """Checks if the specified player has 3 in a row on the board."""
    for a, b, c in WIN_COMBINATIONS:
        if board[a] == board[b] == board[c] == player:
            return True
    return False


def is_board_full(board):
    """Checks if the board has no empty positions left."""
    return all(cell in ('X', 'O') for cell in board)


def get_available_moves(board):
    """Returns a list of 0-based indices for all unoccupied positions."""
    return [i for i, cell in enumerate(board) if cell not in ('X', 'O')]


class TicTacToeAI:
    """
    Tic-Tac-Toe AI supporting three difficulty levels:
    - 'hard': Always plays the optimal move using Minimax (impossible to beat).
    - 'easy': Deliberately plays the worst possible move using Minimax.
    - 'medium': Picks a random move that does not result in an immediate loss on the next turn.
    """

    def __init__(self, symbol='O', opponent_symbol='X', difficulty='medium'):
        self.symbol = symbol
        self.opponent_symbol = opponent_symbol
        self.difficulty = difficulty.lower()

    def get_move(self, board):
        """Returns the chosen 0-based index (0-8) based on configured difficulty."""
        if self.difficulty == 'hard':
            return self.get_best_move(board)
        elif self.difficulty == 'easy':
            return self.get_worst_move(board)
        else:  # 'medium' or default
            return self.get_medium_move(board)

    def minimax(self, board, depth, is_maximizing):
        """
        Minimax algorithm with depth-adjusted scoring.
        AI win -> (+10 - depth)
        Opponent win -> (-10 + depth)
        Draw -> 0
        """
        if check_win(board, self.symbol):
            return 10 - depth
        if check_win(board, self.opponent_symbol):
            return -10 + depth
        if is_board_full(board):
            return 0

        available = get_available_moves(board)

        if is_maximizing:
            best_score = float('-inf')
            for move in available:
                original = board[move]
                board[move] = self.symbol
                score = self.minimax(board, depth + 1, False)
                board[move] = original
                if score > best_score:
                    best_score = score
            return best_score
        else:
            worst_score = float('inf')
            for move in available:
                original = board[move]
                board[move] = self.opponent_symbol
                score = self.minimax(board, depth + 1, True)
                board[move] = original
                if score < worst_score:
                    worst_score = score
            return worst_score

    def get_best_move(self, board):
        """Selects the optimal move using Minimax (maximizing score)."""
        available = get_available_moves(board)
        if not available:
            return None

        best_score = float('-inf')
        best_moves = []

        for move in available:
            original = board[move]
            board[move] = self.symbol
            score = self.minimax(board, 0, False)
            board[move] = original

            if score > best_score:
                best_score = score
                best_moves = [move]
            elif score == best_score:
                best_moves.append(move)

        return random.choice(best_moves)

    def get_worst_move(self, board):
        """Selects the worst possible move using Minimax (minimizing score for AI)."""
        available = get_available_moves(board)
        if not available:
            return None

        worst_score = float('inf')
        worst_moves = []

        for move in available:
            original = board[move]
            board[move] = self.symbol
            score = self.minimax(board, 0, False)
            board[move] = original

            if score < worst_score:
                worst_score = score
                worst_moves = [move]
            elif score == worst_score:
                worst_moves.append(move)

        return random.choice(worst_moves)

    def get_medium_move(self, board):
        """
        Selects a move for Medium difficulty:
        1. If AI has an immediate winning move, takes it.
        2. Otherwise, selects randomly from moves that do not lead to an
           instant loss on the opponent's next turn (e.g. blocks opponent threats).
        3. If all moves lead to an immediate loss, falls back to random available move.
        """
        available = get_available_moves(board)
        if not available:
            return None

        # 1. Check for immediate winning moves for AI
        winning_moves = []
        for move in available:
            orig = board[move]
            board[move] = self.symbol
            if check_win(board, self.symbol):
                winning_moves.append(move)
            board[move] = orig

        if winning_moves:
            return random.choice(winning_moves)

        # 2. Filter for safe moves (moves after which opponent cannot win immediately)
        safe_moves = []
        for move in available:
            orig_move_val = board[move]
            board[move] = self.symbol

            opponent_can_win = False
            opponent_available = get_available_moves(board)
            for opp_move in opponent_available:
                orig_opp_val = board[opp_move]
                board[opp_move] = self.opponent_symbol
                if check_win(board, self.opponent_symbol):
                    opponent_can_win = True
                board[opp_move] = orig_opp_val
                if opponent_can_win:
                    break

            board[move] = orig_move_val

            if not opponent_can_win:
                safe_moves.append(move)

        if safe_moves:
            return random.choice(safe_moves)
        return random.choice(available)
