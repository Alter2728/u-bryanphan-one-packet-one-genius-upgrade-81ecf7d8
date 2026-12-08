"""One Packet, One Genius Upgrade -- make.fun entry.

The bounty asks for one vivid sentence naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl. The winning technique here is a sesame-oil
fry of the dry block before any water touches it: the edges crisp
and toast, then the broth softens the centre, so every bite starts
with a crackle and ends melting. No egg, no cheese, no chili oil --
one pan, one ingredient already in most kitchens.

Writes the line to /output/entry.txt (gate: 1-180 UTF-8 chars).
Stdlib only, deterministic.
"""

import os
from pathlib import Path

LINE = (
    "Fry the dry noodle block in sesame oil until its edges crisp, "
    "then drown it in broth so each bite crackles before it melts."
)

MIN_CHARS = 1
MAX_CHARS = 180


def check(line: str) -> None:
    """Gate and content self-checks, run before anything is written."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS and line.strip()):
        raise ValueError("entry line fails the 1-180 char gate")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry line must be exactly one sentence")
    # The upgrade beat and its payoff contrast must both survive edits.
    for beat in ("sesame oil", "edges crisp", "crackles before it melts"):
        if beat not in line:
            raise ValueError(f"entry line lost its upgrade beat: {beat}")
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("entry line is not clean UTF-8")


def main() -> None:
    check(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    # Round-trip: what landed on disk must be the line, byte for byte.
    if out.read_text(encoding="utf-8") != LINE:
        raise ValueError("written entry does not match the line")
    print(LINE)
    print(f"[{len(LINE)} chars, gate {MIN_CHARS}-{MAX_CHARS}]")


if __name__ == "__main__":
    main()
