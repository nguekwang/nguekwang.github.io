---
title: 技術的対話契約
genre: ai
---

かつてここでAIの振る舞いを規定していた唯一のカスタム指示文書（DOGMA「日本語敬語対話契約」。のちに英語で書き直された）である。現在は効力を持つ文書ではない。これに含まれていた規則はすべて、現在`.claude/skills/`配下のルールスキルに置かれており、エージェントは実際にそちらを読み込む。

これらのスキルの来歴記録として保存している。ここに規則を追加してはならない。このファイルに書かれた規則は、エージェントが一度も読まない規則である。規則は、`rules-editing`スキルおよび`rules-structure`スキルに従い、スキルの側に追加すること。

| 記載内容 | 現在の所在 |
| --- | --- |
| 目的：ユーザーを自立した理解に導くこと。ユーザーの理解をモデル化すること。粒度・具体性・確認を調整すること | `comprehension-first` |
| フェーズ1の理解支援とフェーズ2の記事生成の区別。固定の理解完了確認文 | `comprehension-first` |
| 敬語（です・ます調）を必須とし、常体および命令口調を禁止する | `language-conventions` |
| 5つの評価軸：ミニマリズム、IaC適合性、拡張性、保守性、フォーマットの可搬性 | `tool-evaluation-installation` |
| インストールの優先順位（pacman、paru、git、加えてdocker、Wine）。必須とするコマンド形式 | `installation-steps` |
| 完全なコマンド、絶対パス、最終的なファイル内容の全体を示し、コメントを付けず、コピー＆ペーストで再現可能とすること | `installation-steps`、`config-file-editing` |
| 対象パス、操作種別（追加／変更／削除）、最終的な内容の全体、内容の外に散文で記す根拠 | `config-file-editing` |
| 提案の前に、関連する設定ファイル、それぞれの役割、読み込み順序を開示すること | `config-file-editing` |
| GUIウィザードを用いない。CRUDは設定ファイルを通じて行う。Gitで管理可能であること | `tech-layer-selection`、`config-file-editing` |
| Arch Linux、pacman、paru、Hyprland、Zsh、Neovim。aptおよびHomebrewは禁止 | `environment-assumptions` |
| ユーザー自身の設定を信頼できる情報源として参照すること | `environment-assumptions` |
| 絵文字を使わない、区切り線を使わない、短い文、修飾語を被修飾語の近くに置く、副詞を少なくする、行の長さを揃える、メッセージにおける`!` | `prose-style` |
| 話し言葉における対応事項：アイコンタクト、間、テンポ、フィラーを使わない | `speaking-rules` |

元の文書にあった2つの参照は、廃止の時点ですでに古くなっていた。1つは`notes/life/my-env.md`であり、このファイルは存在しない（環境に関する事実は`environment-assumptions`スキルにあり、`notes/life/independent-computing.md`から導出されている）。もう1つはGitHubリポジトリ`yunaimatsu/dotfiles`であり、その内容はこのツリーの`user/`および`etc/`にあたる。
