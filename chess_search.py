"""MiniMax and Alpha-Beta search for the supplied chess endgame."""
from __future__ import annotations

import argparse
import csv
import json
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable

import chess

START_FEN = "8/5pk1/6p1/3q4/3P4/5Q2/5PK1/8 w - - 0 1"
MATE = 100_000
VALUES = {chess.PAWN: 100, chess.KNIGHT: 320, chess.BISHOP: 330,
          chess.ROOK: 500, chess.QUEEN: 900, chess.KING: 0}


def evaluate(board: chess.Board) -> int:
    """Static score in centipawns from White's view (material, placement, safety, mobility)."""
    if board.is_checkmate():
        return -MATE if board.turn == chess.WHITE else MATE
    if board.is_game_over(claim_draw=True):
        return 0
    score = 0
    for sq, piece in board.piece_map().items():
        sign = 1 if piece.color == chess.WHITE else -1
        rank = chess.square_rank(sq) if piece.color == chess.WHITE else 7 - chess.square_rank(sq)
        file_center = 3.5 - abs(3.5 - chess.square_file(sq))
        rank_center = 3.5 - abs(3.5 - chess.square_rank(sq))
        positional = 0
        if piece.piece_type == chess.PAWN:
            positional = rank * 8 + int(file_center * 2)
        elif piece.piece_type in (chess.KNIGHT, chess.BISHOP):
            positional = int((file_center + rank_center) * 5)
        elif piece.piece_type == chess.QUEEN:
            positional = int((file_center + rank_center) * 2)
        elif piece.piece_type == chess.KING:
            # Encourage the king to stay away from enemy queen and central checks.
            enemy_q = board.pieces(chess.QUEEN, not piece.color)
            danger = sum(max(0, 4 - chess.square_distance(sq, q)) for q in enemy_q)
            positional = -danger * 9 + int((3.5 - file_center - rank_center) * 2)
        score += sign * (VALUES[piece.piece_type] + positional)
    # Small mobility term, evaluated for both sides without changing the board.
    side = board.turn
    board.turn = chess.WHITE
    white_mobility = board.pseudo_legal_moves.count()
    board.turn = chess.BLACK
    black_mobility = board.pseudo_legal_moves.count()
    board.turn = side
    score += 2 * (white_mobility - black_mobility)
    # Check and attacked king squares model immediate king safety.
    if board.is_check():
        score += -35 if board.turn == chess.WHITE else 35
    return score


@dataclass
class Result:
    scenario: str
    depth: int
    algorithm: str
    nodes: int
    time_ms: float
    best_move: str
    pv: str
    score_cp: int


def search(board: chess.Board, depth: int, alpha_beta: bool) -> Result:
    nodes = 0
    def visit(d: int, alpha: int, beta: int) -> tuple[int, list[chess.Move]]:
        nonlocal nodes
        nodes += 1
        if d == 0 or board.is_game_over(claim_draw=True):
            return evaluate(board), []
        maximizing = board.turn == chess.WHITE
        best = -10**9 if maximizing else 10**9
        best_line: list[chess.Move] = []
        moves = list(board.legal_moves)
        for move in moves:
            board.push(move)
            value, line = visit(d - 1, alpha, beta)
            board.pop()
            if (maximizing and value > best) or (not maximizing and value < best):
                best, best_line = value, [move] + line
            if alpha_beta:
                if maximizing:
                    alpha = max(alpha, best)
                else:
                    beta = min(beta, best)
                if alpha >= beta:
                    break
        return best, best_line
    t0 = time.perf_counter()
    score, line = visit(depth, -10**9, 10**9)
    elapsed = (time.perf_counter() - t0) * 1000
    pv_board = board.copy()
    pv_tokens = []
    for index, move in enumerate(line):
        if pv_board.turn == chess.WHITE:
            pv_tokens.append(f"{pv_board.fullmove_number}.")
        elif index == 0:
            pv_tokens.append(f"{pv_board.fullmove_number}...")
        pv_tokens.append(pv_board.san(move))
        pv_board.push(move)
    return Result("White to Move" if board.turn else "Black to Move", depth,
                  "Alpha-Beta" if alpha_beta else "MiniMax", nodes, round(elapsed, 3),
                  board.san(line[0]) if line else "—", board.variation_san(line) if line else "—", score)

    
def run(output: Path, depths: list[int]) -> list[Result]:
    results = []
    for white_to_move in (True, False):
        board = chess.Board(START_FEN)
        board.turn = white_to_move
        if not board.is_valid():
            raise ValueError(f"Invalid initial board for {white_to_move=}: {board.status()}")
        for depth in depths:
            # Same move ordering in both algorithms; Alpha-Beta pruning remains directly comparable.
            for ab in (False, True):
                result = search(board, depth, ab)
                results.append(result)
                print(f"{result.scenario} depth {depth} {result.algorithm}: {result.nodes} nodes, {result.time_ms:.3f} ms", flush=True)
    output.mkdir(parents=True, exist_ok=True)
    with (output / "results.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(asdict(results[0]).keys()))
        w.writeheader(); w.writerows(asdict(r) for r in results)
    (output / "results.json").write_text(json.dumps([asdict(r) for r in results], indent=2), encoding="utf-8")
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depths", nargs="+", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--output", type=Path, default=Path("results"))
    args = parser.parse_args()
    if any(d < 1 for d in args.depths):
        parser.error("Depths must be positive integers")
    results = run(args.output, args.depths)
    print("Scenario | Depth | Algorithm | Nodes | Time ms | Best move | PV | Score (cp)")
    for r in results:
        print(f"{r.scenario} | {r.depth} | {r.algorithm} | {r.nodes} | {r.time_ms:.3f} | {r.best_move} | {r.pv} | {r.score_cp}")
    print(f"\nSaved {len(results)} real measurements to {args.output.resolve()}")


if __name__ == "__main__":
    main()
