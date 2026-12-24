#!/usr/bin/env python3
"""Convert strings between camelCase, snake_case, kebab-case, and PascalCase."""

import argparse
import re
import sys


def split_words(text: str) -> list[str]:
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
    text = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1 \2", text)
    return [w.lower() for w in re.split(r"[^A-Za-z0-9]+", text) if w]


def convert(text: str, style: str) -> str:
    words = split_words(text)
    if not words:
        return ""
    if style == "snake":
        return "_".join(words)
    if style == "kebab":
        return "-".join(words)
    if style == "constant":
        return "_".join(w.upper() for w in words)
    if style == "pascal":
        return "".join(w.capitalize() for w in words)
    if style == "camel":
        return words[0] + "".join(w.capitalize() for w in words[1:])
    if style == "title":
        return " ".join(w.capitalize() for w in words)
    return " ".join(words)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Convert identifiers between naming conventions."
    )
    parser.add_argument("style", choices=["snake", "kebab", "camel", "pascal", "constant", "title"])
    parser.add_argument("text", nargs="?", default="-", help="Input string (default: stdin).")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    raw = sys.stdin.read() if args.text == "-" else args.text
    for line in raw.splitlines():
        if line.strip():
            print(convert(line, args.style))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
