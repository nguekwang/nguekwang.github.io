---
paths:
  - "static/**"
---

# Static files (`static/`)

Copied to the site as they are (CSS, JS). Files with a value taken from `data/` (such as `robots.txt`, whose sitemap URL comes from `url` in `data/site.yaml`) are templates instead (see `generated-values.md` in `research-aide`).

- `static/style.css` is the one place for style. Do not add per-page or per-language style rules.
- Three font sizes only (the owner's rule): `--font-size-heading` (page titles), `--font-size-subheading` (section and post headings) and `--font-size-paragraph` (everything else), defined next to `--font` in `static/style.css`. Every `font-size` uses one of them; never write a size in pixels. The design check fails on any other size (`font_sizes` in `design-check.json`). The printed CV (`templates/cv.css`) is a PDF, not a page, and keeps its own sizes.
- Two line widths only (the owner's rule): every border is `--border-width`, and the keyboard focus outline (`:focus-visible`) is `--focus-width`, both next to `--font` in `static/style.css`. Never write another width. The design check fails on any other (`line_widths` in `design-check.json`). The printed CV keeps its own lines.
- The CSS must work in Chromium, Firefox and WebKit (Safari): see `css-and-browsers.md`.
- Switching language must not add a browser history entry, so Back goes to the page before, not to the previous language. `static/lang.js` fetches the other language version and swaps it in with `history.replaceState()` (falling back to `location.replace()`); the URL still shows `/<lang>/`. Keep it an enhancement: the links must still work without JavaScript.
- Every script must work under the pages' Content-Security-Policy (`tools/security_policy.py`; see `security.md`). If a script needs a new source, change the policy there in the same pull request.
