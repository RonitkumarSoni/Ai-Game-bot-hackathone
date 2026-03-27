import time
import copy
from typing import List, Tuple, Sequence

# We will import the get_move functions from the bots we are testing
import sys
import os

ROWS = 12
COLS = 8

Cell = Tuple[int, int]  # (owner, count) where owner is 0, 1 or None


def create_empty_board():
    return [[(None, 0) for _ in range(COLS)] for _ in range(ROWS)]


def print_board(board):
    print("+" + "---+" * COLS)
    for r in range(ROWS):
        row_str = "|"
        for c in range(COLS):
            owner, count = board[r][c]
            if owner is None:
                row_str += "   |"
            else:
                char = 'X' if owner == 0 else 'O'
                row_str += f" {char}{count} |"
        print(row_str)
        print("+" + "---+" * COLS)


def get_neighbors(r, c):
    neighbors = []
    if r > 0: neighbors.append((r - 1, c))
    if r + 1 < ROWS: neighbors.append((r + 1, c))
    if c > 0: neighbors.append((r, c - 1))
    if c + 1 < COLS: neighbors.append((r, c + 1))
    return neighbors


def critical_mass(r, c):
    return len(get_neighbors(r, c))


def apply_move(board, move, player_id):
    r, c = move
    owner, count = board[r][c]

    if owner is not None and owner != player_id:
        raise ValueError(f"Invalid move {move} for player {player_id}.")

    board[r][c] = (player_id, count + 1)
    q = []
    if board[r][c][1] >= critical_mass(r, c):
        q.append((r, c))

    while q:
        cr, cc = q.pop(0)
        owner, orb_count = board[cr][cc]
        cm = critical_mass(cr, cc)

        if orb_count < cm:
            continue

        # Explode
        board[cr][cc] = (None, orb_count - cm)
        if board[cr][cc][1] == 0:
            board[cr][cc] = (None, 0)

        for nr, nc in get_neighbors(cr, cc):
            n_owner, n_count = board[nr][nc]
            board[nr][nc] = (owner, n_count + 1)
            if board[nr][nc][1] >= critical_mass(nr, nc):
                if (nr, nc) not in q:
                    q.append((nr, nc))


def check_winner(board):
    has_0 = False
    has_1 = False
    for r in range(ROWS):
        for c in range(COLS):
            owner, count = board[r][c]
            if owner == 0 and count > 0: has_0 = True
            if owner == 1 and count > 0: has_1 = True

    if has_0 and not has_1: return 0
    if has_1 and not has_0: return 1
    return None


def run_match(bot0_func, bot1_func):
    board = create_empty_board()
    turn = 0
    moves_played = 0

    print("=== STARTING GAME ===")
    
    while True:
        moves_played += 1
        current_bot = bot0_func if turn == 0 else bot1_func
        
        start_time = time.time()
        try:
            # We copy the board so bots can't modify the real one
            state_copy = [[cell for cell in row] for row in board]
            move = current_bot(state_copy, turn)
        except Exception as e:
            print(f"Player {turn} crashed! Exception: {e}")
            return 1 - turn # Other player wins
            
        end_time = time.time()
        time_taken = end_time - start_time
        
        # Check time limit
        if time_taken > 1.0:
            print(f"TIMEOUT! Player {turn} took {time_taken:.3f}s. Limit is 1s.")
            return 1 - turn

        print(f"Turn {moves_played}: Player {turn} plays {move} ({time_taken:.3f}s)")
        
        try:
            apply_move(board, move, turn)
        except ValueError as e:
            print(f"ILLEGAL MOVE! Player {turn} played {move}. Error: {e}")
            return 1 - turn

        # Check for winner (only after both players have at least 1 move)
        if moves_played > 2:
            winner = check_winner(board)
            if winner is not None:
                print_board(board)
                print(f"Player {winner} wins on turn {moves_played}!")
                return winner

        turn = 1 - turn

        # Failsafe for infinite games
        if moves_played > 2000:
            print("Game drawn due to length limit.")
            return -1

if __name__ == "__main__":
    print("Welcome to Critical Mass Simulator")
    print("Loading bots...")
    
    import sys
    import os
    # Add root folder to sys.path so we can import bots
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    
    try:
        from src.dev_bot import get_move as dev_bot
        from src.baseline_bot import get_move as base_bot
        
        print("Starting match: Optimized Dev Bot (Player 0) vs Baseline Starter Bot (Player 1)")
        run_match(dev_bot, base_bot)

    except ImportError as e:
        print(f"Failed to load bots: {e}")
        print("Make sure src/dev_bot.py and critical_mass_submission_pack/teamname_bot.py exist.")

