"""Check every frame for visible contrast and every second for aligned audio."""

import array
import math
import subprocess as sp
from pathlib import Path

video = Path("output/v2/abadco-v2-1080p.mp4")
base = ["ffmpeg", "-v", "error", "-xerror", "-i"]
pixels = sp.check_output(
    base + [video, "-vf", "scale=96:54", "-pix_fmt", "gray", "-f", "rawvideo", "-"]
)
count = 96 * 54
assert len(pixels) == 5199 * count
contrast = []
for start in range(0, len(pixels), count):
    frame = pixels[start : start + count]
    contrast.append(max(frame) - min(frame))
print("Minimum luma span", min(contrast), "at frame", contrast.index(min(contrast)))
assert min(contrast) >= 65


def samples(file):
    return array.array(
        "h",
        sp.check_output(
            base + [file, "-vn", "-ac", "1", "-ar", "8000", "-f", "s16le", "-"]
        ),
    )


source = samples("output/v2/master.wav")
result = samples(video)
assert abs(len(source) - len(result)) < 320
similarities = []
for t in range(173):
    x, y = (a[t * 8000 : (t + 1) * 8000] for a in (source, result))
    norm = math.sqrt(sum(u * u for u in x) * sum(v * v for v in y))
    if norm:
        similarities.append(sum(u * v for u, v in zip(x, y)) / norm)
print("Lowest audio correlation", min(similarities))
assert min(similarities) > 0.95
