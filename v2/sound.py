import csv, subprocess as sp, numpy as np
from pathlib import Path
from scipy.io.wavfile import write

out = Path("output/v2")
out.mkdir(exist_ok=True, parents=True)


def decode(file):
    return np.frombuffer(
        sp.check_output(
            [
                "ffmpeg",
                "-loglevel",
                "error",
                "-i",
                str(file),
                "-ac",
                "2",
                "-ar",
                "48000",
                "-f",
                "f32le",
                "-",
            ]
        ),
        "<f4",
    ).reshape(-1, 2)


vo = decode("abadco/assets/audio/voiceover-original.mp3")
speech = np.zeros((5199 * 1600, 2), np.float32)
cut = 4093 * 1600
speech[:cut] = vo[:cut]
speech[4333 * 1600 : 4333 * 1600 + len(vo) - cut] = vo[cut:]
speech *= 0.574
fx = np.zeros_like(speech)
sounds = {p.name: decode(p) for p in Path("direction/assets/sfx-v2").glob("*.wav")}
for i, c in enumerate(csv.DictReader(open("direction/docs/SFX_CUES_V2.csv"))):
    f = int(c["frame"])
    name = c["effect"]
    s = sounds[name]
    gain = -17 if name.startswith(("pop", "tick", "snap", "warning", "ui")) else -14
    if 4093 <= f < 4333:
        gain = -9
    if f == 5049:
        gain = -19
    shift = (
        0
        if name.startswith(("whoosh", "rise"))
        else np.argmax(abs(s).max(1) > 0.38 * abs(s).max())
    )
    start = max(0, 1600 * f - shift)
    fx[start : start + len(s)] += (
        s
        * (10 ** (gain / 20) / abs(s).max())
        * [1 + 0.12 * np.sin(i), 1 - 0.12 * np.sin(i)]
    )
print(i + 1, "events", np.max(abs(speech + fx)))
for name, x in [("voice", speech), ("effects", fx), ("master", speech + fx)]:
    assert abs(x).max() < 0.94
    write(out / (name + ".wav"), 48000, (x * 32767).round().astype("int16"))
