import requests, json
from classify_genre import classify

headers = {
    "User-Agent": open("ua.txt").read().strip(),
    "Cookie": open("cookie.txt").read().strip(),
    "Content-Type": "application/json"
}

with open("liked_ids.txt") as f:
    liked_ids = [line.strip() for line in f if line.strip()]

try:
    with open("ytmix_seen.json") as f:
        seen = json.load(f)
except:
    seen = {}

for vid in liked_ids:
    if vid in seen:
        print(f"⏩ Skipped {vid} (already injected)")
        continue

    # Simulate title fetch (replace with actual title lookup if needed)
    video_title = f"Simulated Title for {vid}"
    genre = classify(video_title)

    payload = {
        "context": {
            "client": {
                "clientName": "WEB_REMIX",
                "clientVersion": "1.20230918.01.00"
            }
        },
        "videoId": vid,
        "playlistId": "PL2XHwgBX4UD03KlK4bchPMK_Ji6_ipOk3"
    }

    r = requests.post("https://music.youtube.com/youtubei/v1/playlist/modify", headers=headers, json=payload)
    if r.status_code == 200:
        print(f"✅ Injected {vid} → {genre}")
        seen[vid] = True
    else:
        print(f"❌ Failed {vid} → {r.status_code}")

with open("ytmix_seen.json", "w") as f:
    json.dump(seen, f)
