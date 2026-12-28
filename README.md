# Caught Short

Mobile WebAR toilet-finder game by BCVR Immersive. Live at https://loo.bcvr.io

Two editions, one source:

- `src/app.template.html` - the whole app. Shared lines go to both editions; lines under `%%festive` or `%%standard` go to one.
- `src/editions/<edition>/assets/` - icons and art files for each edition.
- `editions.json` - which edition is live at the root, by date (London time).
- `build.py` - builds the site into `_site/`. GitHub Actions runs it on every deploy.

Addresses: the live edition is at the root, and both are always at `/standard/` and `/festive/`. `/open/` redirects to the root (old links). `/stats/` is the live stats page.

## Bringing the Festive Edition back
Add two lines to `editions.json` and push, for example:

    { "from": "2027-12-01", "edition": "festive" },
    { "from": "2028-01-04", "edition": "standard" }

Nothing else changes: the web address and QR code stay the same, and the Festive Edition includes every shared update made since. Check it first at `/festive/`.
To switch by hand straight away, add an entry with today's date.

## Local check
    python3 build.py _site --live festive

Technical notes on the AR modes are in `README-open.md`. `archive/festive-2026-zappar/` is the old Zappar build (v25), kept for reference and not published. The 2026 Festive Edition exactly as it ran is commit `75286d1`.
