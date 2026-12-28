# THE LAST DYNASTY — Season 1

A graphic novel by **Srijon Ghosh**. Seven Haryana families, a 20-year-old
attack, a duplicate truck number 17, and a journalist in Culiacán.

**Read it:** https://orbitarchives.github.io/The-Last-Dynasty/

Season 1 is 80 pages in three arcs — Arc I *The Envelope* (1–32),
Arc II *The Leak* (33–56), Arc III *The Seventh Name* (57–80).
Season 1 is complete — all 80 pages are live (2026-12-28).

Pages 01–05 are the creator's original pages, in his order:
01 The Silence Before the Storm · 02 The Mysterious Envelope ·
03 The Seven of the Alliance · 04 The Buried History ·
05 The Mexican Connection.

## Adding new pages (daily batches)

1. Drop the finished page image in as `pages/page-NN.jpg`
   (portrait 2:3, e.g. `pages/page-06.jpg`).
2. Run `python3 make-web-images.py` — this creates `pages/page-NN.svg`,
   a text file with the image embedded as WebP. The site loads the `.svg`
   version because the GitHub connector snapshot push only accepts UTF-8
   text files, not binary JPGs.
3. Add one line to the `PAGES` array in `pages.js`:
   `{ n: 6, title: "..." },`
4. Push `index.html`, `pages.js`, `README.md`, `make-web-images.py`,
   `assets/cover.svg`, `assets/emblem.svg`, `assets/emblem-small.svg`,
   `assets/ring.svg`, `assets/emblem-mark.svg`,
   `assets/castillo-dragon.svg`, `assets/hidden-mark.svg`
   and `pages/page-*.svg`
   to `main` (root).
   Progress, library and reader update automatically from `pages.js`.

## Emblem artwork

Supplied by Srijon Ghosh (2026-12-22): the gold Scorpio 'm' emblem.
Sources in `assets/`: `emblem.jpg` (emblem in its gold ring on black
marble — site logo, hero, footer, favicon, og:image), `ring.jpg`
(empty gold ring frame — rotating ornament behind the cover) and
`emblem-mark.jpg` (bare gold 'm' on white — `make-web-images.py`
converts the white to transparency for section dividers, coming-soon
slots and the reader backdrop). Generated `.svg` versions
(`emblem.svg` 600px, `emblem-small.svg` 192px, `ring.svg` 900px,
`emblem-mark.svg` 400px transparent) are what the site loads.

The Three Marks section (2026-12-22) adds two more supplied marks:
`castillo-dragon.jpg` (gold dragon head on black — the Castillo
mark; `castillo-dragon.svg` 640px, margin trimmed) and a third mark
that stays unrevealed for now. Its clear source is kept outside this
folder in the private project assets and must never be copied in or
pushed; `make-web-images.py` writes only `hidden-mark.svg` (520px),
a rendering with the blur and darkening baked into the pixels, so
the mark stays veiled even when the asset is viewed directly.
Only `.svg` files are ever pushed — never the `.jpg` sources.

Written & Designed by Srijon Ghosh.

## Fonts

Chosen by Srijon Ghosh: **Futura Medium** for display/headings,
**Montserrat** for navigation, buttons and labels, and
**SF Pro Display** for body text.

Montserrat is embedded in `index.html` as Latin-subset woff2
(Regular 400, Medium 500, SemiBold 600, Bold 700) under the
SIL Open Font License 1.1 — Copyright 2024 The Montserrat.Git
Project Authors (https://github.com/JulietaUla/Montserrat.git),
https://openfontlicense.org

Futura and SF Pro Display are proprietary fonts and are **not**
embedded or redistributed in this repository. They are referenced
by local family name only, so devices that already have them
(iPhone/Mac) render the real fonts, with embedded Montserrat as
the fallback for everyone else.

## Reads counter

The hero and footer show a public reads count, powered by
[Abacus](https://abacus.jasoncameron.dev) — a free counter service
that needs no account or API key. Counter name:
`orbitarchives-the-last-dynasty/reads`.

What is sent: one simple request per browser session
(`.../hit/...` the first time, `.../get/...` after that, guarded
by `sessionStorage` so refreshes do not inflate the number).
No cookies are set by this site, no personal data is collected,
and there is no other tracking. The count is visits/reads, not
verified unique people, and because the counter is public it
could in principle be inflated by others. If the service is
unreachable, the counter simply stays hidden.

Instagram source split (added 2026-12-23): the bio links on
@inkorbit.art and @orbit.archives carry `?src=ig-cotton` /
`?src=ig-orbit`. Tagged arrivals also count once per session on
`orbitarchives-the-last-dynasty/reads-instagram` (plus per-account
`reads-ig-cotton` / `reads-ig-orbit`), and the hero/footer then
show "👁 N READS · M FROM INSTAGRAM" once M is above zero. The
`src` tag is removed from the address bar after counting, so
shared/bookmarked links stay clean. Reads before 2026-12-23
cannot be attributed to a source retroactively — the Instagram
count starts from zero on that date. The tag identifies only
which bio link was tapped; no personal data is sent.
