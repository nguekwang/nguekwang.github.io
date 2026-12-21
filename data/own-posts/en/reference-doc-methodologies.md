---
title: Reference Doc Methodologies
genre: dev-tools
---

Reusable methodologies for producing systematic technical reference documentation, developed while organizing this notes vault.

## CLI Command Classification Schema

A reusable approach for organizing any Linux/CLI program's commands into a consistent, hierarchical structure. Use whenever documenting or learning a new CLI tool systematically. The classification is MECE and based on two top-level categories.

### Top-Level Categories

| Category | Description |
| --- | --- |
| **meta / config** | Commands that inspect or configure the tool itself — version, help, settings, environment, authentication |
| **manipulation** | Commands that operate on resources — further divided by CRUD |

### Manipulation Sub-Categories

| Sub-Category | Description |
| --- | --- |
| **Create** | Commands that create or initialize a new resource |
| **Read** | Commands that list, show, describe, or query existing resources |
| **Update** | Commands that modify, edit, or patch an existing resource |
| **Delete** | Commands that remove or destroy a resource |

### Hierarchy Rule

Reflect the actual CLI syntax as nested levels: `<cmd> → <sub-command> → <sub-sub-command> → ...`. Each level is indented and labelled to reflect the actual CLI syntax. For each command, show:

- The full command syntax
- Key flags/options with a brief description
- One-line description of what it does

### Auxiliary Operations (optional)

If commands do not cleanly fit CRUD (e.g., comment, trigger, sync), group them under an `## auxiliary` heading with a brief note on why they are separate.

### Worked examples

- **`gh` (GitHub CLI)** — `gh project` commands map cleanly to CRUD across three resource types: Issue, Project Item, and Project itself. Auxiliary operations (comments, field management) were grouped separately since they do not map to a primary resource lifecycle. Hierarchy depth went three levels deep: `gh project item-edit --field-id ...`. This confirmed the schema is robust enough to handle multi-resource CLI tools with nested sub-commands.
- **WezTerm** — see `wezterm.md`, which is organized with this same schema (meta/config, manipulation by CRUD, auxiliary operations for input handling/graphics/shell integration/hyperlinks/notifications).

## repo-map — OSS Repository Structure Reference

A methodology for explaining an entire OSS repository's structure: enumerate every top-level directory, Git submodule, and top-level file, describe each role, and group them loosely (MECE) by architectural layer, producing a `<SUBJECT>_REPO_DIRECTORY.md` reference (Japanese output, per this convention). Use when given an OSS/GitHub repo URL and asked to organize/explain/map/anatomize its source structure "like the Linux kernel / Chromium" docs.

### Gold standard — read existing examples first

Before writing a new one, read existing well-formed examples to match structure, tone, and granularity. (Originally: `data-lake/linux/docs/LINUX_REPO_DIRECTORY.md` organized around the OS's foundation->control->support axis, and `data-lake/browser/engines/chromium/CHROMIUM_REPO_DIRECTORY.md` organized around a layered-architecture axis — these lived in a separate personal repo, not this one.)

### Output structure (in this order)

1. **Title** — `# <Name>リポジトリ ディレクトリ構成`
2. **TODO checklist** (code block) — mark finished items `[x]`, leave next steps (e.g. deeper subdirectory dives) as `[ ]`
3. **Intro blockquote** — link to the repo, the **baseline commit + date**, total top-level count (`N directories + M submodules + K files`), and any project-specific caveats (e.g. primary development happens on Gerrit/mailing list)
4. **Table of contents**
5. **Full top-level MECE structure** — the grouping shown as a single code block (see "Choosing a grouping axis" below)
6. **Key sibling boundaries** — bullet list of easily-confused sibling pairs and where the line is drawn (`A vs B`: …)
7. **Top-level directory table** — grouped in the same order as the structure, `directory | role` — **every directory, none omitted**
8. **Submodules (external repo references)** — entries of type `commit` from `git ls-tree`; note public/private
9. **Top-level files** — grouped by kind (build / ownership & governance / presubmit-CI / license & admin / static analysis & style / VCS control, …), `file | role` — **every file, none omitted**

Deeper dives into each directory's subdirectories are a **next step**: the first pass should complete the top-level enumeration and grouping, leaving deeper dives noted in the TODO.

### Procedure

1. **Get an authoritative listing (treeless clone)** — a full clone is too large; a treeless, no-checkout clone is enough to enumerate:
   ```bash
   cd "$SCRATCHPAD"
   git clone --depth=1 --filter=tree:0 --no-checkout https://github.com/<owner>/<repo>.git r
   cd r
   git ls-tree HEAD | awk '{print $2, $4}' | sort   # type (blob/tree/commit) + name, fully enumerated
   git log -1 --format='%H %ci'                       # baseline commit + date
   ```
   `tree` = directory, `blob` = file, `commit` = **Git submodule** (external repo reference) — count these three separately.
2. **Enumerate completely and count** — capture every top-level `tree`/`commit`/`blob`; the `N + M + K` total must match the row counts in the later tables.
3. **Verify ambiguous entries against the real content** rather than guessing:
   ```bash
   git cat-file -p HEAD:<dir>/README.md              # a README usually reveals the role immediately
   git ls-tree HEAD:<dir> | awk '{print $2,$4}' | head # or infer from the directory's contents
   ```
4. **Choose the grouping axis (MECE)** — pick the one dominant structural axis for the project and partition top-level entries mutually-exclusively and exhaustively along it. Examples:
   - **Linux kernel**: execution phase x resource domain -> common libraries / boot-time execution / always-running (hardware-difference absorbers = resource-domain controllers) / development support
   - **Chromium**: layered architecture (lower layers don't know about upper ones) -> foundation -> OS/hardware abstraction -> core engine -> shared/extensions -> product (embedder) / external references / development support
   - How to find the axis: look for the dependency backbone ("lower = more generic, upper = more product-specific"), the execution phases, the resource domains, or the layer-separation line ("this is product code / this is foundation"). Always break out a `# 開発・ビルドの支援` (dev/build support) group separately (`build/`, `tools/`, `testing/`, `docs/`, `third_party/`, etc.).
5. **Articulate sibling boundaries** — for confusable neighboring directories, write `A vs B`: A is ~, B is ~. This is the highest-value part for the reader.
6. **Classify top-level files** — bundle all files, dotfiles included, by function: build system / ownership & review governance / presubmit-CI / project management & licensing / static analysis & code style / Git & tooling control.
7. **Placement and naming** — place under the existing structure by subject; filename is `<SUBJECT>_REPO_DIRECTORY.md` (uppercase snake case). If in doubt, propose one placement and proceed.
8. **Commit & push** — commit to the designated working branch and `git push -u origin <branch>` (don't open a PR unless the user asks).

### Quality checklist

- [ ] Every `tree`/`commit`/`blob` enumerated (table row counts = captured totals)
- [ ] Baseline commit and date recorded (for reproducibility)
- [ ] Grouping is MECE (no overlap, no gaps)
- [ ] Ambiguous directories verified against real content (not guessed)
- [ ] Sibling boundaries explained for the major confusable pairs
- [ ] Development-support group broken out separately
- [ ] Deeper dives left in the TODO; the first pass is complete at the top level
