"""Put local images into an HTML file as data URIs, so it is self-contained.

Usage: python3 -I embed_images.py notes.html notes-final.html
Image paths are read relative to the input file. Fails if one is missing.
"""
import base64
import pathlib
import re
import sys

TYPES = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
         ".webp": "image/webp", ".gif": "image/gif"}


def main(src, dst):
    page = pathlib.Path(src)
    html = page.read_text(encoding="utf-8")

    def inline(m):
        ref = m.group(2)
        if ref.startswith(("data:", "http:", "https:")):
            return m.group(0)
        img = page.parent / ref
        kind = TYPES.get(img.suffix.lower())
        if not kind or not img.is_file():
            sys.exit(f"Cannot embed image: {ref}")
        data = base64.b64encode(img.read_bytes()).decode()
        return f'{m.group(1)}data:{kind};base64,{data}"'

    html = re.sub(r'(<img\b[^>]*?\bsrc=")([^"]+)"', inline, html)
    pathlib.Path(dst).write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
