---
title: WezTerm
genre: linux
---

WezTermは、Rustで記述され、設定をすべてLuaで行う、GPUアクセラレーション対応のクロスプラットフォーム端末エミュレータ兼マルチプレクサである。静的な設定を用いる端末（Alacritty、foot）とは異なり、WezTermはイベントフック、実行時のオブジェクト操作、プラグインシステムを備えた完全なLua APIを公開している。そのため、単なるエミュレータというよりは、プログラム可能な端末プラットフォームに近い。静的な設定形式（YAML／TOML）とは異なり、Luaを用いることで、マシン間で移植可能な、完全にプログラム的かつ動的な設定が可能となる。

## 1 メタ／設定

### インストール

- Linux、macOS、Windows 10、FreeBSD、NetBSDで利用可能
- Arch Linux：`extra/wezterm`（安定版。上流より遅れる場合がある）または`aur/wezterm-git`（HEAD。最新のKitty／Neovimプロトコル対応のため推奨）
- 設定ファイル：`~/.config/wezterm/wezterm.lua`
- ファイル変更時にホットリロードされ、再起動は不要（`automatically_reload_config = true`）
- Wayland：`WAYLAND_DISPLAY`が設定されている場合はデフォルトで有効。`enable_wayland = false`で無効化できる。X11もフォールバックとして完全にサポートされている。

### 設定システム

- すべて**Lua**で記述する。チューリング完全であり、条件分岐、関数、ループ、モジュールをサポートする
- `wezterm.config_builder()`：検証付きの型付き設定構築
- `wezterm.GLOBAL`：設定の再読み込みをまたいで保持されるキー・バリューストア
- `wezterm.reload_configuration()`：プログラムから再読み込みを実行する
- `wezterm.add_to_config_reload_watch_list()`：追加のファイルの変更を監視する
- `wezterm.target_triple`、`wezterm.hostname()`によるプラットフォーム検出

### レンダリングバックエンド

- **WebGPU**（デフォルト）によるGPUアクセラレーション。OpenGL／EGLへのフォールバックあり
- `front_end`：レンダリングバックエンドを選択する（`WebGpu`、`OpenGL`、`Software`）
- `webgpu_preferred_adapter`：特定のGPUを選択する
- `webgpu_power_preference`：`HighPerformance`または`LowPower`
- `max_fps`：フレームレートの上限を設定する

### フォント設定

- `wezterm.font()`／`wezterm.font_with_fallback()`：フォントファミリーとフォールバックチェーンを指定する
- `font_size`、`line_height`、`cell_width`：メトリクスの上書き
- `font_rules`：属性ごと（太字、斜体、太字斜体）のフォントの上書き
- `harfbuzz_features`：OpenType機能の有効化・無効化（例：合字の場合は`calt=0`）
- `font_hinting`、`font_antialias`、`font_rasterizer`：描画品質
- `wezterm ls-fonts`：CLI。解決されたフォントとフォールバックチェーンを確認する

### 色と外観

- `color_scheme`：700以上の組み込みスキームから選択する
- `wezterm.color.get_builtin_schemes()`：全スキームをプログラムから列挙する
- `wezterm.color.load_base16_scheme()`／`load_terminal_sexy_scheme()`：外部形式を読み込む（`[terminal.sexy](http://terminal.sexy/)`）
- `colors`テーブル：パレットの個々の項目を上書きする
- `window_background_gradient`：線形または放射状のグラデーション背景
- `background`：画像、色、不透明度を重ねたレイヤー背景
- プラットフォーム固有のぼかし：`macos_window_background_blur`、`kde_window_background_blur`、`win32_system_backdrop`
- 動的テーマ：実行時にOSのダーク／ライトモードに応じてスキームを切り替える（`wezterm.gui.get_appearance()`）
- ウィンドウごとの設定上書き：ウィンドウごとに異なるテーマ

## 2 端末エミュレーション（中核）

### レンダリング

- トゥルーカラー（24ビット）対応
- HarfBuzzのフォントシェーピングによる合字
- カラー絵文字およびNerd Fontグリフの描画
- 下線、二重下線、斜体、太字、取り消し線
- Kittyグラフィックスプロトコル：インライン画像描画（`image.nvim`で使用）
- iTerm2画像プロトコルおよび組み込みの`imgcat`コマンド（`wezterm imgcat <file>`）
- Sixelグラフィックス（実験的）

### 入力

- Kittyキーボードプロトコル：従来曖昧であったキーの組み合わせ（例：`Ctrl-I`と`Tab`）を区別する。Neovim 0.10以降で必要（`enable_kitty_keyboard = true`）
- CJK入力のためのIMEサポート（`use_ime = true`）
- SGR形式のマウスレポート（vim、tmuxと互換）
- キーおよびマウスのバインディングを完全に再割り当て可能。リーダーキーに対応（tmuxの`Ctrl-B`に相当、`config.leader`）
- キーテーブル：モード式のキーバインディング層。`ActivateKeyTable`で有効化し、`PopKeyTable`で解除する（Vim風のモード）
- コマンドパレット：`ActivateCommandPalette`。利用可能なすべてのアクションをあいまい検索できる

### テキスト選択とクリップボード

- xterm形式のマウス選択、ブラケットペーストのサポート、`Shift-Insert`による貼り付け
- プライマリセレクションとクリップボードを個別に設定可能

## 3 操作（CRUD）

### 作成

- **ウィンドウ**：`wezterm.mux.spawn_window{}`（コマンド／cwdを任意で指定して生成）、`SpawnWindow`キーアクション、`SpawnCommandInNewWindow`
- **タブ**：`SpawnTab`（現在のドメインに新規タブを作成）、`SpawnCommandInNewTab`、`window:spawn_tab{}`（Lua。特定のmuxウィンドウ上で実行）
- **ペイン**：`SplitHorizontal`／`SplitVertical`、`SplitPane`（全オプション：サイズ、方向、コマンド、ドメイン）、`pane:split{}`（Lua）
- **ワークスペース**：`SwitchToWorkspace { name = "name", spawn = {...} }`、`wezterm.mux.spawn_window{ workspace = "name" }`
- **リモート接続**：`wezterm ssh <host>`（組み込みSSHクライアント、ネイティブタブ）、`ssh_domains`設定、`tls_servers`／`tls_clients`（TCP上の暗号化されたリモートmux）、`unix_domains`（Unixソケット上のローカルmux）、`wsl_domains`（WSL統合）、`wezterm serial`（シリアルポート、組み込み／Arduino）

### 読み取り

- **ペインの状態**：`pane:get_foreground_process_name()`、`pane:get_foreground_process_info()`、`pane:get_current_working_dir()`、`pane:get_dimensions()`、`pane:get_cursor_position()`、`pane:get_lines_as_text(n)`、`pane:get_logical_lines_as_text(n)`、`pane:get_lines_as_escapes(n)`、`pane:get_semantic_zones()`、`pane:get_user_vars()`、`pane:has_unseen_output()`、`pane:is_alt_screen_active()`
- **タブとウィンドウの状態**：`tab:panes_with_info()`、`window:active_pane()`、`window:active_tab()`、`window:active_workspace()`、`window:get_dimensions()`、`window:get_appearance()`（Dark／Light）、`wezterm.mux.get_workspace_names()`、`wezterm.mux.all_windows()`
- **プロセス情報**：`wezterm.procinfo.get_info_for_pid(pid)`、`wezterm.procinfo.current_working_dir_for_pid(pid)`、`wezterm.procinfo.executable_path_for_pid(pid)`
- **スクロールバックと選択**：検索可能なスクロールバック（`Ctrl-Shift-F`、正規表現／部分文字列）、コピーモード（Vim風のナビゲーション）、クイックセレクトモード（`Ctrl-Shift-Space`、パターンに一致するトークンをクリップボードへコピー）、`window:get_selection_text_for_pane(pane)`

### 更新

- **レイアウト**：`AdjustPaneSize`、`TogglePaneZoomState`、`RotatePanes`、`tab:rotate_clockwise()`／`tab:rotate_counter_clockwise()`、`size`を指定した`SplitPane`（正確な比率）
- **名前とメタデータ**：`SetTabTitle`／`tab:set_title()`、`SetWindowTitle`／`window:set_title()`、`SwitchToWorkspace { name }`（切り替えによる名前変更）、`wezterm.mux.rename_workspace()`、`pane:inject_output()`
- **ウィンドウごとの設定上書き**：`window:set_config_overrides{}`、`window:get_config_overrides()`、`window:effective_config()`。動的テーマ、ホストごとのフォントサイズ、ワークスペースごとのカラースキームに用いる
- **ステータスバー**：`window:set_left_status()`／`window:set_right_status()`、`wezterm.format{}`（スタイル付きテキストスパン）、`wezterm.nerdfonts`（グリフ名）。`update-status`／`update-right-status`イベントにより更新される

### 削除

- `CloseCurrentPane { confirm = false }`、`CloseCurrentTab { confirm = false }`、`QuitApplication`、`DetachDomain`（リモートmuxの切断）、`wezterm cli kill-pane --pane-id <id>`

## 4 ウィンドウとペインの階層

- **ワークスペース**：名前付きのセッショングループ（tmuxのセッションに相当）
- **ウィンドウ**：複数のOSウィンドウ（`Super-N`）
- **タブ**：ウィンドウ単位（`Super-T`、移動：`Super-Shift-[/]`、ジャンプ：`Super-[1-9]`）
- **ペイン**：タブ内の分割（水平／垂直）。サイズ変更、ズーム（タブ内での全画面表示の切り替え）、回転、新規タブ／ウィンドウへの移動、マウスに追従するフォーカス（任意）

## 5 補助的な操作

リソースのCRUDに明確に対応しない機能、すなわち入力、ナビゲーション、統合の各層にまたがる横断的な関心事である。

### 入力処理

- キーバインディング、キーテーブル、マウスバインディング、Kittyキーボードプロトコル、IME、コマンドパレット（前述）

### 画像とグラフィックス

- iTerm2画像プロトコル（`wezterm imgcat`）、Kittyグラフィックスプロトコル（`image.nvim`）、Sixel（実験的）

### シェル統合

- シェル（bash／zsh／fish用の統合スクリプト）が出力するOSCシーケンスにより、セマンティックゾーン（プロンプト／コマンド／出力の領域）のマーキングが可能になる
- `ScrollToPrompt`：スクロールバック内のシェルプロンプト間を移動する
- `pane:get_semantic_zones()`：注釈付きのゾーンにLuaからアクセスする
- `pane:get_user_vars()`：`OSC 1337 ; SetUserVar`で設定された変数を読み取る

### ハイパーリンク

- 設定可能な正規表現ルール（`hyperlink_rules`）により、端末出力から自動検出される。カスタムルールでパターンと遷移先URLのテンプレートを定義する
- `OpenLinkAtMouseCursor`：検出したリンクをデフォルトのブラウザで開く
- `open-uri`イベント：リンクを開く処理をLuaで捕捉して処理する

### 通知

- `window:toast_notification()`：LuaからOSのデスクトップ通知を出す
- `bell`イベント、`audible_bell`／`visual_bell`設定

### スクロールバックと検索

- スクロールバックバッファのサイズを設定可能（`scrollback_lines`）。マウスホイール、`Shift-PageUp/Down`で移動する
- 検索モード：`Ctrl-Shift-F`、正規表現またはプレーンテキスト
- コピーモード：Vim風のナビゲーション、ビジュアル／行／矩形選択、単語／セマンティックゾーン／プロンプト境界単位での移動
- クイックセレクトモード：`Ctrl-Shift-Space`。画面上の内容（URL、ハッシュ、パス、カスタム正規表現）をパターンマッチし、マウスを使わずにクリップボードへヤンクする。**標準出力のヤンク**に直接対応する

## 6 リモート接続

- **SSH**：ネイティブタブに対応した組み込みSSHクライアント（`wezterm ssh`）。`~/.ssh/config`を読み込み、`wezterm.enumerate_ssh_hosts()`でホストを列挙する。SSHマルチプレクサドメインにより、SSH経由でリモートmuxにアタッチする
- **マルチプレクサ（MUX）ドメイン**：ローカル（Unixドメインソケット）、リモートSSHトンネル、TCP/IP上のリモートTLS（`tls_clients`／`tls_servers`）。ドメインのアタッチ／デタッチをプログラムから行える
- **その他の接続**：WSLドメイン（Windows Subsystem for Linux）、組み込み／Arduino開発用のシリアルポート（`wezterm serial`）

## 7 Lua APIとスクリプティング

### イベントシステム

WezTermは名前付きイベントを発火し、Luaのコールバックは`wezterm.on(event, fn)`によってそれを購読する。

| イベント | 発火条件 |
| --- | --- |
| `gui-startup` | GUIの初回起動時 |
| `mux-startup` | muxサーバーの起動時 |
| `window-focus-changed` | ウィンドウがフォーカスを得たとき、または失ったとき |
| `window-resized` | ウィンドウの寸法が変化したとき |
| `window-config-reloaded` | 設定ファイルが再読み込みされたとき |
| `update-status`／`update-right-status` | 定期的。ステータスバーを更新する |
| `format-tab-title` | カスタムのタブタイトルを描画する |
| `format-window-title` | カスタムのウィンドウタイトルバーのタイトルを描画する |
| `open-uri` | ハイパーリンクを開く処理を捕捉する |
| `bell` | 端末のベルが鳴ったとき |
| `user-var-changed` | OSCユーザー変数が更新されたとき |
| `augment-command-palette` | コマンドパレットにカスタム項目を追加する |

### 実行時オブジェクト

- `Window`：設定の上書き、ステータス、寸法、クリップボードの取得・設定
- `Tab`：有効化、名前変更、ズーム、ペインの回転
- `Pane`：テキストの読み取り、プロセス情報やCWDの取得、出力の注入、テキストの送信
- `MuxDomain`：リモートドメインのアタッチ／デタッチ
- `wezterm.mux`：ワークスペースの一覧表示・切り替え、ウィンドウのプログラムによる生成

### ユーティリティモジュール

- `wezterm.time`：`now()`、`call_after(ms, fn)`、`parse()`、`sun_times()`（日の出／日の入り）
- `wezterm.color`：色の計算。`darken()`、`lighten()`、`complement()`、`gradient()`、`extract_colors_from_image()`
- `wezterm.serde`：JSON、TOML、YAMLのエンコード／デコード
- `wezterm.url`：URLの解析と操作
- `wezterm.procinfo`：PIDにより実行中のプロセスを調べる
- `wezterm.gui`：GPU、画面、GUIウィンドウを列挙し、OSの外観（ライト／ダークモード）を取得する
- `wezterm.run_child_process{}`：設定からシェルコマンドを実行する
- `wezterm.background_child_process{}`：完了を待たずに実行するサブプロセス
- `wezterm.emit(event, ...)`：カスタムイベントをプログラムから発火する
- `wezterm.battery_info()`：バッテリーの状態を読み取る（ステータスバーに有用）
- `wezterm.hostname()`：現在のマシンのホスト名（ホストごとの設定に有用）

### プラグインシステム

- `wezterm.plugin.require('https://github.com/...')`でインストールする
- `wezterm.plugin.update_all()`で自動更新する

## 8 外観とテーマ

- **タブバー**：位置は上部／下部、fancyまたはretroスタイル、Luaで描画する完全にカスタマイズされた内容（アイコン、色、プロセス名、CWD）、ライブ更新される左右のステータス領域
- **ウィンドウ**：装飾（タイトルバー、枠線、統合ボタン）、パディング、カーソルのスタイル／点滅速度、スクロールバー

## 9 CLIインターフェース（`wezterm cli`）

任意のシェルやスクリプトから、実行中のWezTermインスタンスを外部からスクリプトで操作・制御する。

- **ペインの制御**：`split-pane`、`activate-pane`、`activate-pane-direction`、`adjust-pane-size`、`zoom-pane`、`kill-pane`、`move-pane-to-new-tab`
- **タブとウィンドウの制御**：`activate-tab`、`spawn`（コマンドを指定して新規タブ／ペインを開く）、`set-tab-title`、`set-window-title`、`rename-workspace`
- **データへのアクセス**：`get-text --pane-id <id>`（ペインの表示内容をダンプする。パイプ可能で、標準出力のヤンクに有用）、`send-text --pane-id <id>`（テキストを注入する）、`list`（ウィンドウ／タブ／ペインをIDとともに列挙する）、`list-clients`（接続中のmuxクライアント）

## 10 Neovimとの統合

- **プロトコル対応**：Kittyキーボードプロトコル->Neovim 0.10以降でのキーの区別、Kittyグラフィックスプロトコル->`image.nvim`によるインライン描画、トゥルーカラー->カラースキームの正確な描画、undercurl対応->LSP診断のスタイル表示
- **ペイン間の移動**：`smart-splits.nvim`（Neovimの分割ウィンドウとWezTermのペインをまたいでシームレスに`Ctrl-h/j/k/l`で移動）、`wezterm-config.nvim`（Neovim内からWezTermの設定を操作する）
- **標準出力のヤンクのワークフロー**：
  - 方法A：クイックセレクト（`Ctrl-Shift-Space`）。画面上の任意のトークンをパターンマッチしてクリップボードへコピーする。Neovimは不要
  - 方法B：コピーモード。Vimのモーションでスクロールバック内を移動し、ビジュアル選択を行い、システムクリップボードへヤンクする
  - 方法C：`wezterm cli get-text --pane-id <id>`。任意のペインの内容を標準出力へダンプする。完全にスクリプト化可能

## 11 プラグインエコシステム（コミュニティ）

コミュニティプラグインは、`wezterm.plugin.require(url)`でインストールするLuaモジュールである。

- **セッション管理**：`resurrect.wezterm`（再起動をまたいでウィンドウ、タブ、ペインを保存・復元する）、`abidibo/wezterm-sessions`、`srackham/tabsets.wezterm`（名前付きタブセット）
- **ワークスペースの切り替え**：`smart_workspace_switcher.wezterm`（あいまい検索とzoxide）、`mikkasendke/sessionizer.wezterm`（tmux-sessionizerと同様に、Gitリポジトリをワークスペースとして開く）、`workspace-picker.wezterm`、`wsinit.wezterm`（構造化されたワークスペースの初期化）
- **UIの拡張**：`tabline.wez`（レトロなタブバー、lualine.nvim風の設定）、`bar.wezterm`、`wezterm-cmdpicker`（コマンドパレットのあいまい検索ピッカー）
- **キーバインディングとペインのユーティリティ**：`modal.wezterm`（Vim風のモード式キーバインディング）、`wez-pain-control`（tmux-pain-control風）、`pivot_panes.wezterm`（ペインの向きの切り替え）、`stack.wez`（スタック型ペインモード）、`quick_domains.wezterm`（SSHドメインの高速な検索・アタッチ）
- **AI統合**：`ai-helper.wezterm`（LM Studio／Geminiを介して自然言語をCLIコマンドへ変換する）、`wezterm-quota-limit`（Claude APIの使用量をステータスバーに表示する）、`wezterm-agent-deck`（AIコーディングエージェントを監視し、状態をタブに表示する）

## プラットフォームに関する注記（Arch Linux）

- `extra`リポジトリで利用可能：`pacman -S wezterm`（上流より遅れる場合がある）
- AUR：`wezterm-git`。`HEAD`を追跡する。最新のKittyキーボード／Neovimプロトコル対応のため推奨
- 設定ファイルのパス：`~/.config/wezterm/wezterm.lua`

## 有用なリソース

- [公式ドキュメント](https://wezterm.org/)
- [機能一覧](https://wezterm.org/features.html)
- [Lua設定の完全なリファレンス](https://wezterm.org/config/lua/general.html)
- [カラースキームブラウザ](https://wezterm.org/colorschemes/index.html)
- [Awesome WezTerm（プラグイン登録簿）](https://github.com/michaelbrusegard/awesome-wezterm)
- ソースリポジトリ：https://github.com/wezterm/wezterm
- Arch Linux：`extra/wezterm`・AUR：`wezterm-git`
