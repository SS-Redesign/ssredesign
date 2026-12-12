# Sunningdale School: website redesign

A static redesign of sunningdaleschool.co.uk. All 40 pages of current content, one consistent template.

- `index.html` and the other `*.html` files: the generated site (open `index.html`, no build needed)
- `style.css`, `site.js`: shared design system and behaviour
- `build/`: Python generator (`python3 build/build.py`) that rebuilds pages from `content/` (text copied from the live site)
- Photos are loaded from the school's own site; replace the URLs in `build/sitecfg.py` and `build/home.py` to self-host.
