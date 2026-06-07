"""Command line interface for text statistics."""

from __future__ import annotations

import argparse

from text_tool.core.text_stats import TextStatistics, analyze_text


def build_parser() -> argparse.ArgumentParser:
    """Create and configure the CLI argument parser."""
    parser = argparse.ArgumentParser(description="Analyze basic text statistics.")
    parser.add_argument("text", help="Text to analyze.")
    return parser


def format_statistics(statistics: TextStatistics) -> str:
    """Format statistics for terminal output."""
    return "\n".join(
        [
            f"characters: {statistics.characters}",
            f"words: {statistics.words}",
            f"sentences: {statistics.sentences}",
            f"average_word_length: {statistics.average_word_length:.2f}",
        ]
    )


def main() -> None:
    """Run the CLI application."""
    parser = build_parser()
    args = parser.parse_args()
    statistics = analyze_text(args.text)
    print(format_statistics(statistics))


if __name__ == "__main__":
    main()
