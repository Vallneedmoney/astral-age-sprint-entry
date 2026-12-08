# Astral Age Sprint — One Minute of Star Magic

[![make.fun bounty](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Vallneedmoney/astral-age-sprint-entry/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Vallneedmoney/astral-age-sprint-entry/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

Entry for the [Astral Age Sprint: One Minute of Star Magic](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
bounty on [make.fun](https://make.fun).

## The video

A 60-second vertical pilot (1080x1920, H.264 + AAC) for an 80s New Age
space magic fantasy series: a hooded traveller in a deep violet cloak
crosses a nebula sky — ringed planet, chrome monoliths and glowing sigils,
a crystal spire cathedral, and finally a small star cupped in their hands
at dawn. The traveller met in the first shot is the one remembered by the
last. Everything in it is original: the four scene stills were generated
for this entry, and the synth-pad soundtrack was synthesised from sine
waves by `make_audio.py`. No real people, no borrowed clips, art, music,
logos or characters.

## Files

- `video.mp4` — the 60 s vertical video (1080x1920, H.264 + AAC)
- `keyframes.jpg` — the sheet of 8 stills, made from `video.mp4` with the
  kit's exact ffmpeg/ffprobe commands (1004x886, 4 across x 2 down)
- `main.py` — the entrypoint (Python standard library only): copies
  `keyframes.jpg` to `/output/entry.png` and prints that path
- `render_video.py` — the program that made the video: 8 slow zoom/pan
  shots from the 4 stills, 0.8 s dissolves, fades, H.264 + AAC encode
- `make_audio.py` — the original soundtrack synthesiser (numpy, sine pads
  Am9 → Fmaj7 → Cmaj7 → Gadd9 + pentatonic bell arpeggio)
- `assets/scene1–4.webp` — the four original scene stills

## Reproduce

```sh
python3 render_video.py   # writes audio.wav + video.mp4
```

Then make the sheet with the kit's commands (see `keyframes` step in the
kit's RULES.txt) and run the entrypoint:

```sh
python3 main.py           # copies keyframes.jpg to /output/entry.png
```
