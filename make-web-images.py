#!/usr/bin/env python3
"""Wrap page/cover JPGs as SVG files with embedded WebP.

Why: the GitHub connector snapshot push only accepts UTF-8 text files,
so binary JPGs cannot be pushed through it. An SVG containing a base64
WebP image is plain text, pushes fine, and browsers render it as a
normal image. This is the same approach used by Srijon's other sites.

Usage: python3 make-web-images.py
Reads  assets/cover.jpg and pages/page-NN.jpg
Writes assets/cover.svg and pages/page-NN.svg  (these are what the
site loads and what gets pushed to GitHub)
"""
import base64
import io
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent


def wrap(src: pathlib.Path) -> pathlib.Path:
    im = Image.open(src).convert("RGB")
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=84, method=6)
    b64 = base64.b64encode(buf.getvalue()).decode()
    w, h = im.size
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}"><image width="{w}" height="{h}" '
        f'href="data:image/webp;base64,{b64}"/></svg>'
    )
    dst = src.with_suffix(".svg")
    dst.write_text(svg)
    print(dst.relative_to(ROOT), f"{dst.stat().st_size//1024} KiB")
    return dst


if __name__ == "__main__":
    wrap(ROOT / "assets" / "cover.jpg")
    for jpg in sorted((ROOT / "pages").glob("page-*.jpg")):
        wrap(jpg)
