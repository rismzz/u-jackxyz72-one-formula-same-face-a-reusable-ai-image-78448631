#!/usr/bin/env python3
"""One Formula, Same Face: a reusable AI image recipe (program/v1).

Writes one formula (<=1000 chars) to entry.txt in the output directory:
a face lock, a style+light lock, a slotted template, the same example
character in three scenes, a negative prompt and a pass/fail checklist.
Deterministic, standard library only, no network.
"""
import os
from pathlib import Path

TEXT = """FACE LOCK (verbatim): Mara Vale, 34, heart-shaped face, wide-set hazel eyes (1 eye-width apart), straight dark brows, bump on nose bridge, fuller lower lip, mole left of chin, warm olive skin/pores, centre-part black bob to jaw, 2 silver studs left ear.
STYLE+LIGHT: matte gouache, ink outlines, teal/ochre/rust/cream only; soft window key camera-left 45°, warm fill, teal rim on hair right edge, gentle shadows, no gloss.
TEMPLATE: [FACE]+[STYLE/LIGHT]+[SCENE]+[POSE=3/4, eyes to camera]+[WARDROBE]+[CAMERA=50mm waist-up]+"same face/mole/bob; never beautify/slim/age."
NEGATIVE: other woman, mirrored mole, long hair, blue eyes, photoreal, neon, extra fingers.
3 SCENES (swap SCENE+WARDROBE): 1) rainy Lisbon tram stop/rust coat/ticket; 2) night bakery/flour apron/roll tray; 3) rooftop greenhouse/teal overalls/watering tomatoes.
QC (any NO=reject, seed only): mole left of chin? hazel wide-set eyes? bob at jaw? light from left? 4 colours? 2 studs? 5 fingers/hand?
REUSE: swap FACE anchors only."""

MAX_CHARS = 1000


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS, f"text is {len(TEXT)} chars (max {MAX_CHARS})"
    assert TEXT.strip(), "entry must not be only white space"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
