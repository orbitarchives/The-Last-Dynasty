#!/usr/bin/env python3
"""Wrap page/cover/emblem images as SVG files with embedded WebP.

Why: the GitHub connector snapshot push only accepts UTF-8 text files,
so binary JPGs cannot be pushed through it. An SVG containing a base64
WebP image is plain text, pushes fine, and browsers render it as a
normal image. This is the same approach used by Srijon's other sites.

Usage: python3 make-web-images.py
Reads  assets/cover.jpg, pages/page-NN.jpg and the emblem sources
       assets/emblem.jpg (combined gold 'm' in ring, black marble),
       assets/ring.jpg (empty gold ring frame, black marble),
       assets/emblem-mark.jpg (bare gold 'm' on white),
       assets/castillo-dragon.jpg (gold dragon head on black),
       and the hidden-mark source kept OUTSIDE this folder in the
       private project assets (never copied into the site source,
       never pushed — only its veiled rendering below is public)
Writes assets/cover.svg, pages/page-NN.svg and
       assets/emblem.svg (600px, hero / og:image),
       assets/emblem-small.svg (192px, nav / footer / favicon),
       assets/ring.svg (900px, hero backdrop ornament),
       assets/emblem-mark.svg (400px, white converted to transparency),
       assets/castillo-dragon.svg (640px, black margin trimmed),
       assets/hidden-mark.svg (520px, blur + darkening baked in so
       the mark itself stays unrevealed even viewed directly)
These .svg files are what the site loads and what gets pushed to GitHub.
Daily page additions work exactly as before; emblem assets are simply
regenerated alongside them.
"""
import base64
import io
import pathlib

from PIL import Image, ImageEnhance, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent


def wrap_image(im: Image.Image, dst: pathlib.Path, quality: int = 84) -> pathlib.Path:
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=quality, method=6)
    b64 = base64.b64encode(buf.getvalue()).decode()
    w, h = im.size
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}"><image width="{w}" height="{h}" '
        f'href="data:image/webp;base64,{b64}"/></svg>'
    )
    dst.write_text(svg)
    print(dst.relative_to(ROOT), f"{w}x{h}", f"{dst.stat().st_size//1024} KiB")
    return dst


def wrap(src: pathlib.Path) -> pathlib.Path:
    """Original behaviour: full-size RGB wrap (cover + comic pages)."""
    im = Image.open(src).convert("RGB")
    return wrap_image(im, src.with_suffix(".svg"))


def wrap_resized(src: pathlib.Path, dst_name: str, max_px: int, quality: int = 82) -> pathlib.Path:
    im = Image.open(src).convert("RGB")
    im.thumbnail((max_px, max_px), Image.LANCZOS)
    return wrap_image(im, src.parent / dst_name, quality=quality)


def transparent_mark(src: pathlib.Path, dst_name: str, max_px: int = 400) -> pathlib.Path:
    """Bare gold 'm' on white -> transparent WebP, no white halo.

    Alpha comes from how far the darkest channel sits below white
    (the gold's blue channel is low, white is 255 everywhere), then
    the white is un-multiplied out of the edge pixels so they stay
    gold instead of turning pale on the site's dark background.
    """
    im = Image.open(src).convert("RGB")
    try:
        import numpy as np

        a = np.asarray(im).astype(np.float32)
        mn = a.min(axis=2)
        alpha = np.clip((250.0 - mn) / 170.0, 0, 1)
        fg = np.zeros_like(a)
        for c in range(3):
            fg[:, :, c] = np.where(
                alpha > 0.01,
                (a[:, :, c] - 255 * (1 - alpha)) / np.maximum(alpha, 0.01),
                0,
            )
        rgba = np.dstack([np.clip(fg, 0, 255), alpha * 255]).astype(np.uint8)
        out = Image.fromarray(rgba, "RGBA")
    except ImportError:
        # Fallback without numpy: alpha only (edges slightly paler).
        r, g, b = im.split()
        from PIL import ImageChops

        mn = ImageChops.darker(ImageChops.darker(r, g), b)
        alpha = mn.point(lambda v: max(0, min(255, int((250 - v) / 170 * 255))))
        out = im.convert("RGBA")
        out.putalpha(alpha)
    # Trim the empty margin, keeping a little breathing room.
    bbox = out.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    if bbox:
        pad = 24
        out = out.crop((
            max(0, bbox[0] - pad),
            max(0, bbox[1] - pad),
            min(out.width, bbox[2] + pad),
            min(out.height, bbox[3] + pad),
        ))
    out.thumbnail((max_px, max_px), Image.LANCZOS)
    return wrap_image(out, src.parent / dst_name, quality=86)


def castillo_mark(src: pathlib.Path, dst_name: str, max_px: int = 640) -> pathlib.Path:
    """Gold dragon head on black: trim the black margin, keep a pad."""
    im = Image.open(src).convert("RGB")
    bbox = im.convert("L").point(lambda v: 255 if v > 24 else 0).getbbox()
    if bbox:
        pad = 36
        im = im.crop((
            max(0, bbox[0] - pad),
            max(0, bbox[1] - pad),
            min(im.width, bbox[2] + pad),
            min(im.height, bbox[3] + pad),
        ))
    im.thumbnail((max_px, max_px), Image.LANCZOS)
    return wrap_image(im, src.parent / dst_name, quality=84)


def hidden_mark(src: pathlib.Path, dst: pathlib.Path, px: int = 520) -> pathlib.Path:
    """Veiled teaser rendering: the concealment is baked into the pixels.

    The source is crushed to a tiny thumbnail and scaled back up, then
    heavily blurred and darkened, so no detail survives — viewing the
    published asset directly reveals nothing. The clear source lives
    outside the site folder and is never pushed.
    """
    im = Image.open(src).convert("RGB")
    im = im.resize((px, px), Image.LANCZOS)
    im = im.resize((14, 14), Image.BILINEAR).resize((px, px), Image.BILINEAR)
    im = im.filter(ImageFilter.GaussianBlur(26))
    im = ImageEnhance.Brightness(im).enhance(0.3)
    im = ImageEnhance.Contrast(im).enhance(0.82)
    return wrap_image(im, dst, quality=78)


if __name__ == "__main__":
    wrap(ROOT / "assets" / "cover.jpg")
    for jpg in sorted((ROOT / "pages").glob("page-*.jpg")):
        wrap(jpg)
    # Emblem artwork supplied by the creator (2026-12-22).
    assets = ROOT / "assets"
    if (assets / "emblem.jpg").exists():
        wrap_resized(assets / "emblem.jpg", "emblem.svg", 600)
        wrap_resized(assets / "emblem.jpg", "emblem-small.svg", 192)
    if (assets / "ring.jpg").exists():
        wrap_resized(assets / "ring.jpg", "ring.svg", 900, quality=80)
    if (assets / "emblem-mark.jpg").exists():
        transparent_mark(assets / "emblem-mark.jpg", "emblem-mark.svg", 400)
    # Faction marks (2026-12-22): Castillo dragon is public; the third
    # mark stays veiled — its clear source is private, outside this
    # folder, and only the blurred rendering is written here.
    if (assets / "castillo-dragon.jpg").exists():
        castillo_mark(assets / "castillo-dragon.jpg", "castillo-dragon.svg", 640)
    hidden_src = (
        ROOT.parent / "projects" / "the-last-dynasty" / "assets"
        / "emblem" / "hidden-mark-source.jpg"
    )
    if hidden_src.exists():
        hidden_mark(hidden_src, assets / "hidden-mark.svg", 520)
