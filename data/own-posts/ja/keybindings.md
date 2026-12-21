---
title: キーバインド一覧
genre: linux
---

生成日時: 2026-10-03 23:13

`.claude/skills/document-keybindings/scripts/extract-keybindings.py` が各設定ファイルから決定的に抽出した結果。設定ファイルを変更したら、このスクリプトを再実行して更新する(手動で編集しない)。

## Hyprland (ウィンドウマネージャ)

出典: `user/hypr/hyprland.lua`

| キー | 動作 |
| --- | --- |
| SUPER + 1 | Screenshot area |
| SUPER + 2 | Screenshot full screen |
| SUPER + 3 | Record area |
| SUPER + 4 | Record full screen |
| SUPER + 5 | Stop recording |
| SUPER + f | Brightness up |
| SUPER + b | Brightness down |
| SUPER + n | Volume down |
| SUPER + p | Volume up |
| SUPER + SHIFT + h | Move window left |
| SUPER + SHIFT + j | Move window down |
| SUPER + SHIFT + k | Move window up |
| SUPER + SHIFT + l | Move window right |
| SUPER + h | Focus left |
| SUPER + j | Focus down |
| SUPER + k | Focus up |
| SUPER + l | Focus right |
| SUPER + , | Toggle qutebrowser overlay |
| SUPER + SHIFT + ; | Browser (qutebrowser) |
| SUPER + Enter | Terminal |
| SUPER + m | Full screen |
| SUPER + q | Close window |

## foot (ターミナル)

出典: `user/hypr/foot.ini`

| キー | 動作 |
| --- | --- |
| Control+Shift+k | スクロールバックを1行上へ |
| Control+Shift+j | スクロールバックを1行下へ |
| Control+Shift+Page_Up | スクロールバックを1ページ上へ |
| Control+Shift+Page_Down | スクロールバックを1ページ下へ |

## qutebrowser (ブラウザ、Meta = Superキー)

出典: `user/browsers/qutebrowser.py`

| キー | コマンド | モード |
| --- | --- | --- |
| <alt-d> | download-clear | normal |
| <Ctrl-b> | config-cycle tabs.show always never | normal |
| <Ctrl-g> | mode-leave | passthrough |
| <Meta-j> | tab-next | normal |
| <Meta-k> | tab-prev | normal |
| <Meta-c> | fake-key <Ctrl-c> | normal / insert / caret |
| <Meta-v> | fake-key <Ctrl-v> | normal / insert / caret |
| j | scroll down | normal |
| k | scroll up | normal |
| h | scroll left | normal |
| l | scroll right | normal |

## Neovim (エディタ、<D-x> = Superキー)

出典: `user/nvim/init.lua`

| モード | キー | 動作 |
| --- | --- | --- |
| ノーマル | <D-\\> | Toggle terminal |
| ターミナル | <Esc> | `<C-\><C-n>` |
| ノーマル | <D-h> | `<C-w>h` |
| ノーマル | <D-j> | `<C-w>j` |
| ノーマル | <D-k> | `<C-w>k` |
| ノーマル | <D-l> | `<C-w>l` |
| ターミナル | <D-h> | `<C-\><C-n><C-w>h` |
| ターミナル | <D-j> | `<C-\><C-n><C-w>j` |
| ターミナル | <D-k> | `<C-\><C-n><C-w>k` |
| ターミナル | <D-l> | `<C-\><C-n><C-w>l` |
| ノーマル | <S-h> | `:BufferLineCyclePrev<CR>` |
| ノーマル | <S-l> | `:BufferLineCycleNext<CR>` |
