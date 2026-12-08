"""One Packet, One Genius Upgrade -- make.fun entry.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl,
to /output/entry.txt (gate: 1-180 UTF-8 chars).
"""

import os
from pathlib import Path

LINE = "Fry the dry noodle block in sesame oil until its edges crisp, then drown it in broth so each bite crackles before it melts."


def main():
    # Gate self-check: 1-180 UTF-8 chars, not only white space.
    if not (1 <= len(LINE) <= 180 and LINE.strip()):
        raise ValueError("entry line fails the 1-180 char gate")
    # Upgrade self-check: the one technique (sesame-oil fry) and its
    # payoff contrast (crackles before it melts) must both survive edits.
    for beat in ("sesame oil", "edges crisp", "crackles before it melts"):
        if beat not in LINE:
            raise ValueError(f"entry line lost its upgrade beat: {beat}")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry line must be exactly one sentence")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
