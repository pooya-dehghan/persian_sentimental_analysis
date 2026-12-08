"""Compatibility imports for the original tokenizer module."""

from .preprocessing.normalization import normalize_persian
from .preprocessing.tokenization import tokenizer

__all__ = ["normalize_persian", "tokenizer"]
