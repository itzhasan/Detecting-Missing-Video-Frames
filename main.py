def find_missing_ranges(frames):
    if not frames:
        return {"gaps": [], "longest_gap": None, "missing_count": 0}
    
    # find max frame
    max_frame = frames[0]
    for i in range(1, len(frames)):
        if frames[i] > max_frame:
            max_frame = frames[i]
    
    # put frames in set for fast lookup
    frame_set = set(frames)
    
    # find gaps
    gaps = []
    start = None
    
    for i in range(1, max_frame + 1):
        if i not in frame_set:
            if start is None:
                start = i
        else:
            if start is not None:
                gaps.append([start, i - 1])
                start = None
    
    # if gap goes to end
    if start is not None:
        gaps.append([start, max_frame])
    
    # find longest gap and count missing
    longest = None
    total_missing = 0
    max_size = 0
    
    for gap in gaps:
        size = gap[1] - gap[0] + 1
        total_missing += size
        if size > max_size:
            max_size = size
            longest = gap
    
    return {
        "gaps": gaps,
        "longest_gap": longest,
        "missing_count": total_missing
    }

# change this array according to your needs
frames = [1, 2, 3, 5, 6, 10, 11, 16]
result = find_missing_ranges(frames)
print(result)

