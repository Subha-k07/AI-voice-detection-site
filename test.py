import base64
import requests
import os

file = "sample.mp3"

print("Exists:", os.path.exists(file))
print("Size:", os.path.getsize(file))

with open(file, "rb") as f:
    raw = f.read()
    b64 = base64.b64encode(raw).decode()

print("Base64 length:", len(b64))

data = {
    "language": "Tamil",
    "audioFormat": "mp3",
    "audioBase64": b64
}

r = requests.post(
    "http://127.0.0.1:8000/api/voice-detection",
    json=data,
    headers={"x-api-key": "team_codeon"}
)

print(r.json())
