from pathlib import Path
import subprocess


def split_video(video_path, scenes, output_dir, fast=False):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    for i, (start, end) in enumerate(scenes):
        output_file = output_dir / f"scene_{i:04d}.mp4"

        cmd = [
            "ffmpeg",
            "-y",
            "-ss", str(start),
            "-to", str(end),
            "-i", str(video_path),
        ]

        if fast:
            cmd += ["-c", "copy"]
        else:
            cmd += ["-c:v", "libx264", "-c:a", "aac"]

        cmd.append(str(output_file))

        subprocess.run(cmd, check=True)