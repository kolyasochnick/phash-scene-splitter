from src.inout.reader import Reader
from src.detect.detect import detect_scenes
from src.cut.ffmpeg_cutter import split_video


def main():
    video_path = "input.mp4"
    output_dir = "scenes"
    threshold = 16
    min_scene_len_sec = 0.01
    mode = "sliding_window"
    fast = True

    reader = Reader(video_path)
    frames = list(reader.read())

    scenes = detect_scenes(
        frames,
        threshold=threshold,
        min_scene_len_sec=min_scene_len_sec,
        mode=mode,
    )

    split_video(
        video_path=video_path,
        scenes=scenes,
        output_dir=output_dir,
        fast=fast,
    )


if __name__ == "__main__":
    main()