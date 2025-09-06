import json

with open("liked_raw.json", "r", encoding="utf-8") as f:
    data = json.load(f)

video_ids = []

def extract_ids(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "videoId":
                video_ids.append(v)
            else:
                extract_ids(v)
    elif isinstance(obj, list):
        for item in obj:
            extract_ids(item)

extract_ids(data)

with open("liked_ids.txt", "w") as f:
    for vid in video_ids:
        f.write(vid + "\n")

print(f"✅ Extracted {len(video_ids)} video IDs to liked_ids.txt")
