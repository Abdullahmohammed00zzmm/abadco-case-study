import subprocess as sp, json, sys
from pathlib import Path

out = Path("output/v2")
cuts = json.load(open("v2/cuts.json"))
previous = 0
for key, (start, end) in cuts.items():
    assert previous == start
    previous = end
    path = out / (key + ".mp4")
    if (
        key in sys.argv
        or not path.exists()
        or sp.run(["ffprobe", "-v", "error", str(path)]).returncode
    ):
        sp.run([sys.executable, "v2/run.py", str(start), str(end), key], check=True)
    s = json.loads(
        sp.check_output(
            ["ffprobe", "-loglevel", "error", "-show_streams", "-of", "json", path]
        )
    )["streams"][0]
    assert (s["width"], s["height"], s["avg_frame_rate"], int(s["nb_frames"])) == (
        1920,
        1080,
        "30/1",
        end - start,
    ), (key, s)
assert previous == 5199
(out / "list.txt").write_text(
    "".join(
        f"file {key}.mp4\nduration {(end-start)/30:.9f}\n"
        for key, (start, end) in cuts.items()
    )
)
cmd = [
    "ffmpeg",
    "-v",
    "error",
    "-y",
    "-f",
    "concat",
    "-safe",
    "0",
    "-i",
    str(out / "list.txt"),
    "-i",
    str(out / "master.wav"),
    "-map",
    "0:v",
    "-map",
    "1:a",
    "-c:v",
    "copy",
    "-c:a",
    "aac",
    "-b:a",
    "256k",
    "-movflags",
    "faststart",
]
sp.run(cmd + [str(out / "master.mp4")], check=True)
# Drop the video offset introduced by the AAC edit list of the first test cut.
master = out / "master.mp4"
offset = json.loads(
    sp.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", master])
)["streams"][0]["start_time"]
sp.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-itsoffset",
        str(-float(offset)),
        "-i",
        master,
        "-i",
        master,
        "-map",
        "0:v",
        "-map",
        "1:a",
        "-c",
        "copy",
        "-movflags",
        "+faststart",
        out / "studio-master.mp4",
    ],
    check=True,
)
# Use one continuous clock, with no per-cut AAC priming, for the download.
sp.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-i",
        str(out / "master.mp4"),
        "-vf",
        "setpts=N/(30*TB)",
        "-r",
        "30",
        "-c:v",
        "libx264",
        "-crf",
        "17",
        "-preset",
        "medium",
        "-maxrate",
        "4200k",
        "-bufsize",
        "8000k",
        "-threads",
        "4",
        "-c:a",
        "copy",
        "-movflags",
        "faststart",
        str(out / "abadco-v2-1080p.mp4"),
    ],
    check=True,
)
