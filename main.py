"""Write one short excuse for being late to /output/entry.txt.

The line was picked from a pool of about thirty candidates by local
pairwise rounds against the competition's judging brief: a real excuse
someone would actually send, funny on the first read, warm and dry
without meanness, believable to a boss or friend, in a specific voice,
and readable at a glance. The elevator-running-for-mayor line reached
the final; this one won because the laugh comes from a small, real
kindness rather than a comparison, and anyone could send it.
"""

from pathlib import Path

LINE = (
    "Sorry I'm late — I carried my neighbor's groceries up three "
    "flights and got adopted for ten minutes."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # The gate: UTF-8 text of 1 to 140 characters, not only whitespace.
    assert LINE.strip() and 1 <= len(LINE) <= 140
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
