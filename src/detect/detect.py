from src.hash.HCD import phash, hamming_distance


def detect_scenes(frames, threshold=10, min_scene_len_sec=2.0, mode='sliding_window'):
    if not frames:
        return []

    _, first_time, first_image = frames[0]
    first_hash = phash(first_image)

    scenes = []
    scene_start = first_time

    prev_time = first_time
    prev_hash = first_hash
    ref_hash = first_hash

    for _, timestamp, image in frames[1:]:
        curr_hash = phash(image)

        if mode == "sliding_window":
            dist = hamming_distance(prev_hash, curr_hash)
        elif mode == "reference":
            dist = hamming_distance(ref_hash, curr_hash)
        else:
            raise ValueError("Invalid mode.")

        scene_len = timestamp - scene_start

        if dist > threshold and scene_len >= min_scene_len_sec:
            scenes.append((scene_start, prev_time))
            scene_start = timestamp
            ref_hash = curr_hash

        prev_hash = curr_hash
        prev_time = timestamp

    scenes.append((scene_start, prev_time))
    return scenes