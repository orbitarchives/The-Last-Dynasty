# THE LAST DYNASTY — Season 1

A graphic novel by **Srijon Ghosh**. Seven Haryana families, a 20-year-old
attack, a duplicate truck number 17, and a journalist in Culiacán.

**Read it:** https://orbitarchives.github.io/The-Last-Dynasty/

Season 1 is 80 pages in three arcs — Arc I *The Envelope* (1–32),
Arc II *The Leak* (33–56), Arc III *The Seventh Name* (57–80).
New pages arrive five at a time, every day.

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
   `assets/cover.svg` and `pages/page-*.svg` to `main` (root).
   Progress, library and reader update automatically from `pages.js`.

Written & Designed by Srijon Ghosh.
