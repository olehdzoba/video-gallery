import os
import sys
import json
import subprocess
import tempfile
from pathlib import Path

VIDEOS_DIR = "videos/"
PREVIEWS_DIR = "previews/"

def make_preview(
    input_video: str,
    output_video: str,
    fractions=(0.1, 0.3, 0.5, 0.7, 0.9),
    clip_duration=3.0,
):
    if not input_video.endswith(".mp4"): 
        print("Only .mp4 were tested, skipping", input_video)
        return
    
    # Get duration
    probe = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "json",
            input_video,
        ],
        capture_output=True,
        text=True,
        check=True,
    )

    duration = float(json.loads(probe.stdout)["format"]["duration"])

    if duration <= len(fractions) * clip_duration:
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", input_video,
                "-c:v", "libx264", "-preset", "fast", "-crf", "18",
                "-an", "-movflags", "+faststart",
                output_video,
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        print("Saved preview", output_video)
        return

    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir = Path(tmpdir)

        clips = []

        for i, frac in enumerate(fractions):
            center = duration * frac

            # Try to center the sample around the target position
            start = max(0, center - clip_duration / 2)

            # Prevent running past the end
            start = min(start, max(0, duration - clip_duration))

            clip_path = tmpdir / f"clip_{i:02d}.mp4"

            subprocess.run(
                [
                    "ffmpeg",
                    "-y",
                    "-ss", f"{start:.3f}",
                    "-i", input_video,
                    "-t", str(clip_duration),
                    "-c:v", "libx264",
                    "-preset", "fast",
                    "-crf", "18",
                    "-an",  # remove audio
                    "-movflags", "+faststart",
                    str(clip_path),
                ],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )

            print("Saved clip", str(clip_path))
            clips.append(clip_path)

        concat_file = tmpdir / "concat.txt"
        concat_file.write_text(
            "".join(f"file '{c.as_posix()}'\n" for c in clips),
            encoding="utf-8",
        )

        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-f", "concat",
                "-safe", "0",
                "-i", str(concat_file),
                "-c", "copy",
                output_video,
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        
        print("Saved preview", output_video)
        

if __name__ == "__main__":
    videos = os.listdir(VIDEOS_DIR)

    # sync-mode is default if no arguments are passed
    # so the program will only create previews for missing videos
    sync = "--all" not in sys.argv

    for video in videos:
        infile = os.path.join(VIDEOS_DIR, video)
        outfile = os.path.join(PREVIEWS_DIR, video)
        
        if sync and os.path.exists(outfile): 
            continue
        
        make_preview(infile, outfile)