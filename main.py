"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<=180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.

The upgrade: a knob of brown butter whisked with white miso, melted
into the broth. Brown butter is a chef's pantry trick — the milk
solids toast to a nutty, caramel sweetness — and white miso brings
salty, fermented depth; together they lacquer the noodles the way a
ramen shop's tare does, while toasted sesame crackles on top. It is
fresh past the obvious egg / cheese / chili-oil additions, uses two
things a home cook can buy tonight, and arrives through aroma
(nutty steam), texture (lacquered noodles, crackling sesame),
heat (steaming broth) and taste (caramel-sweet gloss).
"""

import os
from pathlib import Path

SENTENCE = (
    "A knob of brown butter whisked with white miso melts into the "
    "steaming broth, lacquering every noodle in nutty, caramel-sweet "
    "gloss as toasted sesame crackles over the top."
)


def main() -> None:
    text = SENTENCE.strip()
    if not (1 <= len(text) <= 180):
        raise SystemExit(f"entry must be 1-180 chars, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
