from stage import *
from scenes import draw

out = Path("output/v2")
start, end = map(int, sys.argv[1:3])
tag = sys.argv[3]
if tag == "still":
    for f in map(int, sys.argv[4:]):
        draw(f)
        Image.frombytes("RGB", (W, H), fb.read(components=3)).transpose(
            Image.Transpose.FLIP_TOP_BOTTOM
        ).save(out / f"{f}.png")
    sys.exit()
cmd = [
    "ffmpeg",
    "-y",
    "-loglevel",
    "error",
    "-f",
    "rawvideo",
    "-pix_fmt",
    "rgb24",
    "-s",
    f"{W}x{H}",
    "-r",
    "30",
    "-i",
    "-",
    "-ss",
    str(start / 30),
    "-i",
    str(out / "master.wav"),
    "-t",
    str((end - start) / 30),
    "-vf",
    "vflip",
    "-c:v",
    "libx264",
    "-crf",
    "16",
    "-preset",
    "veryfast",
    "-threads",
    "3",
    "-pix_fmt",
    "yuv420p",
    "-c:a",
    "aac",
    "-b:a",
    "224k",
    "-movflags",
    "faststart",
    str(out / (tag + ".mp4")),
]
proc = sp.Popen(cmd, stdin=sp.PIPE)
t = time.time()
for f in range(start, end):
    draw(f)
    proc.stdin.write(fb.read(components=3))
    if (f - start) % 50 == 0:
        print(tag, f, round(time.time() - t, 2), flush=True)
proc.stdin.close()
assert proc.wait() == 0
