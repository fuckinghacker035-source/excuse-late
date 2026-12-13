"""Emit the single-line excuse for this bounty entry."""

from pathlib import Path

LINE = "Sorry I'm late. I got here at 8, saw the empty parking lot, assumed I'd been fired, and went for pancakes."
TARGET = Path("/output/entry.txt")


def save_entry(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    save_entry(TARGET, LINE)


if __name__ == "__main__":
    main()
