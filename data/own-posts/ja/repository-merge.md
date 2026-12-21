---
title: リポジトリ統合の記録(2026-09-26)
genre: dev-tools
---

## 統合の方法

1. 各リポジトリの作業ツリー(トップレベルの `.git` を除く全ファイル 4,025 パス)の和集合を取った。
2. 同一パスで内容が同一のもの(3,880 パス)はそのまま1つに。片方にしかないもの(115 パス)はそのまま採用。
3. 同一パスで内容が異なるもの(**30 件**)は「新しい方が勝ち」で解決した。新しさは「ファイルの mtime」と「そのパスに触れた最後の git コミット時刻」の大きい方で判定。採用されなかった側の全版を `.archive/conflicts/<旧リポジトリ名>/<パス>` に保存した。そこにしか無かった情報はその後すべて本体のファイルへ取り込んだうえで(下記「非採用版からの救出」)、`.archive/` ごと削除した。
4. 全ソースファイル 8,065 件について SHA-256 で「統合後ツリーのどこか(正位置または conflicts)に同一内容が存在する」ことを機械検証した(エラー 0 件)。

## 競合30件の解決結果

| パス | 採用 | 退避先(当時の .archive/conflicts/) |
|---|---|---|
| .claude/commands/org-research.md | semina | rc |
| .claude/hooks/vc-guard.py | rc | semina |
| .claude/hooks/vc-sync.sh | rc | semina |
| .claude/keybindings.json | semina | rc |
| .claude/settings.json | semina | rc |
| .claude/settings.local.json | semina | rc |
| .claude/skills/conversation-management/SKILL.md | semina | rc |
| .claude/skills/files-and-repository/SKILL.md | semina | rc |
| .claude/skills/mtg-system/docs/runbooks/meeting-command-path-setup.md | semina | rc |
| .claude/skills/rules-structure/SKILL.md | semina | rc |
| .claude/skills/skill-create/registry.md | semina | rc |
| .env.example | semina | rc |
| .gitconfig | rc | semina |
| .githooks/commit-msg | semina | rc |
| .githooks/pre-push | semina | rc |
| .githooks/pre-rebase | semina | rc |
| .gitmessage | semina | rc |
| .mcp.json | semina | rc |
| notes/life/finance.md | semina | rc |
| notes/life/independent-computing.md | rc | semina |
| notes/nvim.md | semina | rc |
| setup.sh | rc | semina |
| user/browsers/qutebrowser.py | rc | semina |
| user/hypr/foot.ini | semina | rc |
| user/hypr/hyprland.lua | semina | rc |
| user/hypr/waybar-config | semina | rc |
| user/zsh/zshrc | semina | rc |


## 注意点

- rc と semina の作業ツリーでは、git が追跡していた `audio/` と `storage/album/` 配下の大量のファイル(写真・動画・音声)が統合前からディスク上で削除された状態だった。その実体は旧 git 履歴の中にのみ残っていたため、**履歴の削除に伴いこのリポジトリからは完全に失われた**(別の場所にバックアップがあればそちらのみ)。
- rc/semina で「新しい方が勝ち」とした設定ファイル類(settings.json、zshrc、hyprland.lua など)は、両系統で独立に育っていた可能性がある。差分は精査済みで、非採用側にしか無かったものは下記のとおり取り込んだ。
- semina の `.git` には worktree 情報(`worktrees/`)が含まれていた。旧 worktree が残っていれば、そのリンクは切れている。

## 非採用版からの救出(2026-09-26、統合後の追加作業)

競合30件の「採用されなかった側にしか無い情報」を洗い出し、すべて本体のファイルへ取り込んだ。これを確認したうえで `.archive/` を削除した(2026-09-26)。以下はそのとき何をどこへ入れたかの記録。

取り込んだ内容:

| 対象 | 取り込んだもの |
|---|---|
| `.claude/hooks/block-new-top-dir.py` | **semina 版の162行の実装本体**。採用版は何もしないスタブだったため、ポリシー(`files-and-repository` の Top-Level Directories)が無効化されていた。再スタブ化を防ぐ経緯コメントを docstring に追記 |
| `.claude/settings.json` | **`followup-hook.py` の配線**(SessionStart と Stop)。フック実体はツリーにあるのに、どこからも呼ばれていなかった |
| `user/hypr/hyprland.lua` | systemd/D-Bus への環境変数 import、Wayland バックエンド環境変数7つ、`ecosystem.no_update_news`、`xwayland.force_zero_scaling`、DPMS 復帰2種、`cursor.hide_on_key_press`、全29バインドの `description`、輝度/音量の `repeating`+`locked`。結果として rc 版と完全一致 |
| `setup.sh` | **`setup_account()` / `ask_password()` / `probe_read_access()`** と `name_main_user`、ステップ表への `account:arch` 登録(sudo 必須ステップにも追加)、`setup_nvim` の旧名 `lazy-lock.json` シンボリックリンク掃除 |
| `.claude/skills/rules-structure/SKILL.md` | Core Identity 層への `followup-ledger` の列挙 |
| `.claude/skills/conversation-management/SKILL.md` | Todos を `followup-ledger` の台帳 id で参照する規定 |
| `user/hypr/foot.ini` | `[scrollback] lines=10000` |
| `user/zsh/zshrc` | `p()`(PATH の重複追加防止)。`BUN_INSTALL` の行をこれに切り替え |
| `user/hypr/waybar-config` | 音量ウィジェットの `"on-click": "pavucontrol"` |
| `README.md` | 分割の理由3点と、旧3リポジトリそれぞれの担当範囲 |

取り込まなかったもの(すべて旧リポジトリ名・パスの差で、採用版が正しいか上位互換):
`.gitconfig`、`.gitmessage`、`.githooks/*`、`vc-guard.py`、`vc-sync.sh`、`qutebrowser.py`、`meeting-command-path-setup.md`、`keybindings.json`、`settings.local.json`、`.mcp.json`、`.env.example`、`notes/nvim.md`、`notes/life/finance.md`、`commands/org-research.md`、`files-and-repository/SKILL.md`、`independent-computing.md`、旧 README 3版。

## 後から見つかった重複(2026-09-26 に解消)

`notes/anth/` の19ファイルが `notes/` 直下にも同名で存在していた。rc が分類ディレクトリに整理し、semina が平置きしていたため、和集合を取った結果どちらも残っていた。検出は統合作業そのものではなく、その後の skill / command 監査の途中。

18件はバイト同一。`overview.md` だけ2版あり、分類側にのみ `Micro-economics` と `Macro-economics` へのリンク2本があったが、その参照先 `Micro- Macro- Economics /Micro-economics .md` は存在しなかった。和集合を取り、リンクは実在する `micro-economics.md` / `macro-economics.md` へ張り替えて `notes/anth/` に一本化した。`notes/` 直下は主題クラスタを持たないノート9件だけになった。

## 未解決として残した点

- `user/zsh/zshrc` の `a nm "nvim ~/semina/Makefile"` は古いパスを指している(rc 版は `~/rc/Makefile` で同様に古い)。現在このツリーに `Makefile` は存在しないので、どちらも動かない。新しい置き場所が決まってから直すべき箇所。
- `.claude/skills/mtg-system/docs/runbooks/meeting-command-path-setup.md` も同様に `~/semina` を前提とした PATH 例を載せている。

# 旧アカウントのリポジトリ統合の記録(2026-10-05)


## 方針(ユーザー決定)

| 論点 | 決定 |
| --- | --- |
| git 履歴 | 接続しない。旧 4 リポジトリは GitHub 上で Archive(読み取り専用)し、URL で参照できる状態を保つ |
| 写真・動画・音声(`storage/` 2.3GB、`audio/`) | Git 管理から外し、Google Drive へ(Issue #37)。Archive した rc/semina に実体が残るので、移すまではそこから取得できる |
| dotfiles(`user/` `etc/` `setup.sh` `keyboards/` `.githooks/`) | 今回は取り込まない。参照する `dotfile-deployment`・`environment-assumptions` スキルは残す。ローカルで編集中のものを後日 |
| Transfer 側の既存ノイズ(`.claude/sessions` `.claude/log`、`notes/`・`bronze-source/` のメディア) | 今回は消さない |
| エージェントのレイアウト | PR #30 を取り込み Claude 専用に戻す(`.agents/`・`.codex/`・`AGENTS.md`・symlink を廃止)。コンフリクトは「#30 のレイアウト + main の最新本文」。PR #2 は矛盾するため close |

## 旧リポジトリにしか無かった内容の精査

blob ハッシュとパスの両方で突合した。

| 対象 | 判定 | 根拠 |
| --- | --- | --- |
| rc/semina の言語ノート 65 パス(`Latin .md` など旧名) | 取り込まない | 全件がここに改名済みで存在(`latin.md` など)。本文を行単位で突合し、欠けているのは Notion 書き出し由来のリンク行と画像参照のみで、文章の欠落は 0 行 |
| semina の `ai/messages`(Slack / Discord / Gmail 横断検索の MCP サーバー兼 CLI) | 既に移動済み | `.claude/lib/mcp-servers/messages/` に 16 ファイル(Python 14 / README.md / CLAUDE.md)がある。semina 側の 16 ファイル(Python 14 / README.md / main.md)と 1 対 1 で対応する。README.md / cli.py / config.py / server.py / test_messages.py の差分は `ai/` からの移動に伴うパス書き換えだけ。`main.md` は `CLAUDE.md` に改名された。ロジックは同一 |
| complete-works の `raw/tmp-old-repo`(1.2GB) | 取り込まない | 旧ツリーの複製 |
| complete-works の `notes/followups/` | 取り込まない | 台帳は GitHub Issue に置き換え済み(PR #32) |

## 旧リポジトリの最終状態


# 旧 pjt-build-complete-works の履歴接続(2026-10-10)

2026-10-05 の決定のうち「git 履歴は接続しない」をユーザー指示で改め、Archive 済みの `yunaimatsu/pjt-build-complete-works` の履歴(117 コミット、先端 f433d6f)をこのリポジトリの `main` にマージで接続した。追跡 Issue は #45。方針は「いかなる情報も失わず、同じ情報は同じファイルに統合する」。

## 突合の結果

このリポジトリの初回コミット 2f03ad0 は、旧 2c98996 のツリーの完全な部分集合だった(内容の差異 0、旧側にのみ 4,077 パス)。旧 `main` の全 blob をこのリポジトリの `HEAD` と突合し、ここに無い 245 件を次の 4 区分に分けた。

| 区分 | 件数 | 扱い |
| --- | --- | --- |
| 同じパスをこのリポジトリが後から編集したもの | 59 | このリポジトリの版を保つ(旧版はその祖先) |
| このリポジトリが意図して削除したもの | 18 | 戻さない(rc / semina 向けフック、followup 台帳、`migrations/`、`/integrate-branch`) |
| スナップショットに最初から無いもの | 163 | 下記のとおり |

スナップショットに無かった 163 件の内訳と扱い: dotfiles(`user/` `etc/` `setup.sh` `keyboards/` `.githooks/` `.gitconfig` `.gitmessage` `.gitignore-global` `.env.example` `media.toml`)と `raw/tmp-old-repo`、`notes/followups/` は 2026-10-05 の決定どおり取り込まない。bronze の記事原本 4 ソース(`stop-slop` `i-have-adhd` `note-masao` `complete-works-data-lake`、18 ファイル)は、ファイルを一切変えずに `raw/<source>/` から `bronze-source/<source>/` へ置いた(ユーザー決定)。このリポジトリの bronze 層は、2026-10-05 に言語音声を置いた `bronze-source/` に一本化し、`medallion-layers` と `files-and-repository` のスキル、書き換えを拒む `guard-write.py` `guard-bash.py`、`lint-notation.py` の除外、それらのテストと説明を `raw/` から `bronze-source/` に改めた。`raw/main.md` は `medallion-layers` スキルの bronze 節の言い換えなので重複させず、`bronze-source/CLAUDE.md` がスキルを指す。`.mcp.json` は `.claude/lib/CLAUDE.md` が登録先として参照しているのに無かったため取り込んだ。同ファイルは `messages` `repo` に加えて Google の Calendar MCP サーバー `google_calendar`(HTTPS)も登録しており、その項目も意図して残し、`.claude/lib/CLAUDE.md` に記載した。旧ルートの `README.md` は本節の次の「分割の理由と旧リポジトリの担当範囲」へ本文を移した。取り込まなかったものも、マージコミットの第 2 親から旧履歴として到達できる。

## 分割の理由と旧リポジトリの担当範囲(2026-09-26 の旧 README.md より)


分割時に記録されていた「分けた理由」は以下の3点で、統合によってリポジトリ境界としては解消したが、ツリー内の配置方針としては引き続き有効:

- 業務データを扱う作業(セキュアルームからの持ち出しデータの加工など)を、私的な設定やノートと同じ場所で扱わないため。
- 役割ごとに分け、名前で用途が分かるようにするため。

旧 README に記録されていた各リポジトリの担当範囲。統合後は同じ内容が1つのツリーに同居している。

- `semina` — 分割前の原型。分割後は `storage/`(写真・動画などの実体)だけが残っていた。
- `rc` — dotfiles・`setup.sh`・個人ノート。`semina` から git 履歴を残したまま移行したもの。
