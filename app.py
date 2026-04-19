from flask import Flask, request
import requests
import os

app = Flask(__name__)

JELLYFIN_URL = os.environ["JELLYFIN_URL"].rstrip("/")
LISTEN_PORT = int(os.environ.get("LISTEN_PORT", 8099))


@app.route("/validate")
def validate():
    token = (
        request.headers.get("X-Emby-Token")
        or request.headers.get("X-MediaBrowser-Token")
        or request.args.get("api_key")
    )
    if not token:
        return "", 401
    try:
        r = requests.get(
            f"{JELLYFIN_URL}/Users/Me",
            headers={"X-Emby-Token": token},
            timeout=3,
        )
        return "", 200 if r.status_code == 200 else 401
    except Exception:
        return "", 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=LISTEN_PORT)
