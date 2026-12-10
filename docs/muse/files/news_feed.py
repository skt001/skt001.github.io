#!/usr/bin/env python3
"""Fetch an RSS feed and compose one delivery text from the items
newer than the last delivered one.

Template: copy this file to private-news_feed.py and set FEED_URL,
FEED_TITLE and SOURCE_FALLBACK for the feed in use. private-*.py
files are ignored by git, so personal settings stay out of the
repository.

The only state is the marker: the guid of the last delivered item,
kept as a single line in ~/workspace/lastnews.txt. The feed lists
items newest first, so the new items are those appearing before
the marker guid in the feed. When there is no marker, or the marker
guid is not in the current feed, the newest 5 items are the new
items.

Behaviour:
- The feed is fetched with curl (or read from a local file with
  --feed-file, for testing). A fetch or parse failure exits 1 and
  changes nothing: neither the news file nor the marker.
- With new items, the delivery text is composed from the feed's own
  titles, summaries and sources, written to the news file
  (~/workspace/news.txt, overwritten) and printed to stdout. The
  caller delivers stdout to the chat verbatim, so the news file
  holds exactly what the chat said. The marker advances to the
  newest item's guid.
- With no new items, the news file is overwritten with an empty
  file and nothing is printed.
- --init only sets the marker to the feed's newest guid and empties
  the news file; nothing is delivered.

Usage:
  private-news_feed.py [--init] [--feed-file <path>] [--last <path>]
               [--news <path>]
Exit codes: 0 ok (delivered or silent), 1 fetch/parse failure.
"""
import argparse
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime
from zoneinfo import ZoneInfo

FEED_URL = "https://example.com/feed.xml"
FEED_TITLE = "ニュース"
SOURCE_FALLBACK = "RSS"
HOME = "/home/hatch"
DEFAULT_LAST = f"{HOME}/workspace/lastnews.txt"
DEFAULT_NEWS = f"{HOME}/workspace/news.txt"
FALLBACK_COUNT = 5
JST = ZoneInfo("Asia/Tokyo")


def fetch(feed_file):
    """Return the feed bytes, from a local file or via curl."""
    if feed_file:
        with open(feed_file, "rb") as f:
            return f.read()
    r = subprocess.run(
        ["curl", "-fsS", "--max-time", "30", FEED_URL],
        capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(
            f"curl failed: {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout


def parse_items(raw):
    """Parse RSS bytes into item dicts, in feed order (newest first)."""
    root = ET.fromstring(raw)
    items = []
    for el in root.find("channel").findall("item"):
        source = el.find("source")
        items.append({
            "guid": el.findtext("guid") or el.findtext("link") or "",
            "title": (el.findtext("title") or "").strip(),
            "description": (el.findtext("description") or "").strip(),
            "link": el.findtext("link") or "",
            "source_name": (source.text or "").strip()
                           if source is not None else "",
            "source_url": source.get("url", "") if source is not None else "",
        })
    return items


def load_marker(path):
    """Return the marker guid, or None when there is no marker."""
    try:
        with open(path, encoding="utf-8") as f:
            return f.read().strip() or None
    except OSError:
        return None


def save_marker(path, guid):
    with open(path, "w", encoding="utf-8") as f:
        f.write(guid + "\n")


def new_items(items, marker):
    """Items newer than the marker: those before its guid in the
    feed, or the newest FALLBACK_COUNT when the marker is absent
    or no longer in the feed."""
    if marker:
        guids = [it["guid"] for it in items]
        if marker in guids:
            return items[:guids.index(marker)]
    return items[:FALLBACK_COUNT]


def compose(items, now):
    """Build the delivery text from new items, feed order kept."""
    lines = [f"{FEED_TITLE} {now.month}月{now.day}日 {now:%H:%M}"]
    for n, it in enumerate(items, 1):
        lines.append("")
        lines.append(f"{n}. {it['title']}")
        if it["description"]:
            lines.append(it["description"])
        name = it["source_name"] or SOURCE_FALLBACK
        url = it["source_url"] or it["link"]
        lines.append(f"出典：{name}（{url}）" if url else f"出典：{name}")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--init", action="store_true")
    ap.add_argument("--feed-file")
    ap.add_argument("--last", default=DEFAULT_LAST)
    ap.add_argument("--news", default=DEFAULT_NEWS)
    args = ap.parse_args()

    try:
        items = parse_items(fetch(args.feed_file))
    except Exception as e:
        print(f"news_feed: {e}", file=sys.stderr)
        return 1
    if not items:
        print("news_feed: feed has no items", file=sys.stderr)
        return 1

    if args.init:
        save_marker(args.last, items[0]["guid"])
        open(args.news, "w", encoding="utf-8").close()
        return 0

    fresh = new_items(items, load_marker(args.last))
    if not fresh:
        open(args.news, "w", encoding="utf-8").close()
        return 0

    text = compose(fresh, datetime.now(JST))
    with open(args.news, "w", encoding="utf-8") as f:
        f.write(text)
    save_marker(args.last, items[0]["guid"])
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
