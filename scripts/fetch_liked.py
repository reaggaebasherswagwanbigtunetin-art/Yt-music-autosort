import requests

headers = {
    "User-Agent": open("ua.txt").read().strip(),
    "Cookie": open("cookie.txt").read().strip()
}

url = "https://music.youtube.com"

response = requests.get(url, headers=headers)

with open("liked_raw.html", "w", encoding="utf-8") as f:
    f.write(response.text)

print("✅ Homepage saved as liked_raw.html")
