---
paths:
  - "templates/**"
---

# Templates (`templates/`)

HTML structure only. Page text comes from `data/`; never write page text into a template.

- Fix layout once here (or in `static/style.css`). Never special-case a single page, language or link.
- Do not write `target` or `rel` on links. The build adds `target="_blank" rel="noopener noreferrer"` to every `http(s)` link outside `site.url` (`open_external_in_new_tab()` in `tools/build.py`). `mailto:` links, in-page anchors and links between the site's own pages (such as the language menu) stay in the same tab.
- The language menu uses ordinary links to each `/<lang>/` page; `static/lang.js` enhances them (see `static.md`). Pages that load it need `connect-src 'self'` in their Content-Security-Policy.
- Page order (`templates/page.html.j2`): the header has the name, the name in the other script (`alt_name`) and the email, GitHub and CV buttons. Below it: research topics, keywords, the talks carousel (when there are talks), current research, publications and talks, projects, outlook, background, languages, contact. Change the order only at the owner's request. Do not move the graduation line back to the top.
- The translation request is the last item of the language menu: a `mailto:` link whose subject and body come from `translation_request` in `data/site.yaml` (English noun phrases).
- Sub-pages under `/<lang>/` (`names.html.j2`, `ai_tools.html.j2`, the blog's `blog.html.j2` and `post.html.j2`) extend `templates/subpage.html.j2`, which holds their head, language menu, back link and footer. Change that layout once there; a post overrides only the back link's `back` block, to lead back to the blog.
- `templates/robots.txt.j2` builds `_site/robots.txt`; its sitemap URL comes from `url` in `data/site.yaml`.
- `templates/llms.txt.j2` builds `_site/llms.txt`, a plain-text English summary for AI assistants, from `data/i18n/en.yaml`.
- Every page head starts with `<meta charset>` and then includes `templates/security.html.j2` with its `policy` (see `security.md`). No `<style>` elements or `style=` attributes.
- Every page head includes `templates/robots.html.j2`, which adds `noindex` only to pull request previews (`build.py --preview`). New page templates must include it too.
- Every page head includes `templates/icons.html.j2` (with `up`, the path back to the site root), which links `static/favicon.svg` and `static/favicon-192.png` (the same drawing at 192 x 192, a multiple of 48 px as search engines want). New page templates must include it too; when the SVG changes, redraw the PNG from it.
