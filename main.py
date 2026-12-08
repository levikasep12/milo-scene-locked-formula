#!/usr/bin/env python3
"""Write the Milo scene-locked animation formula to the output folder.

Deterministic: the same bytes on every run, from any working directory.
Standard library only; no network, no input files.
"""

import os
from pathlib import Path

FORMULA = (
    "MILO LOCK. Character lock (verbatim in every prompt): "
    "'Milo, round orange tabby, cream belly, nicked left ear, green "
    "eyes, brass bell, red collar, 2.5-head chibi proportions, flat gouache "
    "storybook style, thick ink outlines, teal-and-amber palette.' Sound "
    "lock (every scene): rain at -18 LUFS, warm 220 Hz lantern hum, solo "
    "felt piano. Prompt template: [character lock] + [scene "
    "action] + 'same design, same palette, amber-lit rain, 35mm, shallow "
    "focus, gentle push-in, 24 fps, seed 4217'. Workflow: 1) 4-view "
    "character sheet, seed 4217; 2) image-to-video per scene, sheet as "
    "first-frame reference, image strength 0.85, motion 5/10, 5 s clips; "
    "3) reject clips where ear or bell drifts; 4) stitch, grade teal/"
    "amber, sound lock under every cut. Scenes: 1 rainy street, Milo "
    "shakes off rain under a shutter; 2 finds the dark lantern in a "
    "puddle; 3 carries it past market awnings; 4 shelters its flicker from "
    "wind; 5 glow returns, rain turns gold on wet stone; 6 sleeps curled "
    "around the lit lantern."
)

OUTPUT_NAME = "entry.txt"
MAX_CHARS = 1000


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    text = FORMULA.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"formula must be 1..{MAX_CHARS} characters")
    for anchor in ("Character lock", "Sound lock", "Prompt template",
                   "Workflow", "Scenes:", "seed 4217", "nicked left ear"):
        if anchor not in text:
            raise ValueError(f"formula is missing its {anchor} lock")
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / OUTPUT_NAME).write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
