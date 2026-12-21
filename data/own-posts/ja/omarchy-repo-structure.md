---
title: omarchyリポジトリのトップレベル構造
genre: linux
---

対象: https://github.com/basecamp/omarchy
基準コミット: `93e8cd56b19df756a6435b0c0e8ed5073d192c36` (2026-09-24 22:47:46 +0200, `--depth 1` clone)
バージョン: `4.0.0.alpha` (`version` ファイル)

omarchy は DHH による Arch Linux + Hyprland のディストリビューションで、このリポジトリから `omarchy` と `omarchy-settings` の2つの Arch パッケージがビルドされる(PKGBUILD は別リポジトリ `omarchy-pkgs`)。

## トップレベル一覧(注釈付き)

- `agents/` — コントリビュータ向けの作業手順書(`skills/*.md`: command-metadata, install-scripts, migrations, shell-dev, acceptance-tests, visual-verification, icon-font)
- `applications/` — `.desktop` ランチャー16個とアイコン(Web アプリ、TUI ラッパー、foot, imv, mpv)
- `bin/` — `omarchy-<group>-<name>` 形式の実行ファイル459個と、それらをまとめるルーター `omarchy`
- `config/` — `~/.config/` に種まきされるユーザー設定の既定値(hypr, foot, alacritty, kitty, ghostty, tmux, git, btop, starship, `omarchy/shell.json`, フックの `.sample` 等)
- `default/` — ユーザーが編集しない、パッケージ所有の既定値(Hyprland Lua の本体、bash の rc 一式、テーマテンプレート `themed/*.tpl`, systemd ユニット、libalpm フック、fontconfig, メニュー定義、エージェント skill)
- `docs/` — コードベースの参照文書(file-layout, cli-router, update-process, theming, testing, notifications, menu, omarchy-shell, audio-tuning)
- `etc/` — `/etc` に置くドロップイン(sysctl, systemd, sudoers.d, NetworkManager, sddm, mkinitcpio.conf.d, limine 等)
- `install/` — ISO 最終化時と初回ログイン時に一度だけ source される設定手順(config, hardware, login, post-install, user, provisioning)とパッケージ一覧
- `manual/` — エンドユーザー向けマニュアル51章と画像
- `migrations/` — 既存インストールを直す一回限りのスクリプト124本(`<unix時刻>.sh`)
- `plans/` — 設計提案書(backup, dots, remote, server)
- `shell/` — Quickshell(QML)で書かれたデスクトップシェル一式(バー、通知、メニュー、OSD、ロック、プラグイン機構)
- `test/` — CLI テスト、`shell.d/` の単体テスト、`acceptance.d/` の VM 内受け入れテスト
- `themes/` — 同梱テーマ22種(`colors.toml`, 背景画像、プレビュー、任意の上書きファイル)
- `.github/` — Issue テンプレートと SECURITY.md(CI ワークフローは無い)
- ファイル12個: `.editorconfig` `.gitignore` `.luarc.json` `AGENTS.md` `CLAUDE.md` `LICENSE` `README.md` `icon.png` `icon.txt` `logo.svg` `logo.txt` `version`

`git ls-tree HEAD` の内訳は `tree` 15件、`blob` 12件で、`commit`(Git submodule)は0件。

## トップレベル全体のMECE構造

分類軸: 各エントリが、インストール済みシステムのライフサイクルのどの段階で効くか。omarchy は「パッケージが配る不変の資産」と「ユーザーの手元で変わる状態」を明確に分けており、その境界が構造の背骨になっている。段階は、常時実行される資産 -> 既定値として配られる設定 -> 一度だけ実行される状態遷移 -> 文書 -> 開発支援 -> プロジェクト管理、の6つ。

| 区分 | ディレクトリ | ファイル |
| --- | --- | --- |
| 常時実行される資産 | `bin/` `shell/` `themes/` | `version` |
| 既定値として配られる設定 | `config/` `default/` `etc/` `applications/` | `icon.png` `icon.txt` `logo.svg` `logo.txt` |
| 一度だけ実行される状態遷移 | `install/` `migrations/` | なし |
| 文書 | `manual/` `docs/` `plans/` | なし |
| 開発支援 | `agents/` `test/` `.github/` | `AGENTS.md` `CLAUDE.md` `.editorconfig` `.luarc.json` `.gitignore` |
| プロジェクト管理 | なし | `README.md` `LICENSE` |

## 常時実行される資産

`bin/` `shell/` `themes/` `version`

`omarchy` パッケージとして `/usr/share/omarchy/` と `/usr/bin/` に入り、デスクトップが動いている間ずっと呼ばれるもの。`bin/` の全コマンドはファイル名がそのままルートになり、ヘッダーの `# omarchy:summary=` 等のメタデータコメントからヘルプが生成される。`shell/` は単一の Quickshell プロセスで、全機能がマニフェスト付きプラグインとして載る。`themes/` はテーマの色定義で、`bin/omarchy-theme-set` が `default/themed/*.tpl` と合わせて `~/.local/state/omarchy/current/theme/` に展開する。`version` は `/usr/share/omarchy/version` に入る。

## 既定値として配られる設定

`config/` `default/` `etc/` `applications/` と `icon.*` `logo.*`

`omarchy-settings` パッケージとして配られ、ユーザーアカウント作成前に揃っている必要があるもの。

- `config/` は `/etc/skel/.config/` 経由で新規ユーザーに一度だけ複製され、その後はユーザーの所有物になる。中身は「Omarchy の既定値を `require` した後にユーザーの上書きを読む」薄いファイルで、例えば `config/hypr/hyprland.lua` は `require("default.hypr.omarchy")` の後に `hypr.bindings` 等を読む。
- `default/` はパッケージ所有で、ユーザーは編集しない。更新時に置き換わり、ユーザーの上書きは `config/` 側に残るので衝突しない。
- `etc/` は `/etc` のドロップイン。上流パッケージが所有するファイル(`nsswitch.conf`, `faillock.conf`)は直接置けないため、`/usr/share/omarchy/etc-overrides/` に置いて post_install でコピーする。
- `applications/` と `icon.*` `logo.*` はランチャーとブランディング。

## 一度だけ実行される状態遷移

`install/` `migrations/`

どちらも shebang を持たない sourced スクリプトで、実行の記録を残して二度目は走らない。

- `install/` は新規インストールの初期化。ISO の chroot 内で root 側(`config/all.sh`, `hardware/all.sh`)、ユーザー側(`user/all.sh`)、初回グラフィカルログイン時(`user/first-run/`)に分かれる。完了は `~/.local/state/omarchy/done/<name>` で記録。
- `migrations/` は既存インストールの修復。`omarchy update` がパッケージ更新後に `omarchy-migrate` を呼び、未実行のものを `bash -euo pipefail` で順に走らせ、`~/.local/state/omarchy/migrations/<name>` に印を付ける。

## 文書

`manual/` `docs/` `plans/`

読み手と種類で3つに分かれ、互いに内容を重複させない方針が `AGENTS.md` に明記されている。

- `manual/` はエンドユーザー向け。コードベースの内部には触れない。
- `docs/` はコードベースの形(ファイル配置、更新パイプライン、テーマ機構)の参照。
- `plans/` は未実装機能の設計提案。

## 開発支援

`agents/` `test/` `.github/` と `AGENTS.md` `CLAUDE.md` `.editorconfig` `.luarc.json` `.gitignore`

パッケージには入らず、リポジトリ上で作業する人とエージェントのためだけにあるもの。`AGENTS.md` がスタイルと規約の正本で、`CLAUDE.md` は `@AGENTS.md` の1行だけ。作業種別ごとの手順は `agents/skills/` に分けて置く。`test/all` は `test/cli` と `test/shell` を走らせ、どちらかが失敗しても残りを走らせる。`.luarc.json` は Hyprland Lua の型スタブを lua-language-server に教える。

## プロジェクト管理

`README.md` `LICENSE`

`README.md` はマニュアル章への索引のみ。`LICENSE` は MIT。

## 主要な兄弟間の境界線

- `config/` vs `default/`: `config/` はユーザーの所有物になる種で、一度複製された後は更新で上書きされない。`default/` はパッケージの所有物で、更新のたびに置き換わる。ユーザーの上書きが更新で消えない理由はこの分割にある。
- `default/` vs `etc/`: `default/` は `/usr/share` と `/usr/lib` に入るベンダー既定値、`etc/` は `/etc` に入る管理者領域のドロップイン。
- `install/` vs `migrations/`: `install/` は新規インストールで一度、`migrations/` は既存インストールで一度。新規インストールでは全マイグレーションが実行済みとして印を付けられるので、両者が二重に走ることはない。
- `docs/` vs `agents/`: `docs/` は「どういう形か」の参照、`agents/` は「X をするときはこうする」の手順。手順書は深い説明を `docs/` に委ねる。
- `docs/` vs `manual/`: 読み手がコントリビュータかエンドユーザーか。
