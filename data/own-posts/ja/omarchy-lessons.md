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
