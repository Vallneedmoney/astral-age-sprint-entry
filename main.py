"""Entrypoint for the Astral Age Sprint entry (make.fun program/v1).

The video itself (video.mp4) was made before entering, on the builder's
own machine, by render_video.py from four original scene stills plus an
original synthesised soundtrack. The make.fun sandbox has no video tools,
so this program only hands in the sheet of the video's stills:
it copies keyframes.jpg (made from video.mp4 with the kit's exact ffmpeg
commands) to /output/entry.png and prints that path.

Standard library only. No network, no randomness: running it twice
produces a byte-identical entry.png. The sheet is 1004x886, 267,516
bytes — inside the gate caps (1024x1024 px, 1,048,576 bytes).
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "keyframes.jpg")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT = os.path.join(OUT_DIR, "entry.png")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, OUT)
print(OUT)
