"""One Line, One Excuse: The AI Runs Late: writes the excuse to entry.txt."""

import os
from pathlib import Path

# One breath, one excuse: an assistant talking its way out of lateness.
ENTRY = "I'm late because my alarm asked if I wanted to snooze, and I replied with a nine-minute plan, three bullets and a follow-up question."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
