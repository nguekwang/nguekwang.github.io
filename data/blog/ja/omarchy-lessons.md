---
title: omarchyから取り入れたもの
genre: linux
---

対象: https://github.com/basecamp/omarchy (基準コミット `93e8cd5`, 2026-09-24)。構造は `omarchy-repo-structure.md` を参照。

omarchy は全ファイル(約1,860)を読み、このリポジトリに移せる仕組みを「採用」「保留」「不採用」に分けた。判断の軸は一つで、このリポジトリの前提(POSIX sh の `setup.sh` がシンボリックリンクで配布する個人用 dotfiles、Hyprland + Waybar + mako + foot + zsh + Neovim)のまま効くかどうか。omarchy はパッケージ配布のディストリビューションなので、パッケージや Quickshell を前提にした仕組みはそのままでは移らない。

## 結論

omarchy の最大の教訓は「望ましい状態」と「一度だけの状態遷移」を分けること。`setup.sh` は前者だけを表現していたため、過去の版が残したもの(旧名のリンク等)を消す手段が `setup_nvim` 内の場当たりな分岐しかなかった。これを `migrations/` として切り出した。あわせて、配布経路の健全性を機械的に確かめる `test/` を追加した。

## 採用したもの

| 仕組み | omarchy の出典 | このリポジトリでの形 |
| --- | --- | --- |
| マイグレーション | `bin/omarchy-migrate`, `migrations/`, `agents/skills/migrations.md` | `setup_migrate` が `migrations/<epoch>.sh` を `sh -eu` で一度ずつ実行し、`${XDG_STATE_HOME:-~/.local/state}/rc/migrations/` に印を残す。失敗したら以降を止める。契約は `migrations/CLAUDE.md` |
| 上書き前の退避 | `bin/omarchy-refresh-config` | `link_userconfig` がリンク先に通常ファイルがあれば `<file>.bak.<epoch>` に退避する。内容が同一なら退避しない |
| テストの形 | `test/all`, `test/shell.d/base-test.sh`, `docs/testing.md` | `test/all` が `*-test.sh` を全部走らせ、失敗を最後に列挙。`ok -` / `not ok -` 行、ファイル内は最初の失敗で終了 |
| 配線の lint | `bin/omarchy commands --check`, `test/cli` | `test/deployment-test.sh` が、全 dotfile が `setup.sh` から配布されているか、リンク元が存在するかを確かめる |
| ssh keepalive | `install/config/ssh-keepalive.sh` | `etc/ssh-keepalive.conf` を `/etc/ssh/ssh_config.d/20-keepalive.conf` に配布 |
| inotify 上限 | `etc/sysctl.d/90-omarchy-file-watchers.conf` | `etc/sysctld-file-watchers.conf` を `/etc/sysctl.d/90-file-watchers.conf` に配布 |
| セッション環境の引き渡し | `default/hypr/autostart.lua` | `hyprland.lua` の起動時に `systemctl --user import-environment` と `dbus-update-activation-environment` を最初に実行 |
| Wayland 優先の環境変数 | `default/hypr/envs.lua` | `GDK_BACKEND` `QT_QPA_PLATFORM` `ELECTRON_OZONE_PLATFORM_HINT` 等を `hyprland.lua` に追加 |
| キーバインドの説明と修飾 | `default/hypr/bindings/*.lua`, `default/hypr/helpers.lua` | 全バインドに `description`、音量と輝度に `repeating` と `locked` |
| DPMS 復帰とカーソル | `default/hypr/input.lua`, `looknfeel.lua` | `key_press_enables_dpms` `mouse_move_enables_dpms` `cursor.hide_on_key_press` `xwayland.force_zero_scaling` |
| git の表示設定 | `config/git/config` | `diff.algorithm=histogram` `colorMoved` `mnemonicPrefix` `branch.sort` `tag.sort` `column.ui` `commit.verbose`。`pull.rebase=true` はこのリポジトリの merge-only 方針と衝突するので取らない |
| foot のスクロールバック | `config/foot/foot.ini` | `[scrollback] lines=10000` |
| PATH の重複防止 | `default/bash/env-bootstrap` | zshrc に `p()` を追加し、`rr` で再読込しても PATH が伸びないようにした |

## 保留したもの

採用すれば効くが、このリポジトリに土台がまだ無いもの。土台ができたら入れる。

- テーマ機構(`bin/omarchy-theme-set`, `default/themed/*.tpl`, `themes/*/colors.toml`): 1つの `colors.toml` から foot, mako, Waybar CSS, Hyprland の枠色, Neovim を生成する。現状は foot.ini, mako, waybar-style.css, init.lua に同じ黒基調の色が手書きで重複しているので、効果は大きい。ただしテンプレート展開器を POSIX sh で書く必要がある。
- 状態フラグとトグル(`bin/omarchy-toggle`, `omarchy-toggle-enabled`, `default/hypr/toggles.lua`): 真偽値を `~/.local/state/rc/toggles/<name>` の存在で表し、Waybar や Hyprland から同じ印を読む。トグルしたい機能がまだ無い。
- フックディレクトリ(`bin/omarchy-hook`, `config/omarchy/hooks/*.sample`): `setup.sh` 後や更新後に端末固有の処理を差し込む口。端末固有の処理がまだ無い。
- コマンドルーター(`bin/omarchy`): `rc <group> <cmd>` とヘッダーコメントからのヘルプ生成。スクリプトが数本の現状では、ルーターの方が大きくなる。
- 通知の直接送信(`bin/omarchy-notification-send`): `busctl` で `Notify` を直接呼び、クリック時のコマンドを argv として渡す。mako でも使えるが、今の呼び出し元はスクリーンショットの `notify-send` だけ。
- Hyprland 設定の分割(`config/hypr/hyprland.lua` と `default/hypr/`): 既定値とユーザー上書きを別ファイルにする。単一ユーザー・単一リポジトリでは分ける相手がいない。複数端末で差分が出たら `monitors.lua` だけ端末ローカルに分ける。
- fcitx5 の systemd ユーザーサービス化(`default/systemd/user/omarchy-fcitx5.service`): `Restart=always` で落ちても戻る。現状の `fcitx5 -d` で困っていない。
- `systemd-oomd`(`etc/systemd/oomd.conf.d/`, `default/systemd/user/app.slice.d/10-oomd.conf`): アプリだけを kill 候補にしてセッションを守る。uwsm でアプリを `app.slice` に入れる前提があり、このリポジトリは uwsm を使っていない。
- ssh の自動再接続ラッパー(`default/bash/fns/ssh-reconnect`): bash 用で、zsh への移植が要る。

## 採用しなかったもの

- Quickshell シェル一式(`shell/`): このリポジトリは Waybar と mako を使う。取り入れたのは設計(サービスとウィジェットの分離、1つの CLI 入口)の知見のみ。
- パッケージ化と pacman ガード(`default/libalpm/hooks/00-omarchy-update-guard.hook`): このリポジトリはパッケージを配らない。
- ISO と初回プロビジョニング(`install/provisioning/`): インストーラーを持たない。
- ハードウェア別の修正(`install/hardware/`): 対象機種を持たない。
- mise 経由の AI CLI 群(`install/user/mise.sh`): `setup_node` と `setup_python` が bun と uv で同じ役割を持つ。

## 読んだ範囲

| ディレクトリ | 読み方 |
| --- | --- |
| `bin/` `migrations/` `manual/` `themes/` `shell/` `test/` | サブエージェントが全ファイルを開き、要点と移せる仕組みを報告 |
| `install/` `config/` `default/` `etc/` `docs/` `agents/` `plans/` `.github/` `applications/` とトップレベルのファイル | 本文を直接読んだ(画像とフォントを除く) |

## omarchyリポジトリのトップレベル構造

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
