#!/usr/bin/env python3
"""Show the approved Feixiang Academy prompt only in a clip's final 30 seconds."""

import argparse
import json
import subprocess
from pathlib import Path


DEFAULT_OVERLAY = Path(__file__).resolve().parents[1] / "assets/feixiang_replay_cta_942x1672.png"


def probe(path: Path) -> dict:
    return json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)
    ]))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Approved vertical MP4 without the website prompt")
    parser.add_argument("output", type=Path, help="New MP4; must differ from input")
    parser.add_argument("--overlay", type=Path, default=DEFAULT_OVERLAY)
    args = parser.parse_args()

    source = args.input.resolve()
    output = args.output.resolve()
    overlay = args.overlay.resolve()
    if source == output:
        parser.error("Input and output must be different files")
    if not source.is_file() or not overlay.is_file():
        parser.error("Input video or overlay image does not exist")

    info = probe(source)
    video = next(stream for stream in info["streams"] if stream["codec_type"] == "video")
    duration = float(info["format"]["duration"])
    start = max(0.0, duration - 30.0)
    width, height = video["width"], video["height"]
    output.parent.mkdir(parents=True, exist_ok=True)

    filter_graph = (
        f"[1:v]scale={width}:{height}[cta];"
        f"[0:v][cta]overlay=0:0:eof_action=repeat:enable='gte(t,{start:.3f})',"
        "format=yuv420p[out]"
    )
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(source), "-i", str(overlay),
        "-filter_complex", filter_graph, "-map", "[out]", "-map", "0:a?",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
        "-c:a", "copy", "-movflags", "+faststart", str(output),
    ], check=True)

    result = probe(output)
    result_duration = float(result["format"]["duration"])
    if abs(result_duration - duration) > 0.1:
        raise RuntimeError(f"Duration changed: {duration:.3f}s -> {result_duration:.3f}s")
    print(f"Saved {output} | prompt starts at {start:.2f}s | duration {result_duration:.2f}s")


if __name__ == "__main__":
    main()
