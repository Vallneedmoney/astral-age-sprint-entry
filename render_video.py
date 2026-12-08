"""render_video.py — builds video.mp4 for the Astral Age Sprint entry.

Pipeline (runs on the builder's own machine, not in the make.fun sandbox):
  1. make_audio.py synthesises the original synth-pad soundtrack -> audio.wav
  2. Four AI-generated scene stills (assets/scene*.webp, 1152x2048) are
     turned into 8 shots of 8.2 s each with ffmpeg zoompan. Each still
     covers two consecutive shots with a different slow zoom/pan move, so
     every one of the 8 sampled keyframe stills is a genuinely different
     frame of a shot that plays — never a frozen frame or a flash.
     (A crop filter with a time-varying window was tried first and
     rejected: ffmpeg evaluates crop w/h once at config time, so `t`
     in w/h fails. zoompan is built for exactly this move.)
  3. Shots are joined with 0.8 s dissolves (xfade), faded in/out, and
     encoded as vertical 1080x1920 H.264 + AAC, exactly 60 s.

Shot plan (the hooded traveller's arc), in the 2304x4096 scaled space:
  1  scene1  zoom in on the traveller under the ringed planet   (opening)
  2  scene1  drift up toward the ringed planet and nebula
  3  scene2  push along the golden bridge toward the traveller
  4  scene2  pan up to the chrome torus, pyramid and sigils
  5  scene3  zoom out from the crystal spire
  6  scene3  push into the golden doorway, traveller at its base
  7  scene4  zoom in on the star cupped in the traveller's hands
  8  scene4  zoom out to the dawn rings                    (traveller returns)
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)

SHOT_LEN = 8.2
FRAMES = 246  # 8.2 s * 30 fps
XFADE = 0.8
FPS = 30
SCALE_W, SCALE_H = 2304, 4096  # 2x the 1152x2048 stills, for zoom headroom

# (image, z_start, z_end, cx_start, cx_end, cy_start, cy_end)
# z = zoom, cx/cy = window centre in the 2304x4096 scaled space.
SHOTS = [
    ("assets/scene1.webp", 1.50, 1.75, 1152, 1152, 2500, 2700),
    ("assets/scene1.webp", 1.30, 1.60, 1152, 1550, 2048, 1300),
    ("assets/scene2.webp", 1.90, 2.20, 1152, 1152, 2500, 2900),
    ("assets/scene2.webp", 1.40, 1.70, 1152, 1550, 2048, 1600),
    ("assets/scene3.webp", 1.25, 1.05, 1152, 1152, 1700, 2048),
    ("assets/scene3.webp", 1.50, 1.80, 1152, 1152, 2100, 2500),
    ("assets/scene4.webp", 1.50, 1.85, 1300, 1450, 2100, 2200),
    ("assets/scene4.webp", 1.60, 1.08, 1450, 1152, 2200, 2048),
]


def zoompan_expr(z0, z1, cx0, cx1, cy0, cy1):
    n = FRAMES - 1
    z = f"{z0}+({z1}-{z0})*on/{n}"
    x = f"({cx0}+({cx1}-{cx0})*on/{n})-iw/zoom/2"
    y = f"({cy0}+({cy1}-{cy0})*on/{n})-ih/zoom/2"
    return (f"zoompan=z='{z}':x='{x}':y='{y}':"
            f"d={FRAMES}:s=1080x1920:fps={FPS}")


def main():
    subprocess.run([sys.executable, "make_audio.py"], check=True)

    cmd = ["ffmpeg", "-y"]
    for img, *_ in SHOTS:
        cmd += ["-i", img]
    cmd += ["-i", "audio.wav"]

    filters = []
    for i, (_, z0, z1, cx0, cx1, cy0, cy1) in enumerate(SHOTS):
        filters.append(
            f"[{i}:v]scale={SCALE_W}:{SCALE_H},"
            f"{zoompan_expr(z0, z1, cx0, cx1, cy0, cy1)},"
            f"setpts=PTS-STARTPTS[v{i}]"
        )
    prev = "v0"
    for i in range(1, len(SHOTS)):
        offset = round((SHOT_LEN - XFADE) * i, 2)
        filters.append(
            f"[{prev}][v{i}]xfade=transition=fade:duration={XFADE}"
            f":offset={offset}[x{i}]"
        )
        prev = f"x{i}"
    filters.append(
        f"[{prev}]fade=t=in:st=0:d=0.6,fade=t=out:st=59.2:d=0.8,"
        f"format=yuv420p[vout]"
    )
    cmd += ["-filter_complex", ";".join(filters),
            "-map", "[vout]", "-map", f"{len(SHOTS)}:a",
            "-c:v", "libx264", "-crf", "20", "-preset", "medium",
            "-r", str(FPS), "-c:a", "aac", "-b:a", "160k",
            "-t", "60", "-movflags", "+faststart", "video.mp4"]
    print(" ".join(cmd))
    subprocess.run(cmd, check=True)
    print("video.mp4 built")


if __name__ == "__main__":
    main()
