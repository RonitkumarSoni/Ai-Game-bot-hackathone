import time
import math
from typing import List, Tuple, Optional, Sequence

# Constants
ROWS = 12
COLS = 8
SIZE = ROWS * COLS
TIME_LIMIT = 0.92
MAX_DEPTH = 32

# Precompute Neighbors
def get_neighbors_p(idx_flat):
    r = idx_flat // COLS
    c = idx_flat % COLS
    res = []
    if r > 0: res.append((r - 1) * COLS + c)
    if r + 1 < ROWS: res.append((r + 1) * COLS + c)
    if c > 0: res.append(r * COLS + (c - 1))
    if c + 1 < COLS: res.append(r * COLS + (c + 1))
    return res

NEIGHBORS_MAP = [get_neighbors_p(i) for i in range(SIZE)]
CM_MAP = [len(n) for n in NEIGHBORS_MAP]

# Transposition Table & Killer Heuristic
TT = {}
KILLER_TABLE = {} # [depth] = set of move_idx

def get_hash(board):
    return hash(tuple(board))

def apply_move(board, move_idx, player_id):
    new_board = list(board)
    new_board[move_idx * 2] = player_id
    new_board[move_idx * 2 + 1] += 1
    
    q = [move_idx] if new_board[move_idx * 2 + 1] >= CM_MAP[move_idx] else []
    while q:
        curr_idx = q.pop(0)
        cnt = new_board[curr_idx * 2 + 1]
        cm = CM_MAP[curr_idx]
        if cnt < cm: continue
        new_board[curr_idx * 2 + 1] -= cm
        new_board[curr_idx * 2] = -1 if new_board[curr_idx * 2 + 1] == 0 else -1
        for n_idx in NEIGHBORS_MAP[curr_idx]:
            new_board[n_idx * 2] = player_id
            new_board[n_idx * 2 + 1] += 1
            if new_board[n_idx * 2 + 1] >= CM_MAP[n_idx]:
                if n_idx not in q: q.append(n_idx)
    return new_board

def evaluate(board, player_id):
    enemy = 1 - player_id
    p0, p1 = False, False
    score = 0
    my_cells, en_cells, my_orbs, en_orbs = 0, 0, 0, 0
    for i in range(0, SIZE * 2, 2):
        owner, count = board[i], board[i+1]
        if owner == 0: p0 = True
        elif owner == 1: p1 = True
        if owner == player_id:
            my_cells += 1; my_orbs += count
            if count == CM_MAP[i // 2] - 1: score += 15
        elif owner == enemy:
            en_cells += 1; en_orbs += count
            if count == CM_MAP[i // 2] - 1: score -= 15
    if player_id == 0 and not p1 and p0: return 1000000
    if player_id == 1 and not p0 and p1: return 1000000
    if player_id == 0 and not p0 and p1: return -1000000
    if player_id == 1 and not p1 and p0: return -1000000
    score += 25 * (my_cells - en_cells) + 10 * (my_orbs - en_orbs)
    for c_idx in [0, COLS-1, (ROWS-1)*COLS, SIZE-1]:
        if board[c_idx*2] == player_id: score += 30
        elif board[c_idx*2] == enemy: score -= 30
    return score

def minimax(board, depth, alpha, beta, maximizing, root_p, current_p, start_time):
    if time.perf_counter() - start_time >= TIME_LIMIT: raise TimeoutError
    h = get_hash(board)
    if h in TT:
        entry = TT[h]
        if entry['depth'] >= depth:
            if entry['flag'] == 'EXACT': return entry['val']
            if entry['flag'] == 'LOWER' and entry['val'] >= beta: return entry['val']
            if entry['flag'] == 'UPPER' and entry['val'] <= alpha: return entry['val']
    if depth == 0: return evaluate(board, root_p)
    moves = [i for i in range(SIZE) if board[i*2] == -1 or board[i*2] == current_p]
    if not moves: return evaluate(board, root_p)
    
    # Move Ordering
    killer = KILLER_TABLE.get(depth, -1)
    moves.sort(key=lambda m: (m == killer, CM_MAP[m] == 2, CM_MAP[m] == 3), reverse=True)
    best_val = -2000000 if maximizing else 2000000
    if maximizing:
        for mv in moves:
            child = apply_move(board, mv, current_p)
            val = minimax(child, depth-1, alpha, beta, False, root_p, 1-current_p, start_time)
            if val > best_val: best_val = val
            alpha = max(alpha, best_val)
            if beta <= alpha:
                KILLER_TABLE[depth] = mv
                break
    else:
        for mv in moves:
            child = apply_move(board, mv, current_p)
            val = minimax(child, depth-1, alpha, beta, True, root_p, 1-current_p, start_time)
            if val < best_val: best_val = val
            beta = min(beta, best_val)
            if beta <= alpha:
                KILLER_TABLE[depth] = mv
                break
    flag = 'EXACT'
    if best_val <= alpha: flag = 'UPPER'
    elif best_val >= beta: flag = 'LOWER'
    TT[h] = {'val': best_val, 'depth': depth, 'flag': flag}
    return best_val

def get_move(state, player_id):
    start_time = time.perf_counter()
    board = [-1, 0] * SIZE
    for r in range(ROWS):
        for c in range(COLS):
            owner, count = state[r][c]
            idx = (r * COLS + c) * 2
            board[idx] = owner if owner is not None else -1
            board[idx + 1] = count
    
    # Opening Book: Take corners
    for c_idx in [0, COLS-1, (ROWS-1)*COLS, SIZE-1]:
        if board[c_idx*2] == -1: return (c_idx // COLS, c_idx % COLS)
            
    moves = [i for i in range(SIZE) if board[i*2] == -1 or board[i*2] == player_id]
    if not moves: return (0, 0)
    best_move_idx = moves[0]
    for depth in range(1, 12):
        try:
            curr_best_idx, curr_best_val = best_move_idx, -2000000
            for mv in moves:
                if time.perf_counter() - start_time >= TIME_LIMIT: raise TimeoutError
                child = apply_move(board, mv, player_id)
                val = minimax(child, depth-1, -2000000, 2000000, False, player_id, 1-player_id, start_time)
                if val > curr_best_val: curr_best_val, curr_best_idx = val, mv
            best_move_idx = curr_best_idx
        except TimeoutError: break
        except: break
    return (best_move_idx // COLS, best_move_idx % COLS)

if __name__ == "__main__":
    s = [[(None, 0) for _ in range(COLS)] for _ in range(ROWS)]
    print(get_move(s, 0))
