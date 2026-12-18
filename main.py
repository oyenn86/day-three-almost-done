"""One-line entry for make.fun: Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes the chosen status update to /output/entry.txt with no trailing newline.
"""

from pathlib import Path

LINE = (
    "Day 3 update: the five-minute task finished 71 hours ago, "
    "but 'almost done' tested better, so it remains in production."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
