"""Emit one excuse, spoken by the alarm clock itself."""

from pathlib import Path

LINE = (
    "Sorry, I did shout at dawn, but you slapped snooze nine times, "
    "so I took the hint, joined your nap in solidarity, and clocked out."
)
MAX_CHARS = 200


def validate(text):
    """Reject anything that is not a tidy single line within the limit."""
    problems = []
    if not text:
        problems.append("empty")
    if text != text.strip():
        problems.append("padded")
    if "\n" in text or "\r" in text:
        problems.append("multiline")
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append("length")
    if problems:
        raise ValueError("invalid entry: " + ", ".join(problems))


def save(text):
    """Prefer the platform output folder; fall back to a local one."""
    for folder in (Path("/output"), Path("./output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main():
    validate(LINE)
    save(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
