"""Write the one-line excuse entry to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Sorry I'm late — the self-checkout accused me of stealing "
    "a banana, and leaving would have looked guilty."
)


def main() -> None:
    # Gate: exactly one line, 1-200 characters, not only whitespace.
    assert LINE.strip() == LINE
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
