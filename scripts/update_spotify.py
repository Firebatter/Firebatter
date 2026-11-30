#!/usr/bin/env python3
"""Update the SPOTIFY-RECENT section of README.md with recently played tracks.

Uses only the Python standard library. Requires three repo secrets:
SPOTIFY_CLIENT_ID, SPOTIFY_CLIENT_SECRET, SPOTIFY_REFRESH_TOKEN.
See SETUP.md for how to obtain them.
"""
import base64
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

TOKEN_URL = "https://accounts.spotify.com/api/token"
RECENT_URL = "https://api.spotify.com/v1/me/player/recently-played?limit=5"
START = "<!-- SPOTIFY-RECENT:START -->"
END = "<!-- SPOTIFY-RECENT:END -->"


def call(url, data=None, headers=None):
    req = urllib.request.Request(url, data=data, headers=headers or {})
    try:
        with urllib.request.urlopen(req) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        print(f"Spotify API error: HTTP {e.code} for {url}\n{body}")
        raise


def post_token(client_id, client_secret, refresh_token):
    auth = base64.b64encode(f"{client_id}:{client_secret}".encode()).decode()
    data = urllib.parse.urlencode(
        {"grant_type": "refresh_token", "refresh_token": refresh_token}
    ).encode()
    result = call(
        TOKEN_URL,
        data=data,
        headers={
            "Authorization": f"Basic {auth}",
            "Content-Type": "application/x-www-form-urlencoded",
        },
    )
    return result["access_token"]


def get_recent(access_token):
    result = call(
        RECENT_URL, headers={"Authorization": f"Bearer {access_token}"}
    )
    return result.get("items", [])


def main():
    client_id = os.environ.get("SPOTIFY_CLIENT_ID")
    client_secret = os.environ.get("SPOTIFY_CLIENT_SECRET")
    refresh_token = os.environ.get("SPOTIFY_REFRESH_TOKEN")
    if not all([client_id, client_secret, refresh_token]):
        print("Spotify secrets not configured yet; skipping update.")
        return 0

    token = post_token(client_id, client_secret, refresh_token)
    print("Token exchange OK.")
    items = get_recent(token)
    if not items:
        print("No recently played tracks returned; skipping update.")
        return 0

    lines = ["最近在 Spotify 播过的歌（自动同步）：", ""]
    seen = set()
    for item in items:
        track = item.get("track") or {}
        name = track.get("name")
        artists = ", ".join(a.get("name", "") for a in track.get("artists", []))
        url = (track.get("external_urls") or {}).get("spotify", "")
        if not name or name in seen:
            continue
        seen.add(name)
        lines.append(f"- [{name}]({url}) — {artists}" if url else f"- {name} — {artists}")
    block = "\n".join(lines)

    with open("README.md", encoding="utf-8") as f:
        readme = f.read()
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    new_readme = pattern.sub(f"{START}\n{block}\n{END}", readme)
    if new_readme != readme:
        with open("README.md", "w", encoding="utf-8") as f:
            f.write(new_readme)
        print("README updated.")
    else:
        print("No change.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
