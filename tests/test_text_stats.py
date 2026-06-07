"""Tests for text statistics logic and CLI formatting."""

from text_tool.cli import format_statistics
from text_tool.core.text_stats import TextStatistics, analyze_text


def test_analyze_text_counts_basic_metrics() -> None:
    statistics = analyze_text("Hello world! Python is fun.")

    assert statistics.characters == 27
    assert statistics.words == 5
    assert statistics.sentences == 2
    assert statistics.average_word_length == 4.2


def test_analyze_text_handles_empty_text() -> None:
    statistics = analyze_text("")

    assert statistics == TextStatistics(
        characters=0,
        words=0,
        sentences=0,
        average_word_length=0.0,
    )


def test_format_statistics_uses_expected_terminal_output() -> None:
    statistics = TextStatistics(
        characters=10,
        words=2,
        sentences=1,
        average_word_length=4.5,
    )

    assert format_statistics(statistics) == (
        "characters: 10\n" "words: 2\n" "sentences: 1\n" "average_word_length: 4.50"
    )
