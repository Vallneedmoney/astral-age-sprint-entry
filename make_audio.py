"""make_audio.py — original synth-pad soundtrack for the Astral Age pilot.

Everything is synthesised from sine waves with numpy: a slow four-chord
pad (Am9 -> Fmaj7 -> Cmaj7 -> Gadd9) with detuned chorus voices, plus a
soft pentatonic bell arpeggio. No samples, no borrowed music.
Writes audio.wav (60 s, 44.1 kHz, stereo) next to this file.
"""

import numpy as np

SR = 44100
DUR = 60.0
N = int(SR * DUR)
t = np.arange(N) / SR

# --- pad: four 15 s chords, 4 s crossfades -------------------------------
CHORDS = [
    [110.00, 130.81, 164.81, 196.00, 246.94],   # Am9
    [87.31, 110.00, 130.81, 164.81, 174.61],    # Fmaj7
    [130.81, 164.81, 196.00, 246.94, 261.63],   # Cmaj7
    [98.00, 123.47, 146.83, 220.00, 246.94],    # Gadd9
]
CHORD_LEN = 15.0
XFADE = 4.0

pad = np.zeros(N)
for ci, freqs in enumerate(CHORDS):
    start = ci * CHORD_LEN
    end = start + CHORD_LEN + (XFADE if ci < 3 else 0.0)
    i0, i1 = int(start * SR), min(N, int(end * SR))
    tt = t[i0:i1] - start
    env = np.ones(i1 - i0)
    attack = int(3.0 * SR)
    env[:attack] = 0.5 - 0.5 * np.cos(np.pi * np.arange(attack) / attack)
    if ci < 3:  # crossfade out into the next chord
        rel = int(XFADE * SR)
        env[-rel:] = 0.5 + 0.5 * np.cos(np.pi * np.arange(rel) / rel)
    else:  # final chord fades out with the video
        rel = int(4.0 * SR)
        env[-rel:] = 0.5 + 0.5 * np.cos(np.pi * np.arange(rel) / rel)
    chord = np.zeros(i1 - i0)
    for f in freqs:
        for detune in (-0.996, 1.0, 1.004):  # gentle chorus
            chord += (np.sin(2 * np.pi * f * detune * tt)
                      + 0.4 * np.sin(2 * np.pi * 2 * f * detune * tt)
                      + 0.15 * np.sin(2 * np.pi * 3 * f * detune * tt))
    chord /= (len(freqs) * 3)
    # slow breathing swell over the chord
    chord *= 0.85 + 0.15 * np.sin(2 * np.pi * tt / 7.0 + ci)
    pad[i0:i1] += env * chord

# --- bell arpeggio: A minor pentatonic, one note every 1.5 s -------------
PENTA = [440.00, 523.25, 587.33, 659.25, 783.99, 880.00]
PATTERN = [0, 2, 4, 5, 4, 3, 1, 2, 5, 3, 4, 2, 1, 0, 2, 4,
           5, 4, 3, 5, 4, 2, 3, 1, 2, 4, 5, 3, 2, 1, 0, 2,
           4, 5, 3, 4, 2, 5, 4, 3]
bells = np.zeros(N)
for k, idx in enumerate(PATTERN):
    onset = 1.0 + k * 1.5
    if onset > DUR - 2.0:
        break
    f = PENTA[idx]
    i0 = int(onset * SR)
    i1 = min(N, i0 + int(2.5 * SR))
    tt = t[i0:i1] - onset
    decay = np.exp(-2.2 * tt)
    note = (np.sin(2 * np.pi * f * tt)
            + 0.35 * np.sin(2 * np.pi * 2.76 * f * tt)
            + 0.12 * np.sin(2 * np.pi * 5.40 * f * tt)) * decay
    bells[i0:i1] += note

mix = 0.55 * pad + 0.30 * bells
# gentle stereo width: right channel delayed 12 ms on the pad only
delay = int(0.012 * SR)
right = np.concatenate([np.zeros(delay), mix[:-delay]])
left = mix
stereo = np.stack([left, right], axis=1)
# global fades + normalise to -6 dB peak
fade_in = int(1.0 * SR)
stereo[:fade_in] *= (0.5 - 0.5 * np.cos(np.pi * np.arange(fade_in) / fade_in))[:, None]
peak = np.max(np.abs(stereo))
stereo *= 0.5 / peak

import wave

with wave.open("audio.wav", "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((stereo * 32767).astype(np.int16).tobytes())

print("audio.wav written:", N, "samples")
