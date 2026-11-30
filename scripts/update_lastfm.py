#!/usr/bin/env python3
"""Update the SPOTIFY-RECENT section of README.md with recent tracks from Last.fm.

Data source: Last.fm user.getrecenttracks (the user's Spotify is connected to
Last.fm scrobbling, so the tracks shown are the ones played on Spotify).
Uses only the Python standard library. Requires two repo secrets:
LASTFM_API_KEY and LASTFM_USERNAME. See SETUP.md.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

START = "<!-- SPOTIFY-RECENT:START -->"
END = "<!-- SPOTIFY-RECENT:END -->"


def get_recent(api_key, username):
    params = urllib.parse.urlencode(
        {
            "method": "user.getrecenttracks",
            "user": username,
            "api_key": api_key,
            "format": "json",
            "limit": 5,
        }
    )
    url = f"https://ws.audioscrobbler.com/2.0/?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "github-profile-card"})
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        print(f"Last.fm API error: HTTP {e.code}\n{body}")
        raise
    if "error" in data:
        print(f"Last.fm API error: {data.get('error')} {data.get('message')}")
        raise SystemExit(1)
    return data.get("recenttracks", {}).get("track", [])


def main():
    api_key = os.environ.get("LASTFM_API_KEY")
    username = os.environ.get("LASTFM_USERNAME")
    if not api_key or not username:
        print("Last.fm secrets not configured yet; skipping update.")
        return 0

    tracks = get_recent(api_key, username)
    if not tracks:
        print("No recent tracks returned; skipping update.")
        return 0

    lines = ["最近在 Spotify 播过的歌（经 Last.fm 自动同步）：", ""]
    seen = set()
    for t in tracks:
        name = t.get("name")
        artist = (t.get("artist") or {}).get("#text", "")
        url = t.get("url", "")
        if not name or name in seen:
            continue
        seen.add(name)
        lines.append(f"- [{name}]({url}) — {artist}" if url else f"- {name} — {artist}")
        if len(seen) >= 5:
            break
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
