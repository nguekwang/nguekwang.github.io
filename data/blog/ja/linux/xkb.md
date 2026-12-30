---
title: キーバインドとキーリマッピング
---

デスクトップ環境やウィンドウマネージャ、あるいは最小構成の環境で作業しているかどうかによって、いくつかの方法で管理できる。以下に、手始めとなる一般的な手引きを示す。

1. setxkbmapを使用する（一時的な変更）

単純なリマッピング（Caps LockとControlの入れ替えなど）には、次のようにする。
```shell
setxkbmap -option ctrl:swapcaps
```
この変更は一時的なものであり、再起動またはログアウトすると元に戻る。
オプションを解除するにはsetxkbmap -optionを使用する。

1. xmodmapを使用する

xmodmapを使うと、より細かく制御できる。まず、キーコードを取得する。
```shell
xev | grep keycode
```

次に、ホームディレクトリに.Xmodmapファイルを作成する。
```shell
vi ~/.Xmodmap
```
Caps LockをEscapeに再割り当てする例を次に示す。

```plain text
remove Lock = Caps_Lock
keysym Caps_Lock = Escape
```
その後、次のコマンドで適用する。
xmodmap ~/.Xmodmap
.xinitrcまたは.xprofileに次の行を追加すると、設定が永続化される。
xmodmap ~/.Xmodmap &

1. udev/hwdbを使用する（低レベルのリマッピング向け）

より複雑で永続的な、システム全体にわたるリマッピングが可能である。
次のコマンドでデバイスを確認する。

libinput list-devices
hwdbファイルを作成または編集する。


sudo nano /etc/udev/hwdb.d/90-custom-keyboard.hwdb
キーを入れ替える例（キーコード58をキーコード1にする場合など）を次に示す。


evdev:input:b0003vXXXXpYYYY*
KEYBOARD_KEY_3a=esc
その後、次を実行する。
sudo systemd-hwdb update
sudo udevadm trigger
⌨ カスタムキーバインド（環境に依存）
i3ウィンドウマネージャを使用している場合：
設定ファイル（~/.config/i3/config）：


bindsym $mod+Return exec alacritty
bindsym $mod+d exec rofi -show run
その後、i3を再読み込みする。


Mod+Shift+R
GNOMEを使用している場合：
「設定」>「キーボードショートカット」を開くか、次を使用する。


gsettings set org.gnome.settings-daemon.plugins.media-keys custom-keybindings ...
KDE/Plasmaを使用している場合：
「システム設定」>「ショートカット」を開く。


Xfceを使用している場合：
「設定」>「キーボード」>「アプリケーションショートカット」を開く。


 高度な用途向け：
sxhkd – シンプルなホットキーデーモンであり、bspwmや単独構成でよく使われる。


設定は~/.config/sxhkd/sxhkdrcに記述する。


例：


super + Return
alacritty
interception-tools + caps2esc – Caps LockをVim風のEscにするなど、強力なリマッピングに用いる。


 実用的なヒント
Waylandベースのセッション（SwayやGNOME Waylandなど）では、xmodmapのようなツールは機能しない。


デバイスレベルのリマッピングにはkeydまたはinterception-toolsを使用する。


Xのツールが機能しない場合は、showkey（TTY）またはevtestを使用してキーコードを調べる。


使用しているウィンドウマネージャまたはデスクトップ環境を教えてもらえれば、より状況に即した手順を示すことができる。

## Windows（AutoHotkey）

Windowsでは、AutoHotkey v2を使用して、Windowsキー + 英字の同時押しを右Ctrl + 英字に再割り当てする。

```ahk
#Requires AutoHotkey v2.0

#HotIf true
#a::Send("{RCtrl down}a{RCtrl up}")
#b::Send("{RCtrl down}b{RCtrl up}")
; ... one line per letter a-z, same pattern ...
#L::Return  ; #L cannot be overridden in Windows
```

各行は`Win+<letter>`を、代わりに`RCtrl+<letter>`を送出するよう割り当てる。これにより、OSが予約している`Win+<letter>`ショートカットに抵触することなく、Ctrlベースの同時押し（エディタやターミナルのキーバインドなど）をWindowsマシン上で再利用できる。`Win+L`は、Windowsが上書きを許可しない（画面がロックされる）ため除外している。
# xkb

XKBレイアウトとは、多くのUnix系オペレーティングシステム（LinuxやBSDなど）で使用されているウィンドウシステムであるX11において、X Keyboard Extension（XKB）によって管理されるキーボードレイアウトを指す。XKBは、キーボード上のキー押下がどのように解釈されるかを扱い、キーボードの挙動を複雑に設定することを可能にする。


 XKBとは何か
XKB（X Keyboard Extension）は、X11プロトコルの拡張機能であり、キーボードの挙動に対する高度な制御を提供する。主な機能は次のとおりである。


キーのリマッピング（各キーの機能の変更）


複数のレイアウトとその切り替え（QWERTY、AZERTY、Dvorakなど）


修飾キーと高度な組み合わせ（Ctrl、Alt、Shiftなど）


キーリピートの挙動


LEDインジケーターの制御


 XKBレイアウトとは何か
XKBレイアウトとは、要するに、特定の言語や入力方式において各キーが何を行うかを定義した対応表である。例を次に示す。


us -> US QWERTYレイアウト


de -> ドイツ語レイアウト


ru -> ロシア語キリル文字レイアウト


dvorak -> Dvorak英語レイアウト


us(intl) -> US International（アクセント付き文字の入力用）


これらのレイアウトはXKBの設定ファイルで定義されており、通常は次の場所にある。


bash
コードをコピー
/usr/share/X11/xkb/
 XKBの主要な構成要素
XKBの設定は、いくつかの構成要素に分かれている。


Keycodes – 物理キーと記号的なキー名との対応付け


Symbols – 記号的なキー名から出力文字への対応付け（レイアウト）


Types – 修飾キーがキーの挙動にどう影響するかを定義する


Compat – 従来の挙動との互換性規則


Geometry – キーボードの物理的な配置（視覚化に使用）


 XKBレイアウトの切り替え
次のようなツールを使用して、レイアウトを動的に切り替えることができる。


setxkbmap
例：setxkbmap us,ru -option grp:alt_shift_toggle


GNOME/KDEのデスクトップ設定


/etc/X11/xorg.confや.xinitrcなどの設定ファイル


 XKBを使用する理由
キーボードレイアウトと挙動を完全に制御できる


複数の言語とカスタム設定に対応している


特定の入力上の要件、言語、またはアクセシビリティ上の配慮を必要とするユーザーにとって不可欠である


XKBレイアウトのカスタマイズや作成について支援が必要であれば、知らせてほしい。




# 修飾キー

## 1 コンピュータ以前の起源：Shiftキー
  • 1878年：Remington No. 2タイプライターが、活字棒をずらす機構を用いて小文字と大文字を切り替えるShiftキーを導入した。  
  • 目的：文字アームを機械的に文字どおり「シフト」させること。名称はこれに由来する。
##  2. 初期のコンピュータ端末（1960年代～1970年代）
###  Control（Ctrl）
- 起源：テレタイプ端末（TTY）。
- 制御文字の送信に使用された（例：Ctrl+C = 割り込み、Ctrl+G = ベル）。  
  • ASCIIの上位2ビットを落としてコードを生成した（例：A = 65 -> Ctrl+A = 1）。
###  Meta
- 1970年代にMITのLispマシンで導入された。
- AltやSuperに先行する。  
元々は文字の第8ビットを立てていた：Meta-A = 0x81（Aの0x41ではなく）。
EmacsやMITの環境で使用された。

##  3. AltとSuper（1980年代～1990年代）
###  Alt（Alternate）
- IBMがPC/ATキーボードで導入した（1984年）。
- 代替機能（メニュー操作など）を呼び出すために使用された。
- GUIオペレーティングシステムで不可欠となった（WindowsのAlt+Tab、Alt+F4など）。
###  Super
- Sun MicrosystemsのキーボードとSymbolicsのLispマシンに由来する。
- 現在のWindowsキーに割り当てられた。
- 後にLinuxは、「Windows」と呼ぶことを避けるため、これを「Super」キーとして採用した。

##  4. Appleの参入（1980年代～2000年代）
   キー                                 │ 導入                                │ 目的
  ──────────────────────────────────────┼─────────────────────────────────────┼─────────────────────────────────────  
   Command（⌘）                         │ 1984年                              │ OSコマンド用のMac専用キー
   Option（⌥）                          │ 1984年                              │ Alt相当 + 記号入力
   Control（^）                         │ 1984年                              │ 主にテキスト移動に使用（Unix方式）

- Unix端末の挙動との衝突を避けるため、ほとんどのショートカットでCommandがControlに取って代わった。

##  5. 現代の修飾キー（2000年代～現在）
   名称                      │ OS/プラットフォーム       │ キートップの記号         │ 主な用途
  ───────────────────────────┼───────────────────────────┼──────────────────────────┼───────────────────────────────  
   Shift                     │ すべて                    │ <-                       │ 大文字化 / 入力の変更
   Ctrl                      │ Unix、Windows             │ ^                        │ 端末、OSのショートカット
   Alt                       │ Windows/Linux             │ ⎇                        │ メニュー、修飾
   Meta                      │ Emacs、Lispの遺産         │ （標準の記号なし）       │ 一部の文脈で現在も使用
   Super                     │ Linux                     │ ⊞ / ⌘ /                │ ウィンドウマネージャのショートカット
   Command                   │ macOS                     │ ⌘                        │ macOSの主要なショートカットキー
   Option                    │ macOS                     │ ⌥                        │ 代替入力 / 修飾
    1878年：Shift（Remington No. 2）
    1960年代：Control（テレタイプ）
    1970年代：Meta（Lispマシン）
    1984年：Alt（IBM PC/AT）、Command & Option（Mac）
    1990年代：Super（Sun/Windows）
    現在：これらすべてが混在し、OSごとの方式で標準化されている

##  受け継がれる遺産
EmacsとX11は現在もMeta、Super、Hyperをサポートしている。
- 現代のLinuxユーザーは、Karabiner、interception-tools、xmodmapなどのツールを使用して、Caps LockをCtrlに、SpaceをMeta/Superに割り当て直すことが多い。
- 修飾キーは、アクセシビリティ、生産性向上ツール、ゲームの入力システムにおいて現在も不可欠である。
- Emacsのキー体系（Meta、Ctrl、Hyper）に関する具体的な歴史的考察

OKMacのキーボード配列は無駄のカタマリ！自分好みの配列に変えちゃおう Macキーボード配列には、スティーブジョブズが仕掛けたワナがいっぱい！この読んでる皆さんの多くは、学業や仕事でパソコンを多用すると思います。しかし、そのパソコンにもし、生産性を下げるワナが仕掛けてあったら…？日々自分が知らないところで、どんどん生産性が下がっていたら…？そう思うと、恐怖で眠れませんよね…。残念ながら、皆さんのMacのキーボードには、そのようなワナが沢山仕掛けてあります。ミントオセンキーをなくせ！皆さんは、ミントオセンキーをご存知ですか。漢字で書くと「見んと押せん」キー、つまり「見ないと押せないキー」です。これは僕の造語で恐縮なのですが、要はホームポジションを崩し、一旦手元をチラ見しないと押せないキーのことです。ミントオセンキーには以下のようなものがあります。ESC(エスケープ)キー 矢印キー(<-(以上)->(以下)) 英語(US)配列の[`~キー(エンジニアは頻繁に使います) 見ての通り、非常によく使うキーが並んでいます。これは、スティーブ・ジョブズがMacBookやMagicKeyboardに仕掛けたワナ以外の何物でもありません。大丈夫。Macのキー配列は変えられるMacのキー配列を変えられる唯一のソフト、Karabiner(カラビナー)。下記のリンクからダウンロードできます。httpskarabinerelements.pqrs.orghttpskarabinerelements.pqrs.orgダウンロードしたら、以下の手順でアプリを開きます。⌘+Space(Spotlightサーチ)を押す．Karabinerと打つEnterキーを押すKarabinerまで打つと、KarabinerElementsとサジェストされるはず 設定は超簡単！KarabinerElementsの最初の画面アプリを開いたら、左のツールバーをご覧ください。ボタン沢山ありますね💦実はこのアプリ、本当に様々なことができます。KarabinerElementsのツールバー 一旦今日使うのは以下の2つのみです。上のSimpleModificationsはある1つのキーを別の他のキーに割り当てる設定をする場所です。下のComplexModificationsは複数のキーを同時に、押した書類を別の1つのキーに割り当てる設定をする場所です。最新のアプリやツールではミントオセンキーをショートカットキーから外す動きが起きている ショートカットキーに詳しい人は、ブラウザで前のページに戻る時あるとキーを押す習慣があると思います。しかし最近のツール、例えばNotionやArcブラウザでは`⌘+{`&nbsp;がデフォルトのページバックキーです。このように”ミントオセンキー”は生産性向上の現場から次第に駆逐されていると僕は考えています。ぜひ本稿で紹介したキーボード配列に変更し、更なる最適化ライフをお楽しみ下さい！！

## キーバインド一覧

生成日時: 2026-10-03 23:13

`.claude/skills/document-keybindings/scripts/extract-keybindings.py` が各設定ファイルから決定的に抽出した結果。設定ファイルを変更したら、このスクリプトを再実行して更新する(手動で編集しない)。

## Hyprland (ウィンドウマネージャ)

出典: `user/hypr/hyprland.lua`

| キー | 動作 |
| --- | --- |
| SUPER + 1 | 範囲を指定してスクリーンショット |
| SUPER + 2 | 全画面のスクリーンショット |
| SUPER + 3 | 範囲を指定して録画 |
| SUPER + 4 | 全画面を録画 |
| SUPER + 5 | 録画を停止 |
| SUPER + f | 輝度を上げる |
| SUPER + b | 輝度を下げる |
| SUPER + n | 音量を下げる |
| SUPER + p | 音量を上げる |
| SUPER + SHIFT + h | ウィンドウを左へ移動 |
| SUPER + SHIFT + j | ウィンドウを下へ移動 |
| SUPER + SHIFT + k | ウィンドウを上へ移動 |
| SUPER + SHIFT + l | ウィンドウを右へ移動 |
| SUPER + h | 左へフォーカス |
| SUPER + j | 下へフォーカス |
| SUPER + k | 上へフォーカス |
| SUPER + l | 右へフォーカス |
| SUPER + , | qutebrowserのオーバーレイを切り替え |
| SUPER + SHIFT + ; | ブラウザ（qutebrowser） |
| SUPER + Enter | ターミナル |
| SUPER + m | 全画面表示 |
| SUPER + q | ウィンドウを閉じる |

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
| ノーマル | <D-\\> | ターミナルを切り替え |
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
