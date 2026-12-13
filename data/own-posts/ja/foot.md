---
title: terminal
---

📋 FOOT.ini 設定ガイド（MECE・階層構造）

---

1️⃣ 基本動作設定 [main]

1.1 シェル・実行環境

- shell (文字列): 起動するシェル
  - デフォルト: $SHELL または /etc/passwd のユーザーデフォルト
  - 例: /bin/bash --norc

- login-shell (真偽値): ログインシェルとして起動
  - 値: yes, no (デフォルト)

- term (文字列): TERM環境変数
  - デフォルト: foot

- utmp-helper (パス): utmpログヘルパー
  - デフォルト: /usr/lib/utempter/utempter
  - 値: パス or none (無効化)

- workers (整数): レンダリングスレッド数
  - デフォルト: 論理CPU数
  - 値: 0 (無効), 1以上


1.2 フォント設定

- font (フォント指定): メインフォント
  - 形式: フォント名[:オプション:...]
  - 例: Dina:weight=bold:slant=italic
  - 例: Courier New:size=12
  - 例: Iosevka:fontfeatures=cv01=1
  - デフォルト: monospace:size=8

- font-bold, font-italic, font-bold-italic (フォント指定): 太字/斜体フォント
  - デフォルト: 未設定（fontの派生を使用）

- font-size-adjustment (数値): フォントサイズ調整単位
  - 形式: 0.5 (ポイント), 10px (ピクセル), 7.5% (パーセント)
  - デフォルト: 0.5

- line-height (数値): 行高さ上書き
  - 形式: 12 (ポイント), 12px (ピクセル)
  - デフォルト: 未設定（フォントメトリクスを使用）

- letter-spacing (数値): 文字間隔
  - 形式: 2 (ポイント), 2px (ピクセル)
  - デフォルト: 0

- horizontal-letter-offset, vertical-letter-offset (数値): グリフオフセット
  - 形式: 2 (ポイント), 2px (ピクセル)
  - デフォルト: 0

- underline-offset (数値): 下線オフセット
  - 形式: 2 (ポイント), 2px (ピクセル)
  - デフォルト: 未設定

- underline-thickness (数値): 下線太さ
  - デフォルト: 未設定

- strikeout-thickness (数値): 取り消し線太さ
  - デフォルト: 未設定

- box-drawings-uses-font-glyphs (真偽値): 罫線文字をフォントで描画
  - 値: yes, no (デフォルト)

- dpi-aware (真偽値): DPI認識
  - 値: yes, no (デフォルト)

- gamma-correct-blending (真偽値): ガンマ補正ブレンディング
  - 値: yes, no (デフォルト)


1.3 ウィンドウ設定

- initial-window-size-pixels (寸法): 初期ウィンドウサイズ（ピクセル）
  - 形式: WIDTHxHEIGHT
  - デフォルト: 700x500
  - 排他: initial-window-size-chars

- initial-window-size-chars (寸法): 初期ウィンドウサイズ（文字数）
  - 形式: WIDTHxHEIGHT
  - デフォルト: 未設定
  - 排他: initial-window-size-pixels

- initial-window-mode (列挙): 初期ウィンドウモード
  - 値: windowed (デフォルト), maximized, fullscreen

- title (文字列): 初期タイトル
  - デフォルト: foot

- locked-title (真偽値): タイトル変更を禁止
  - 値: yes, no (デフォルト)

- app-id (文字列): Waylandアプリ識別子
  - デフォルト: foot (通常) / footclient (サーバー)

- pad (パディング): ボーダーとグリフ間のパディング
  - 形式: XxY [center | center-when-fullscreen | center-when-maximized-and-fullscreen]
  - デフォルト: 0x0 center-when-maximized-and-fullscreen

- resize-delay-ms (整数): リサイズ遅延（ミリ秒）
  - デフォルト: 100
  - 値: 0 (無効), 1以上

- resize-by-cells (真偽値): セルサイズの倍数でリサイズ
  - 値: yes (デフォルト), no

- resize-keep-grid (真偽値): フォント変更時にグリッド保持
  - 値: yes (デフォルト), no


1.4 テキスト・選択設定

- bold-text-in-bright (準真偽値): 太字を明るい色で表示
  - 値: yes, no (デフォルト), palette-based

- word-delimiters (文字列): 単語区切り文字
  - デフォルト: ,│|:"'()[]{}<>`

- selection-target (列挙): 選択テキストコピー先
  - 値: none, primary (デフォルト), clipboard, both

- uppercase-regex-insert (真偽値): 大文字ヒントで挿入
  - 値: yes (デフォルト), no


1.5 色テーマ設定

- initial-color-theme (整数): 初期色テーマ
  - 値: 1 (デフォルト, colors), 2 (colors2)


1.6 その他

- include (パス): 設定ファイルをインポート
  - 形式: 絶対パス or ~/始まり
  - デフォルト: 未設定


---

2️⃣ 環境変数設定 [environment]

- 形式: 名前=値
- 例: MY_VAR=value
- 注意: TERMは main.term で設定


---

3️⃣ セキュリティ設定 [security]

- osc52 (列挙): OSC-52クリップボードアクセス
  - 値: disabled, copy-enabled, paste-enabled, enabled (デフォルト)


---

4️⃣ ベル設定 [bell]

- system (真偽値): システムベル
  - 値: yes (デフォルト), no

- urgent (真偽値): 緊急フラグ（フォーカス外のみ）
  - 値: yes, no (デフォルト)

- notify (真偽値): デスクトップ通知
  - 値: yes, no (デフォルト)

- visual (真偽値): ビジュアルベル（画面フラッシュ）
  - 値: yes, no (デフォルト)

- command (文字列): BEL時実行コマンド
  - デフォルト: 未設定

- command-focused (真偽値): フォーカス時もコマンド実行
  - 値: yes, no (デフォルト)


---

5️⃣ デスクトップ通知設定 [desktop-notifications]

- command (文字列): 通知コマンド
  - テンプレート変数:
    ${title}, ${body}, ${app-id}, ${window-title}, ${icon},
    ${category}, ${urgency}, ${expire-time}, ${replace-id},
    ${muted}, ${sound-name}, ${action-argument}
  - デフォルト: notify-send --wait --app-name ${app-id} ...

- command-action-argument (文字列): アクション引数テンプレート
  - テンプレート変数: ${action-name}, ${action-label}
  - デフォルト: --action ${action-name}=${action-label}

- close (文字列): 通知クローズコマンド
  - テンプレート変数: ${id}
  - デフォルト: 未設定（SIGINTで閉じる）

- inhibit-when-focused (真偽値): フォーカス時通知抑制
  - 値: yes (デフォルト), no


---

6️⃣ スクロールバック設定 [scrollback]

- lines (整数): スクロールバック行数
  - デフォルト: 1000

- multiplier (小数): マウススクロール倍率
  - デフォルト: 3.0

- indicator-position (列挙): インジケータ位置
  - 値: none, fixed, relative (デフォルト)

- indicator-format (文字列): インジケータ表示形式
  - 値: percentage, line, カスタム文字列
  - デフォルト: 空文字列


---

7️⃣ URL設定 [url]

- launch (文字列): URL起動コマンド
  - テンプレート変数: ${url}
  - デフォルト: xdg-open ${url}

- label-letters (文字列): ジャンプラベル文字
  - デフォルト: sadfjklewcmpgh

- osc8-underline (列挙): OSC-8 URL下線
  - 値: url-mode (デフォルト), always

- regex (正規表現): URL自動検出パターン
  - 形式: POSIX拡張正規表現
  - デフォルト: 複雑なパターン（http, https, mailto等）


---

8️⃣ カスタム正規表現設定 [regex:<name>]

- regex (正規表現): マッチパターン
  - 形式: POSIX拡張正規表現
  - デフォルト: 未設定

- launch (文字列): マッチ時実行コマンド
  - テンプレート変数: ${match}
  - デフォルト: 未設定

例:

[regex:hashes]
regex=([a-fA-F0-9]{7,128})
launch=path-to-script ${match}


---

9️⃣ カーソル設定 [cursor]

- style (列挙): カーソルスタイル
  - 値: block (デフォルト), beam, underline, hollow

- unfocused-style (列挙): 非フォーカス時スタイル
  - 値: unchanged, hollow, none

- blink (真偽値): カーソル点滅
  - 値: yes, no (デフォルト)

- blink-rate (整数): 点滅速度（ミリ秒）
  - デフォルト: 500

- beam-thickness (数値): ビームカーソル太さ
  - 形式: 1.5 (ポイント), 2px (ピクセル)
  - デフォルト: 1.5

- underline-thickness (数値): アンダーラインカーソル太さ
  - 形式: 2px (ピクセル)
  - デフォルト: フォント下線太さ


---

🔟 マウス設定 [mouse]

- hide-when-typing (真偽値): タイピング時カーソル非表示
  - 値: yes, no (デフォルト)

- alternate-scroll-mode (真偽値): 代替スクロールモード
  - 値: yes (デフォルト), no


---

1️⃣1️⃣ タッチ設定 [touch]

- long-press-delay (整数): 長押し判定時間（ミリ秒）
  - デフォルト: 400


---

1️⃣2️⃣ 色設定 [colors] / [colors2]

12.1 基本色

- foreground (RRGGBB): 前景色
  - デフォルト: 839496

- background (RRGGBB): 背景色
  - デフォルト: 002b36

- alpha (小数): 背景透明度
  - 範囲: 0.0 (完全透明) ~ 1.0 (不透明)
  - デフォルト: 1.0

- alpha-mode (列挙): 透明度適用モード
  - 値: default (デフォルト), matching, all


12.2 ANSIカラーパレット

- regular0 ~ regular7 (RRGGBB): 通常色8色
  - Black, Red, Green, Yellow, Blue, Magenta, Cyan, White
  - デフォルト: starlight theme V4

- bright0 ~ bright7 (RRGGBB): 明るい色8色
  - デフォルト: starlight theme V4

- dim0 ~ dim7 (RRGGBB): 暗い色8色
  - デフォルト: 未設定（黒とブレンド）


12.3 拡張256色パレット

- 0 ~ 255 (RRGGBB): 256色パレット
  - 0~15: regular/bright色を参照
  - 16~255: ANSI 256色標準


12.4 Sixelパレット

- sixel0 ~ sixel15 (RRGGBB): Sixel色パレット
  - デフォルト: 定義済み16色


12.5 UI要素色

- cursor (RRGGBB RRGGBB): カーソル色（前景 背景）
  - デフォルト: 反転色

- selection-foreground, selection-background (RRGGBB): 選択色
  - デフォルト: 反転色

- jump-labels (RRGGBB RRGGBB): ジャンプラベル色
  - デフォルト: regular0 regular3

- scrollback-indicator (RRGGBB RRGGBB): スクロールインジケータ色
  - デフォルト: regular0 bright4

- search-box-no-match (RRGGBB RRGGBB): 検索ボックス色（不一致）
  - デフォルト: regular0 regular1

- search-box-match (RRGGBB RRGGBB): 検索ボックス色（一致）
  - デフォルト: regular0 regular3

- urls (RRGGBB): URL下線色
  - デフォルト: regular3

- flash (RRGGBB): フラッシュ色
  - デフォルト: 7f7f00

- flash-alpha (小数): フラッシュ透明度
  - 範囲: 0.0 ~ 1.0
  - デフォルト: 0.5


---

1️⃣3️⃣ CSD（装飾）設定 [csd]

13.1 基本設定

- preferred (列挙): 装飾タイプ
  - 値: client (CSD), server (SSD, デフォルト), none

- size (整数): タイトルバー高さ（ピクセル）
  - デフォルト: 26
  - 値: 0 (タイトルバー非表示)

- font (フォント指定): タイトルバーフォント
  - デフォルト: メインフォント

- color (AARRGGBB): タイトルバー色
  - デフォルト: 前景色

- hide-when-maximized (真偽値): 最大化時非表示
  - 値: yes, no (デフォルト)

- double-click-to-maximize (真偽値): ダブルクリック最大化
  - 値: yes (デフォルト), no


13.2 ボーダー設定

- border-width (整数): ボーダー幅（ピクセル）
  - デフォルト: 0

- border-color (AARRGGBB): ボーダー色
  - デフォルト: タイトルバー色


13.3 ボタン設定

- button-width (整数): ボタン幅（ピクセル）
  - デフォルト: 26

- button-color (AARRGGBB): ボタン前景色
  - デフォルト: 背景色

- button-minimize-color (AARRGGBB): 最小化ボタン色
  - デフォルト: regular4 (青)

- button-maximize-color (AARRGGBB): 最大化ボタン色
  - デフォルト: regular2 (緑)

- button-close-color (AARRGGBB): 閉じるボタン色
  - デフォルト: regular1 (赤)


---

1️⃣4️⃣ キーバインド設定 [key-bindings]

形式:

action=mod1+mod2+key ...

- モディファイア:
  - Control
  - Shift
  - Mod1 (Alt)
  - Mod4 (Super)
  - 等

- キー:
  - XKBキーネーム


14.1 スクロール操作

- scrollback-up-page
- scrollback-up-half-page
- scrollback-up-line
- scrollback-down-page
- scrollback-down-half-page
- scrollback-down-line
- scrollback-home
- scrollback-end


14.2 クリップボード操作

- clipboard-copy
- clipboard-paste
- primary-paste


14.3 検索操作

- search-start


14.4 フォント操作

- font-increase
- font-decrease
- font-reset


14.5 ウィンドウ操作

- spawn-terminal
- minimize
- maximize
- fullscreen


14.6 パイプ操作

- pipe-visible
- pipe-scrollback
- pipe-selected
- pipe-command-output

形式:
[コマンド] キーバインド

例:
pipe-visible=[sh -c "xurls | fuzzel"] Control+Print


14.7 URLモード

- show-urls-launch
- show-urls-persistent
- show-urls-copy


14.8 正規表現モード

- regex-launch
  - 形式: [regex名] キーバインド

- regex-copy
  - 形式: [regex名] キーバインド


14.9 プロンプト操作

- prompt-prev
- prompt-next


14.10 その他

- unicode-input
- color-theme-switch-1
- color-theme-switch-2
- color-theme-toggle
- quit
- noop


---

1️⃣5️⃣ 検索モードキーバインド [search-bindings]

- cancel
- commit
- find-prev
- find-next

カーソル移動:

- cursor-left
- cursor-right
- cursor-home
- cursor-end

単語移動:

- cursor-left-word
- cursor-right-word

削除:

- delete-prev
- delete-next
- delete-prev-word
- delete-next-word

範囲削除:

- delete-to-start
- delete-to-end

選択拡張:

- extend-char
- extend-to-word-boundary
- extend-line-down
- その他

貼り付け:

- clipboard-paste
- primary-paste

スクロール:

- scrollback-* 系

Unicode:

- unicode-input


---

1️⃣6️⃣ URLモードキーバインド [url-bindings]

- cancel
- toggle-url-visible


---

1️⃣7️⃣ テキストバインド [text-bindings]

形式:

テキスト=キーバインド

- テキスト:
  - 印字可能文字
  - \xHH（16進バイト）

例:

\x1b[A = Mod4+k
\x03 = Mod4+c


---

1️⃣8️⃣ マウスバインド [mouse-bindings]

形式:

action=mod+BTN_<name>[-COUNT]

ボタン:

- BTN_LEFT
- BTN_RIGHT
- BTN_MIDDLE

ホイール:

- BTN_WHEEL_BACK
- BTN_WHEEL_FORWARD

チルトホイール:

- BTN_WHEEL_LEFT
- BTN_WHEEL_RIGHT

クリック数:

- -2 = ダブルクリック
- -3 = トリプルクリック


18.1 主要アクション

- selection-override-modifiers (モディファイア): 選択上書きモディファイア
    - デフォルト: Shift
- scrollback-up-mouse: スクロールアップ（デフォルト: BTN_WHEEL_BACK）
- scrollback-down-mouse: スクロールダウン（デフォルト: BTN_WHEEL_FORWARD）
- select-begin: 選択開始（デフォルト: BTN_LEFT）
- select-begin-block: ブロック選択（デフォルト: Control+BTN_LEFT）
- select-word: 単語選択（デフォルト: BTN_LEFT-2）
- select-word-whitespace: 空白区切り選択（デフォルト: Control+BTN_LEFT-2）
- select-quote: 引用符選択（デフォルト: BTN_LEFT-3）
- select-row: 行選択（デフォルト: BTN_LEFT-4）
- select-extend: 選択拡張（デフォルト: BTN_RIGHT）
- select-extend-character-wise: 文字単位拡張（デフォルト: Control+BTN_RIGHT）
- primary-paste: 貼り付け（デフォルト: BTN_MIDDLE）
- font-increase: フォント拡大（デフォルト: Control+BTN_WHEEL_BACK）
- font-decrease: フォント縮小（デフォルト: Control+BTN_WHEEL_FORWARD）

---

1️⃣9️⃣ Tweak設定 [tweak] ⚙️ 上級者向け

19.1 レンダリング

- scaling-filter (列挙): ビットマップフォントスケーリングフィルタ
    - 値: none, nearest, bilinear, impulse, box, linear, cubic, gaussian, lanczos2, lanczos3 (デフォルト), lanczos3-stretched
- overflowing-glyphs (真偽値): グリフはみ出し許可
    - 値: yes (デフォルト), no
- render-timer (列挙): レンダリングタイマー
    - 値: none (デフォルト), osd, log, both
- delayed-render-lower (整数): 遅延レンダリング下限（ナノ秒）
    - デフォルト: 500000 (0.5ms)
    - 値: 0 (無効), 1以上
- delayed-render-upper (整数): 遅延レンダリング上限（ナノ秒）
    - デフォルト: 8333333 (8.3ms)
- damage-whole-window (真偽値): ウィンドウ全体再描画
    - 値: yes, no (デフォルト)
- surface-bit-depth (列挙): RGB色深度
    - 値: auto (デフォルト), 8-bit, 10-bit, 16-bit

19.2 テキスト処理

- grapheme-shaping (真偽値): グラフィームクラスタシェーピング
    - 値: yes (デフォルト), no
- grapheme-width-method (列挙): グラフィーム幅計算方法
    - 値: wcswidth, double-width (デフォルト), max
- font-monospace-warn (真偽値): 等幅フォント警告
    - 値: yes (デフォルト), no

19.3 描画詳細

- box-drawing-base-thickness (小数): 罫線基本太さ（ポイント）
    - デフォルト: 0.04
- box-drawing-solid-shades (真偽値): シェード塗りつぶし
    - 値: yes (デフォルト), no

19.4 メモリ・パフォーマンス

- max-shm-pool-size-mb (整数): 共有メモリプールサイズ（MB）
    - デフォルト: 512
    - 範囲: 0 (無効) ~ 2048 (2GB)
    - ※64ビットLinuxのみ

19.5 機能有効化

- sixel (真偽値): Sixel画像サポート
    - 値: yes (デフォルト), no

19.6 色補正

- dim-amount (小数): ディム量
    - デフォルト: 1.5
- bold-text-in-bright-amount (小数): 太字明るさ量
    - デフォルト: 1.3

---

📚 色指定形式まとめ

| セクション          | 形式       | アルファ    | 例        |
| -------------- | -------- | ------- | -------- |
| [colors]       | RRGGBB   | なし（6桁）  | ffffff   |
| [colors].alpha | 小数       | 0.0~1.0 | 0.8      |
| [csd]          | AARRGGBB | あり（8桁）  | ffffffff |

この構造により、footの全設定項目が漏れなく・重複なく（MECE）、かつ階層的に整理されている。
  -
