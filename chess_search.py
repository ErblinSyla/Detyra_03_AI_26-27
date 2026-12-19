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