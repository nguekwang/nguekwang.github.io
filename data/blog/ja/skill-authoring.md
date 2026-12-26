---
title: Claude Codeスキルの作成
genre: ai
---

スキルを記述するための仕様と、自己進化型のスキル生成ループの設計である。いずれもその後、エージェントが読み込むスキルツリー内へ移された。

| 記載していた内容 | 現在の所在 |
| --- | --- |
| 配置、フロントマターのフィールド、命名規則、`description`の書き方、`SKILL.md`のテンプレート、補助ファイル、動的コンテキスト注入、リポジトリの規約 | `.claude/skills/skill-create/reference.md` |
| MUSE-Autoskillの4段階ループ（REUSE、CREATE、TEST、MEMORIZE） | `.claude/skills/skill-create/SKILL.md`（実装済みであり、もはや提案ではない） |
| `registry.md`の形式 | `.claude/skills/skill-create/registry.md` |
| 構造テストである`test-skill.sh` | `.claude/skills/skill-create/scripts/test-skill.sh` |

本稿は来歴の記録として残している。執筆規則は本稿には追加せず、`skill-create`スキルが実際にリンクしているファイルである`reference.md`に追加すること。
