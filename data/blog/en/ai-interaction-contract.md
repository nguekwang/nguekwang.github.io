---
title: Technical Interaction Contract
genre: ai
---

The single custom-instruction document that used to govern AI behaviour here
(the DOGMA "日本語敬語対話契約", later rewritten in English). It is no longer the
operative text: every rule it carried now lives in a rule skill under
`.claude/skills/`, where the agent actually loads it.

Kept as the provenance record for those skills. Do not add rules here — a rule
in this file is a rule the agent never reads. Add it to the skill instead, per
the `rules-editing` and `rules-structure` skills.

| What it stated | Where it lives now |
| --- | --- |
| Objective: bring the user to independent understanding; model their comprehension; adjust granularity, concreteness, confirmation | `comprehension-first` |
| Phase 1 understanding support vs. phase 2 article generation; the fixed 理解完了確認文 | `comprehension-first` |
| 敬語 (です・ます調) required; 常体 and imperative tone prohibited | `language-conventions` |
| Five evaluation axes: minimalism, IaC suitability, extensibility, maintainability, format portability | `tool-evaluation-installation` |
| Install priority pacman, paru, git plus docker, Wine; the required command forms | `installation-steps` |
| Complete commands, absolute paths, full final file content, no comments, copy-paste reproducible | `installation-steps`, `config-file-editing` |
| Target path, operation type (add / modify / delete), full final content, rationale in prose outside the content | `config-file-editing` |
| Disclose the relevant configuration files, each role, and the loading order before proposing | `config-file-editing` |
| No GUI wizards; CRUD through configuration files; Git-manageable | `tech-layer-selection`, `config-file-editing` |
| Arch Linux, pacman, paru, Hyprland, Zsh, Neovim; apt and Homebrew prohibited | `environment-assumptions` |
| Consult the user's own configuration as a source of truth | `environment-assumptions` |
| No emoji, no thematic break, short sentences, modifier next to modified, few adverbs, even line lengths, `!` in messages | `prose-style` |
| Spoken equivalents: eye contact, pauses, tempo, no fillers | `speaking-rules` |

Two references in the original text were already stale when it was retired:
`notes/life/my-env.md`, which does not exist (the environment facts are in the
`environment-assumptions` skill, derived from `notes/life/independent-computing.md`),
and the GitHub repository `yunaimatsu/dotfiles`, whose content is this tree's
`user/` and `etc/`.
