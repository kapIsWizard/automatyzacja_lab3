"""Utilities for calculating basic text statistics."""

from __future__ import annotations

from dataclasses import dataclass
import re


WORD_PATTERN = re.compile(r"\b[\w'-]+\b", re.UNICODE)
SENTENCE_PATTERN = re.compile(r"[.!?]+")


@dataclass(frozen=True)
class TextStatistics:
    """Calculated text metrics."""

    characters: int
    words: int
    sentences: int
    average_word_length: float


def analyze_text(text: str) -> TextStatistics:
    """Calculate basic statistics for provided text."""
    words = WORD_PATTERN.findall(text)
    sentence_marks = SENTENCE_PATTERN.findall(text)
    word_count = len(words)
    total_word_length = sum(len(word) for word in words)
    average_word_length = total_word_length / word_count if word_count else 0.0

    return TextStatistics(
        characters=len(text),
        words=word_count,
        sentences=len(sentence_marks) or int(bool(text.strip())),
        average_word_length=average_word_length,
    )
