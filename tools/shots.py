#!/usr/bin/env python3
"""Screenshots for the landing pages: takes the app's real screens made for the tutorial videos
(/opt/sprichon/repo/videos/anleitung/bilder/<lang>/<name>.png, scripts/shots-anleitung.sh in the app repo) and writes
img/<lang>/<name>.webp at 480 px width. Run after new screenshots: python3 tools/shots.py && python3 build.py"""
import pathlib
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = pathlib.Path("/opt/sprichon/repo/videos/anleitung/bilder")
SHOTS = ["lernen", "lektion-wort", "sprechen-wort", "grammatik", "rennen", "kinder-karte"]
n = 0
for d in sorted(p for p in SRC.iterdir() if p.is_dir()):
    for k in SHOTS:
        s = d / f"{k}.png"
        if not s.exists():
            continue
        im = Image.open(s).convert("RGB")
        im = im.resize((480, round(im.height * 480 / im.width)), Image.LANCZOS)
        out = ROOT / "img" / d.name / f"{k}.webp"; out.parent.mkdir(parents=True, exist_ok=True)
        im.save(out, "WEBP", quality=82, method=6); n += 1
print(n, "images")
