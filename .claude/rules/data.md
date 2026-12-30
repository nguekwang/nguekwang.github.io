---
paths:
  - "data/**"
---

# Data (`data/`)

All page text lives here as YAML. HTML structure is in `templates/`.

- `data/site.yaml`: site-wide settings, names, language order (`languages`), keyword groups and their order (`keywords`). Page titles are `<name> – <site_title>` (built by `site_title()` in `tools/build.py`): `site_title` is page text in each language file, and the name is `name.ja` on Japanese pages and `name.latin_title` (surname first, the owner's choice) elsewhere.
- `data/i18n/<code>.yaml`: all page text for one language.
- `data/talks.yaml`: talks (language-independent).
- `data/publications.yaml`: publications and theses (see below).
- `data/institutions.yaml`: institution names per language (official or translated).
- `data/privacy.yaml`: allow list for `tools/privacy_check.py` (see `build-and-ci.md`).
- `data/translation.yaml`: machine translation settings: model, the languages the owner's English notes are translated into (`own_post_languages`), keys each language writes itself (`own_keys`), and terms kept as written in English (`protected_terms`) (see `writing-style.md`).
- `data/ai_tools.yaml`: services that read a project's GitHub repository, and each project's public repository (see `projects.md`).
- `data/blog/<code>/<genre>/<slug>.md`: blog posts, one folder per language and in it one folder per genre, sources and machine translations side by side (see below).

## Every language has the same items

- The site's languages are the ones listed under `languages` in `data/site.yaml`. Apply every change to all of them, not only to Japanese or English.
- Every language file must have exactly the same keys, list lengths and keyword ids as `en.yaml`. Only `mt_notice` may be empty (see `writing-style.md`).
- When adding a key or a list item, add it to every language file in the same change. `python3 tools/build.py --check` (and CI) fails otherwise. Fix the data; never add a fallback.
- Do not hard-code the number of languages anywhere; it grows when someone requests a new translation. More generally, never write a count or a value the build can derive (`generated-values.md` in `research-aide`).
- To add a language: copy `data/i18n/en.yaml` to `data/i18n/<code>.yaml`, translate every value, and add the code to `languages`.

## Keywords

- Keywords are shown in groups. `keywords` in `data/site.yaml` lists the groups in display order, each with a `group` id and its keyword ids (`items`).
- Every language file has a label for each group under `keyword_groups` and a translation for each keyword under `keywords`. A keyword belongs to exactly one group.
- Keep the groups in line with the research text (`interests`, `current`): language comparison first, then theoretical linguistics (including analytic philosophy, at the owner's request), objects of study, mathematics and data, and technology (the last two next to each other). Group labels name fields at the same level; do not use a label (such as "research areas") that covers the other groups.
- Do not list keywords whose fields overlap as separate items: merge them into one (for example "Probability theory and statistics"), and do not repeat a group label as a keyword.

## Values that are not page text

- `updated` in each language file is only a label with one `{date}` placeholder. The date comes from git (see `build-and-ci.md`); never write a date in the YAML.
- `same_as` in `data/site.yaml` lists the owner's other profiles for the JSON-LD (GitHub now; add ORCID and researchmap when they exist).
- The writing direction (`dir`, `rtl` or `ltr`) is not written in the language files: `text_dir()` in `tools/build.py` takes it from the language's CLDR data in Babel, and `tools/screenshots.py` and `tools/browser_check.py` find the right-to-left languages the same way.
- `verification` in `data/site.yaml` holds the Google Search Console and Bing Webmaster Tools tokens (HTML meta tag method).

## Publications

- Every publication or thesis is one entry in `data/publications.yaml`, newest first. Never write one into a template or a language file. The build lists every entry on every language page, in the CV and in `llms.txt`.
- Each entry has the title as written (`title`, `lang`), the English title (`title_en`, required when the title is not English), `year`, `type` and optional `status`. Every language shows both titles.
- A line reads `<title> (<English title>) (<year>) (<type>, <status>)`, as the owner asked, with no label in front; for example `言語間の類似度の定量的な算出（A Quantitative Analysis of Cross-Linguistic Similarity）（2026）（卒業論文、非公開）`.
- The brackets, comma and spacing come from `pub_title_en`, `pub_note` and `list_sep` in each language file, written as that language's modern official documents write them. The year uses the language's digits (`digits.md`).
- A new `type` or `status` needs a translation under `pub_types` or `pub_status` in every language file in the same change; `python3 tools/build.py --check` fails otherwise.

## Blog posts

- Every post is one file per language at `data/blog/<code>/<genre>/<slug>.md`, in the folder of its genre (the owner's choice, so the files are grouped by genre), with a kebab-case slug, YAML front matter between two `---` lines, and a CommonMark body with tables. Raw HTML is turned off (`markdown()` in `tools/build.py`), so a post cannot bring inline style or script. A new language needs only a new folder.
- The file whose front matter has `genre` is the post's source, written in its folder's language; a file with the same name in the same genre folder of another language is its machine translation, holding only `title`. A slug has one source (`python3 tools/build.py --check` fails otherwise), so a post's address never depends on the language.
- English is the source of every translation (`translation_languages()` in `tools/build.py`, the owner's choices): an English post with `translate: all` in its front matter is translated into every other language, Japanese and Spanish included; every other English post (the owner's notes) into each language of `own_post_languages` in `data/translation.yaml` (Japanese); a post in another language (the owner's notes, published as written) is not translated. `.github/workflows/translate.yml` writes the translations; do not translate posts by hand. `python3 tools/build.py --check` fails when a translation is missing or has no source translated into its language.
- `genre` is one of `blog_genres` in `data/site.yaml`; each genre's name is under `blog_genres` in every language file. A translation's genre is its source's. `python3 tools/build.py --check` fails on a source without a known genre, on a source outside the folder of its genre, on a translation outside the genre folder of its source, and on a file directly in a language folder. To change a post's genre, change `genre` and move the file to the new genre's folder; `tools/translate.py` moves its translations (the address stays `/<lang>/blog/<slug>/`). A new genre needs its id in `blog_genres` and its name in every language file in the same change.
- Each language's blog page (`/<lang>/blog/`) starts with links to each genre that has posts in that language, in the order of `blog_genres`, then one small heading (`h3`) per genre with its posts under it, newest first; each post is at `/<lang>/blog/<slug>/`. A post's date is the date its source was first committed (from git with `--follow`, so moving a file keeps it; never written by hand).
- A post is shown only in the language of its source and the languages it is translated into, and its page's language menu, hreflang links and sitemap entry name only those languages. A post that is not translated into every language is the one exception to "every language shows the same thing" (the owner's choice, for the owner's study notes).
- Without any post in a language there is no blog in that language: no blog pages and no link to it on that language's profile page (no empty section).
