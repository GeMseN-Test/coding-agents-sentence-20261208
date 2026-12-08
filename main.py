"""Emit one paste-ready prompt line: reproduce, rerun, report the exit code."""

from pathlib import Path

PROMPT_LINE = (
    "Never call a bug fixed from the diff: reproduce it first, rerun that "
    "exact failing command after your edit, and report its exit code"
    "—or name what you could not verify."
)


def emit(destination: Path) -> None:
    if not 1 <= len(PROMPT_LINE) <= 200:
        raise ValueError(f"prompt line length out of gate: {len(PROMPT_LINE)}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(PROMPT_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit(Path("/output/entry.txt"))
