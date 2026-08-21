from ai import TicTacToeAI


def print_board(board):
    """Displays the 3x3 Tic-Tac-Toe board."""
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def check_winner(board, player):
    """
    Checks whether the specified player has won the game.
    Returns True if won, False otherwise.
    """
    win_combinations = [
        # Rows
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        # Columns
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        # Diagonals
        (0, 4, 8),
        (2, 4, 6),
    ]
    for combo in win_combinations:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == player:
            return True
    return False


def is_board_full(board):
    """Checks if all positions on the board have been played ('X' or 'O')."""
    return all(cell in ('X', 'O') for cell in board)


def get_player_move(player, board):
    """
    Prompts the current player for a move (1-9) and validates the input.
    Returns a valid 0-based index (0-8).
    """
    while True:
        choice = input(f"Player {player}, choose a position (1-9): ").strip()

        if not choice.isdigit():
            print("Invalid input! Please enter a number between 1 and 9.")
            continue

        position = int(choice)
        if position < 1 or position > 9:
            print("Out of range! Please choose a number from 1 to 9.")
            continue

        index = position - 1
        if board[index] in ('X', 'O'):
            print("That spot is already taken! Please pick an open position.")
            continue

        return index


def get_game_mode():
    """Prompts the user to select the game mode."""
    print("\nSelect Game Mode:")
    print("1. Two Player (Human vs Human)")
    print("2. Single Player (Human vs AI)")
    print("3. Exit Game")
    while True:
        choice = input("Enter choice (1, 2, or 3): ").strip()
        if choice in ('1', '2', '3'):
            return choice
        print("Invalid choice! Please enter 1, 2, or 3.")


def get_ai_difficulty():
    """Prompts the user to select the AI difficulty."""
    print("\nSelect AI Difficulty:")
    print("1. Easy (Makes the worst moves)")
    print("2. Medium (Random safe moves)")
    print("3. Hard (Best moves - Unbeatable)")
    difficulty_map = {'1': 'easy', '2': 'medium', '3': 'hard'}
    while True:
        choice = input("Enter choice (1-3): ").strip()
        if choice in difficulty_map:
            return difficulty_map[choice]
        print("Invalid choice! Please enter 1, 2, or 3.")


def get_player_symbol():
    """Prompts the player to choose whether they want to play as X or O."""
    print("\nChoose your symbol:")
    print("1. X (Plays first)")
    print("2. O (Plays second)")
    while True:
        choice = input("Enter choice (1 or 2): ").strip()
        if choice == '1':
            return 'X'
        elif choice == '2':
            return 'O'
        print("Invalid choice! Please enter 1 or 2.")


def get_post_game_choice():
    """Prompts the user for their next action after a match ends."""
    print("\nWhat would you like to do next?")
    print("1. Play again (Same mode & settings)")
    print("2. Main menu (Change mode / difficulty)")
    print("3. Exit game")
    while True:
        choice = input("Enter choice (1, 2, or 3): ").strip()
        if choice in ('1', 'play again', 'p', 'r'):
            return 'replay'
        elif choice in ('2', 'main menu', 'menu', 'm'):
            return 'menu'
        elif choice in ('3', 'exit', 'quit', 'q', 'n'):
            return 'exit'
        print("Invalid choice! Please enter 1, 2, or 3.")


def setup_game():
    """Displays title header, guides setup, and returns the match configuration."""
    print("\n" + "=" * 36)
    print("         TIC-TAC-TOE GAME")
    print("=" * 36)

    mode = get_game_mode()
    if mode == '3':
        return None

    if mode == '2':
        difficulty = get_ai_difficulty()
        human_symbol = get_player_symbol()
        ai_symbol = 'O' if human_symbol == 'X' else 'X'
        ai = TicTacToeAI(symbol=ai_symbol, opponent_symbol=human_symbol, difficulty=difficulty)
        desc = f"Single Player vs AI ({difficulty.capitalize()}) - You are '{human_symbol}', AI is '{ai_symbol}'."
        return {
            'mode': '2',
            'human_symbol': human_symbol,
            'ai_symbol': ai_symbol,
            'ai': ai,
            'desc': desc
        }
    else:
        desc = "2 Players (Player 1: 'X', Player 2: 'O')."
        return {
            'mode': '1',
            'human_symbol': None,
            'ai_symbol': None,
            'ai': None,
            'desc': desc
        }


def play_round(config):
    """Runs a single round of Tic-Tac-Toe based on the given configuration."""
    mode = config['mode']
    human_symbol = config['human_symbol']
    ai_symbol = config['ai_symbol']
    ai = config['ai']

    print(f"\nGame setup: {config['desc']}")
    print("Choose numbers 1-9 to place your mark.")

    board = [str(i) for i in range(1, 10)]
    current_player = 'X'

    print_board(board)

    while True:
        if mode == '2' and current_player == ai_symbol:
            print(f"🤖 AI ({ai_symbol}) is choosing a move...")
            move_index = ai.get_move(board)
            board[move_index] = ai_symbol
            print(f"🤖 AI placed '{ai_symbol}' at position {move_index + 1}.")
        else:
            move_index = get_player_move(current_player, board)
            board[move_index] = current_player

        print_board(board)

        if check_winner(board, current_player):
            if mode == '2':
                if current_player == human_symbol:
                    print("🎉 Congratulations! You won! 🎉")
                else:
                    print("🤖 AI won the game! Better luck next time!")
            else:
                print(f"🎉 Congratulations! Player {current_player} wins! 🎉")
            break

        if is_board_full(board):
            print("It's a draw! Well played.")
            break

        # Switch players
        current_player = 'O' if current_player == 'X' else 'X'


def main():
    """Main application loop with replay and main menu options."""
    while True:
        config = setup_game()
        if config is None:
            print("\nThanks for playing Tic-Tac-Toe! Goodbye.")
            break

        while True:
            play_round(config)
            next_action = get_post_game_choice()

            if next_action == 'replay':
                print("\n" + "-" * 36)
                print(" Restarting game with same settings...")
                print("-" * 36)
                continue
            elif next_action == 'menu':
                break
            elif next_action == 'exit':
                print("\nThanks for playing Tic-Tac-Toe! Goodbye.")
                return


if __name__ == "__main__":
    main()
