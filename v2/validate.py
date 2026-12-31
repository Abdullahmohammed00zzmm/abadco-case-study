"""Validate the encoded deliverable and generate review files from its streams."""

import subprocess as sp, json, re, hashlib
from pathlib import Path

video = Path("output/v2/abadco-v2-1080p.mp4")
streams = json.loads(
    sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", video])
)["streams"]
v, a = streams
assert (
    v["codec_name"],
    v["width"],
    v["height"],
    v["avg_frame_rate"],
    v["nb_frames"],
) == ("h264", 1920, 1080, "30/1", "5199")
assert a["codec_name"] == "aac" and abs(float(a["duration"]) - 173.3) < 0.04
cmd = ["ffmpeg", "-y", "-hide_banner", "-xerror", "-nostats", "-i", video]
log = sp.run(
    cmd
    + [
        "-vf",
        "blackdetect=d=0.03:pix_th=0.05,fps=1,scale=320:180,tile=6x6",
        "-af",
        "ebur128=peak=true",
        "-c:a",
        "pcm_s16le",
        "-f",
        "null",
        "-",
    ],
    capture_output=True,
    check=True,
).stderr.decode()
assert "black_start:" not in log
summary = log.split("Summary:")[-1]
print(summary)
level = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summary)[1])
peak = float(re.search(r"Peak:\s+(-?[\d.]+)", summary)[1])
assert -16 <= level <= -14 and peak <= -1
sp.run(
    cmd
    + [
        "-loglevel",
        "error",
        "-an",
        "-vf",
        "fps=1,scale=320:180,tile=6x6",
        "-q:v",
        "2",
        "output/v2/review-%02d.jpg",
    ],
    check=True,
)
for frame in [5049, 5124, 5198]:
    file = f"output/v2/qr-{frame}.png"
    sp.run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-ss",
            str(frame / 30),
            "-i",
            video,
            "-frames:v",
            "1",
            file,
        ],
        check=True,
    )
    sp.run(["node", "qr.cjs", file], check=True)
digest = hashlib.sha256(video.read_bytes()).hexdigest()
report = dict(
    sha256=digest,
    bytes=video.stat().st_size,
    frames=v["nb_frames"],
    duration=v["duration"],
    integratedLUFS=level,
    truePeak=peak,
    QR="https://wa.me/967772975212",
)
Path("output/v2/report.json").write_text(json.dumps(report, indent=2))
print(report)
