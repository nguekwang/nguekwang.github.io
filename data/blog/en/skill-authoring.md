---
title: Authoring Claude Code Skills
genre: ai
---

The spec for writing a skill, and the design for a self-evolving skill-generation
loop, both of which have since moved into the skill tree where the agent reads
them.

| What it held | Where it lives now |
| --- | --- |
| Placement, frontmatter fields, naming rules, how to write `description`, the `SKILL.md` template, auxiliary files, dynamic context injection, repo conventions | `.claude/skills/skill-create/reference.md` |
| The MUSE-Autoskill 4-stage loop (REUSE, CREATE, TEST, MEMORIZE) | `.claude/skills/skill-create/SKILL.md` — implemented, no longer a proposal |
| The `registry.md` format | `.claude/skills/skill-create/registry.md` |
| `test-skill.sh`, the structural test | `.claude/skills/skill-create/scripts/test-skill.sh` |

Kept as the provenance record. Do not add authoring rules here; add them to
`reference.md`, which is the file the `skill-create` skill actually links to.
