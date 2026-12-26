"""Turn a .vtt caption file (YouTube or Whisper) into clean lines: "[MM:SS] text".

Usage: python3 -I vtt_to_text.py captions.vtt > transcript.txt
Auto-generated captions repeat each line as it scrolls; recent repeats are dropped.
"""
import html
import re
import sys
from collections import deque

TIME = re.compile(r"^(?:(\d+):)?(\d\d):(\d\d)\.\d+ --> ")
TAG = re.compile(r"<[^>]+>")


def stamp(seconds):
    h, rest = divmod(seconds, 3600)
    m, s = divmod(rest, 60)
    return f"{h}:{m:02}:{s:02}" if h else f"{m:02}:{s:02}"


def main(path):
    start, seen, out = 0, deque(maxlen=5), []
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            t = TIME.match(line)
            if t:
                h, m, s = (int(x or 0) for x in t.groups())
                start = h * 3600 + m * 60 + s
                continue
            if not line or line == "WEBVTT" or line.isdigit() or "-->" in line \
                    or line.startswith(("Kind:", "Language:", "NOTE")):
                continue
            text = html.unescape(TAG.sub("", line)).replace("\xa0", " ").strip()
            if text and text not in seen:
                seen.append(text)
                out.append(f"[{stamp(start)}] {text}")
    print("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1])
