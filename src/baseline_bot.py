"""
Critical Mass / Chain Reaction original starter bot (Baseline).
"""
from __future__ import annotations
import math
import time
from collections import deque
from copy import deepcopy
from typing import List, Optional, Sequence, Tuple

ROWS = 12
COLS = 8
TIME_LIMIT = 0.90
MAX_DEPTH = 3      # Keep it simple for baseline

Cell = Tuple[Optional[int], int]
Board = List[List[Cell]]

def in_bounds(r: int, c: int) -> bool: return 0 <= r < ROWS and 0 <= c < COLS
def neighbors(r: int, c: int) -> List[Tuple[int, int]]:
    res = []
    if r > 0: res.append((r-1, c))
    if r+1 < ROWS: res.append((r+1, c))
    if c > 0: res.append((r, c-1))
    if c+1 < COLS: res.append((r, c+1))
    return res
def critical_mass(r: int, c: int) -> int: return len(neighbors(r, c))
def clone_board(state: Sequence[Sequence[Cell]]) -> Board: return [[(o, n) for o, n in row] for row in state]
def valid_moves(board: Sequence[Sequence[Cell]], p_id: int) -> List[Tuple[int, int]]:
    return [(r, c) for r in range(ROWS) for c in range(COLS) if board[r][c][0] in (None, p_id)]
def has_player_presence(board: Sequence[Sequence[Cell]], p_id: int) -> bool:
    return any(c[0] == p_id and c[1] > 0 for r in board for c in r)
def is_terminal(board: Sequence[Sequence[Cell]]) -> Tuple[bool, Optional[int]]:
    p0, p1 = has_player_presence(board, 0), has_player_presence(board, 1)
    if p0 and not p1: return True, 0
    if p1 and not p0: return True, 1
    return False, None
def apply_move(board: Sequence[Sequence[Cell]], move: Tuple[int, int], p_id: int) -> Board:
    r, c = move
    new_board = clone_board(board)
    o, count = new_board[r][c]
    new_board[r][c] = (p_id, count + 1)
    q = deque([(r, c)]) if new_board[r][c][1] >= critical_mass(r, c) else deque()
    while q:
        cr, cc = q.popleft()
        o, cnt = new_board[cr][cc]
        cm = critical_mass(cr, cc)
        if cnt < cm: continue
        new_board[cr][cc] = (None, cnt - cm)
        for nr, nc in neighbors(cr, cc):
            new_board[nr][nc] = (p_id, new_board[nr][nc][1]+1)
            if new_board[nr][nc][1] >= critical_mass(nr, nc): q.append((nr, nc))
    return new_board
def evaluate(board: Sequence[Sequence[Cell]], p_id: int) -> float:
    t, w = is_terminal(board)
    if t: return 1e9 if w == p_id else -1e9
    return sum(c[1] if c[0] == p_id else -c[1] for r in board for c in r)
def minimax(board, d, a, b, mx, rp, cp, st):
    if time.perf_counter() - st >= TIME_LIMIT: raise TimeoutError
    if d == 0 or is_terminal(board)[0]: return evaluate(board, rp)
    moves = valid_moves(board, cp)
    if mx:
        val = -math.inf
        for mv in moves:
            val = max(val, minimax(apply_move(board, mv, cp), d-1, a, b, False, rp, 1-cp, st))
            a = max(a, val)
            if b <= a: break
        return val
    else:
        val = math.inf
        for mv in moves:
            val = min(val, minimax(apply_move(board, mv, cp), d-1, a, b, True, rp, 1-cp, st))
            b = min(b, val)
            if b <= a: break
        return val
def get_move(state: Sequence[Sequence[Cell]], p_id: int) -> Tuple[int, int]:
    st = time.perf_counter()
    board = clone_board(state)
    moves = valid_moves(board, p_id)
    best_move = moves[0]
    try:
        for d in range(1, MAX_DEPTH + 1):
            best_score = -math.inf
            for mv in moves:
                score = minimax(apply_move(board, mv, p_id), d-1, -math.inf, math.inf, False, p_id, 1-p_id, st)
                if score > best_score: best_score, best_move = score, mv
    except: pass
    return best_move
