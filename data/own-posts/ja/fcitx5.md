---
title: fcitx5
genre: linux
---

fcitx5 設定ファイル構造（MECE階層整理）

第1階層：設定ファイルの分類

fcitx5設定
```sh
├── 1. グローバル設定
│   └── ~/.config/fcitx5/config
├── 2. プロファイル設定
│   └── ~/.config/fcitx5/profile
├── 3. 入力メソッド別設定
│   └── ~/.config/fcitx5/conf/*.conf
├── 4. アドオン設定
│   ├── ~/.config/fcitx5/conf/*.conf
│   └── /usr/share/fcitx5/addon/*.conf
└── 5. データファイル
    └── ~/.local/share/fcitx5/
```


1. グローバル設定（config）

1.1 ホットキー設定 [Hotkey]

1.1.1 基本ホットキー

- EnumerateWithTriggerKeys
  - 型：Boolean
  - 値：True | False
  - 説明：トリガーキー連打で入力メソッド列挙

- EnumerateForwardKeys
  - 型：キーリスト
  - 値：任意のキー組み合わせ（空の場合もあり）

- EnumerateBackwardKeys
  - 型：キーリスト
  - 値：任意のキー組み合わせ（空の場合もあり）

- EnumerateSkipFirst
  - 型：Boolean
  - 値：True | False
  - 説明：列挙時に最初の入力メソッドをスキップ

- ModifierOnlyKeyTimeout
  - 型：Integer（ミリ秒）
  - 値：0 ~ 無限大
  - デフォルト：250


1.1.2 キーバインディング

- TriggerKeys
  - 型：キーリスト
  - 値：例：Control+space

- AltTriggerKeys
  - 型：キーリスト
  - 値：例：Shift_L

- EnumerateGroupForwardKeys
  - 型：キーリスト
  - 値：例：Super+space

- EnumerateGroupBackwardKeys
  - 型：キーリスト
  - 値：例：Shift+Super+space

- ActivateKeys
  - 型：キーリスト
  - 値：例：Hangul_Hanja

- DeactivateKeys
  - 型：キーリスト
  - 値：例：Hangul_Romaja

- PrevPage / NextPage
  - 型：キーリスト
  - 値：例：Up, Down

- PrevCandidate / NextCandidate
  - 型：キーリスト
  - 値：例：Shift+Tab, Tab

- TogglePreedit
  - 型：キーリスト
  - 値：例：Control+Alt+P


1.2 動作設定 [Behavior]

1.2.1 アクティベーション

- ActiveByDefault
  - 型：Boolean
  - 値：True | False
  - デフォルト：False

- resetStateWhenFocusIn
  - 型：Enum
  - 値：No | Yes
  - デフォルト：No

- ShareInputState
  - 型：Enum
  - 値：No | All | PerProgram
  - デフォルト：No


1.2.2 Preedit

- PreeditEnabledByDefault
  - 型：Boolean
  - 値：True | False
  - デフォルト：True

- AllowInputMethodForPassword
  - 型：Boolean
  - 値：True | False
  - デフォルト：False

- ShowPreeditForPassword
  - 型：Boolean
  - 値：True | False
  - デフォルト：False


1.2.3 情報表示

- ShowInputMethodInformation
- showInputMethodInformationWhenFocusIn
- CompactInputMethodInformation
- ShowFirstInputMethodInformation

すべて Boolean 型。


1.2.4 ページネーション

- DefaultPageSize
  - 型：Integer
  - デフォルト：5


1.2.5 XKB

- OverrideXkbOption
  - 型：Boolean
  - デフォルト：False

- CustomXkbOption
  - 型：String


1.2.6 アドオン管理

- EnabledAddons
  - 型：文字列リスト

- DisabledAddons
  - 型：文字列リスト


1.2.7 その他

- PreloadInputMethod
  - 型：Boolean
  - デフォルト：True

- AutoSavePeriod
  - 型：Integer（分）
  - 0 = 無効
  - デフォルト：30


2. プロファイル設定（profile）

2.1 グループ設定 [Groups/N]

- Name
  - 型：String
  - 例：Default, Work, Home

- Default Layout
  - 型：String
  - 例：us, jp, dvorak

- DefaultIM
  - 型：String
  - 例：mozc, pinyin, hangul


2.2 入力メソッドアイテム [Groups/N/Items/M]

- Name
  - 型：String
  - 例：
    - keyboard-*
    - mozc
    - pinyin
    - hangul

- Layout
  - 型：String
  - 特定のキーボードレイアウト
  - 空の場合はデフォルト使用


2.3 グループ順序 [GroupOrder]

- N = グループ名
  - 型：順序付きリスト
  - 値：グループ名


3. 入力メソッド別設定（conf/*.conf）

3.1 キーボード設定（keyboard.conf）

- ComposeKey
  - 型：Enum
  - 値：None | Left Ctrl | Right Ctrl | Left Alt | Right Alt |
        Caps Lock | Menu | Left Win | Right Win | Scroll Lock
  - デフォルト：None

- EnableDeadKey
  - 型：Boolean
  - デフォルト：False

- LayoutVariant
  - 型：String


3.2 拼音設定（pinyin.conf）

3.2.1 基本設定

- ShuangpinProfile
  - 型：Enum
  - 値：Ziranma | MS | Ziguang | ABC |
        Zhongwenzhixing | PinyinJiajia | Xiaohe | Custom
  - デフォルト：Ziranma

- ShowShuangpinMode
  - 型：Boolean

- PageSize
  - 型：Integer
  - デフォルト：7


3.2.2 機能有効化

- SpellEnabled
- SymbolsEnabled
- ChaiziEnabled
- ExtBEnabled
- StrokeCandidateEnabled

すべて Boolean 型。


3.2.3 クラウド拼音

- CloudPinyinEnabled
  - 型：Boolean
  - デフォルト：False

- CloudPinyinIndex
  - 型：Integer
  - デフォルト：2

- CloudPinyinAnimation
  - 型：Boolean

- KeepCloudPinyinPlaceHolder
  - 型：Boolean


3.2.4 Preedit

- PreeditMode
  - 型：Enum
  - 値："Composing pinyin" | "Prediction" | "Do not show"
  - デフォルト："Composing pinyin"

- PreeditCursorPositionAtBeginning
  - 型：Boolean

- PinyinInPreedit
  - 型：Boolean


3.2.5 予測

- Prediction
  - 型：Boolean

- PredictionSize
  - 型：Integer
  - デフォルト：49


3.2.6 動作設定

- SwitchInputMethodBehavior
  - 型：Enum
  - 値："Commit current preedit" | "Clear" | "Keep"
  - デフォルト："Commit current preedit"

- UseKeypadAsSelection
  - 型：Boolean

- BackSpaceToUnselect
  - 型：Boolean

- Number of sentence
  - 型：Integer
  - デフォルト：2

- LongWordLengthLimit
  - 型：Integer
  - 0 = 無効
  - デフォルト：4


3.2.7 クイックフレーズ

- QuickPhraseKey
  - 型：Enum
  - 値：semicolon | apostrophe | その他
  - デフォルト：semicolon

- VAsQuickphrase
  - 型：Boolean


3.2.8 ファジー入力 [Fuzzy]

以下すべて Boolean 型：

- VE_UE
- NG_GN
- Inner
- InnerShort
- PartialFinal
- PartialSp
- V_U
- AN_ANG
- EN_ENG
- IAN_IANG
- IN_ING
- U_OU
- UAN_UANG
- C_CH
- F_H
- L_N
- L_R
- S_SH
- Z_ZH

- Correction
  - 型：Enum
  - 値：None | Pinyin | その他のレイアウト名


3.2.9 ホットキー

- ForgetWord
- PrevPage
- NextPage
- PrevCandidate
- NextCandidate
- CurrentCandidate
- CommitRawInput
- ChooseCharFromPhrase
- FilterByStroke

すべてキーリスト型。


3.3 ハングル設定（hangul.conf）

- Keyboard
  - 型：Enum
  - 値：
    - Dubeolsik
    - Dubeolsik Yetgeul
    - Sebeolsik 390
    - Sebeolsik Final
    - Sebeolsik Noshift
    - Sebeolsik Yetgeul
  - デフォルト：Dubeolsik

- AutoReorder
  - 型：Boolean

- CombiOnDoubleStroke
  - 型：Boolean

- NonChoseongCombi
  - 型：Boolean

- WordCommit
  - 型：Boolean

- HanjaMode
  - 型：Boolean


3.4 句読点設定（punctuation.conf）

- HalfWidthPuncAfterLetterOrNumber
  - 型：Boolean

- TypePairedPunctuationsTogether
  - 型：Boolean

- Enabled
  - 型：Boolean

- Hotkey
  - 型：キーリスト


3.5 通知設定（notifications.conf）

- HiddenNotifications
  - 型：文字列リスト
  - 値：非表示にする通知ID


3.6 中国語繁簡体変換設定（chttrans.conf）

- Engine
  - 型：Enum
  - 値：OpenCC | Native
  - デフォルト：OpenCC

- EnabledIM
  - 型：文字列リスト

- OpenCCS2TProfile
  - 型：Enum/String
  - デフォルト：default

- OpenCCT2SProfile
  - 型：Enum/String
  - デフォルト：default

- Hotkey
  - 型：キーリスト


4. アドオン設定

4.1 アドオン分類

4.1.1 フロントエンド

- ibusfrontend
- fcitx4frontend
- dbusfrontend
- xim
- wayland
- waylandim


4.1.2 UI

- classicui
- virtualkeyboard
- kimpanel
- notificationitem


4.1.3 入力メソッド

- keyboard
- pinyin
- hangul
- mozc
- chewing
- table


4.1.4 補助機能

- clipboard
- quickphrase
- emoji
- punctuation
- fullwidth
- spell
- unicode
- chttrans
- pinyinhelper
- cloudpinyin


4.1.5 システム

- dbus
- xcb
- notifications
- imselector


4.2 アドオン共通メタデータ

- Name / Name[locale]
  - 型：ローカライズ文字列

- Type
  - 型：Enum
  - 値：SharedLibrary | Module

- Library
  - 型：String

- Category
  - 型：Enum
  - 値：Module | UI | Frontend | InputMethod

- Version
  - 型：String

- OnDemand
  - 型：Boolean

- Configurable
  - 型：Boolean

- Dependencies / OptionalDependencies
  - 型：文字列リスト


5. データファイル（~/.local/share/fcitx5/）

5.1 ユーザー辞書・履歴

- pinyin/user.dict
  - 拼音ユーザー辞書

- pinyin/user.history
  - 拼音入力履歴

- punctuation/punc.mb.*
  - 句読点マッピングファイル


6. キーバインドで使用可能なキー値

6.1 修飾キー

- Control / Ctrl
- Shift
- Alt
- Super / Meta / Win


6.2 特殊キー

- space
- Return
- Tab
- BackSpace
- Escape
- Up
- Down
- Left
- Right
- Page_Up
- Page_Down
- Home
- End
- Insert
- Delete
- F1 ~ F12
- KP_*（テンキー）


6.3 文字キー

- a ~ z
- 0 ~ 9
- minus
- equal
- bracketleft
- bracketright
- semicolon
- apostrophe
- grave
- backslash
- comma
- period
- slash
- その他のX11 keysym


6.4 言語特殊キー

- Hangul_Hanja
- Hangul_Romaja
- Zenkaku_Hankaku

## Directory layout

`~/.config/fcitx5` の中にある。

```plain text
~/.config/fcitx5
.
├── conf
│   ├── cached_layouts
│   ├── chttrans.conf
│   ├── classicui.conf
│   ├── clipboard.conf
│   ├── hangul.conf
│   ├── notifications.conf
│   ├── pinyin.conf
│   ├── punctuation.conf
│   ├── spell.conf
│   └── unicode.conf
├── config
└── profile
```

## `fcitx5` vs `fcitx5-remote`

| Aspect | `fcitx5` | `fcitx5-remote` |
|---|---|---|
| **Role** | The input method **daemon** itself | A **client** that talks to the daemon |
| **Function** | Runs the actual input method service | Sends commands to a running daemon |
| **Lifecycle** | Long-running process | Executes once and exits |
| **Typical use** | Started once at login/session start | Called repeatedly for control tasks |

Analogy: `fcitx5` is the music player application running in the background; `fcitx5-remote` is a remote control to play, pause, skip tracks, etc.

```bash
# Start the daemon (do this once)
fcitx5 -d

# Now use fcitx5-remote to control it
fcitx5-remote -t          # toggle input method
fcitx5-remote -s pinyin   # switch to pinyin
fcitx5-remote -e          # tell the daemon to exit
```

### 1 Core daemon commands

| Command | Purpose |
|---|---|
| `fcitx5` | Start the main input method daemon |
| `fcitx5 -d` | Start in daemon mode (background) |
| `fcitx5 -r` | Replace an existing running instance |
| `fcitx5 --enable <addon>` | Start with specific addon enabled |
| `fcitx5 --disable <addon>` | Start with specific addon disabled |

### 2 Remote control commands (`fcitx5-remote`)

State queries:
- `fcitx5-remote` — print current input method state (1=inactive, 2=active)
- `fcitx5-remote -c` — deactivate input method (switch to direct input)
- `fcitx5-remote -o` — activate input method
- `fcitx5-remote -t` — toggle input method state

Input method switching:
- `fcitx5-remote -s <im-name>` — switch to a specific input method by name
- `fcitx5-remote -g` — get current input method group
- `fcitx5-remote -G <group>` — set input method group

Information retrieval:
- `fcitx5-remote -n` — get current input method name
- `fcitx5-remote -m` — list all available input methods

Lifecycle control:
- `fcitx5-remote -e` — exit fcitx5
- `fcitx5-remote -a` — reload configuration
- `fcitx5-remote -r` — reload addon configuration

### 3 Configuration tools

| Command | Purpose |
|---|---|
| `fcitx5-configtool` | Launch the graphical configuration GUI |
| `fcitx5-diagnose` | Run diagnostics and print environment/configuration status |

### 4 Diagnostic & debugging commands

| Command | Purpose |
|---|---|
| `fcitx5-diagnose` | Comprehensive system diagnostic (checks environment variables, installed addons, etc.) |
| `fcitx5 --verbose=<level>` | Run with specified verbosity for debugging |

### 5 Dictionary/data management

| Command | Purpose |
|---|---|
| `libime_pinyindict` | Build/convert pinyin dictionary files |
| `libime_tabledict` | Build/convert table-based dictionary files |
| `libime_history` | Manage input history data |
| `libime_migrate` | Migrate data from fcitx4 to fcitx5 |

To see all available options for any command, use `--help`, e.g. `fcitx5 --help` or `fcitx5-remote --help`.

## Skin

`fcitx5` で、デザインをカスタマイズしょう！！
## 対応言語

fcitx5 に「対応言語の固定リスト」は存在しない。fcitx5 本体は入力メソッドフレームワークであり、実際に打てる言語はインストールしたエンジンで決まる。分類軸を「言語をどの機構で実現するか」に取ると、3 つに分かれる。

### 1 キーボードエンジン（変換を伴わない言語）

`keyboard` エンジンが xkeyboard-config の全レイアウトを入力メソッドとして公開する。打鍵が字にそのまま対応する言語、つまりラテン文字 / キリル文字 / ギリシャ文字 / アラビア文字 / ヘブライ文字などを書く言語はこれで足りる。fcitx5 本体だけで動き、追加パッケージは要らない。

手元で使えるレイアウトは次で列挙する。

```sh
localectl list-x11-keymap-layouts
```

補助として、spell アドオンが綴り補完を、compose key と dead key が発音記号付きの字を担う。

### 2 言語専用エンジン（変換を伴う言語）

1 言語に特化した変換エンジン。CJKV とインド系の一部がここに入る。

| 言語 | パッケージ | 方式 |
| --- | --- | --- |
| 日本語 | `fcitx5-mozc` | Google 日本語入力の OSS 版 |
| 日本語 | `fcitx5-anthy` | Anthy |
| 日本語 | `fcitx5-kkc` | libkkc |
| 日本語 | `fcitx5-skk` / `fcitx5-cskk` | SKK |
| 中国語（簡体 / 音码） | `fcitx5-chinese-addons` | 拼音 / 双拼 / テーブル |
| 中国語（繁体 / 注音） | `fcitx5-chewing` | 新酷音 |
| 中国語（繁体 / 注音） | `fcitx5-zhuyin` | libime 注音 |
| 中国語（字形码） | `fcitx5-table-extra` | 倉頡 / 行列 / 嘸蝦米 / 速成 / 鄭碼 / 五筆 |
| 中国語（粤語） | `fcitx5-table-extra` | 粤拼 / 香港粤語 |
| 韓国語 | `fcitx5-hangul` | libhangul |
| ベトナム語 | `fcitx5-unikey` | UniKey |
| ベトナム語 | `fcitx5-bamboo` | Bamboo |
| タイ語 | `fcitx5-libthai` | libthai |
| シンハラ語 | `fcitx5-sayura` | Sayura |

### 3 汎用エンジン（データ駆動で任意の言語）

エンジン自体は言語非依存で、外部データが言語を決める。世界の大半の言語はここで拾う。

| パッケージ | データ | 範囲 |
| --- | --- | --- |
| `fcitx5-m17n` | m17n-db | 60 言語以上 / 150 以上の入力メソッド |
| `fcitx5-rime` | RIME schema | 中国語が主。schema 次第で任意の言語 |
| `fcitx5-table-other` | テーブル | 下記の 15 言語 |
| `fcitx5-keyman` | Keyman キーボード | Keyman プロジェクトの配布キーボード |

`fcitx5-table-other` が同梱するテーブルの言語は次のとおり。

アムハラ語 / アラビア語 / ベンガル語 / グジャラート語 / ヒンディー語 / カンナダ語 / マラヤーラム語 / ネパール語 / パンジャーブ語 / ロシア語 / タミル語 / テルグ語 / タイ語 / ウクライナ語 / ベトナム語

同パッケージは言語に属さないテーブルも持つ。`cns11643` / `compose` / `emoji` / `ipa-x-sampa` / `latex` の 5 つで、IPA を打つ用途は `ipa-x-sampa` が直接に当たる。

### 確認コマンド

いま使える入力メソッドは daemon に問い合わせる。

```sh
fcitx5-remote -m
```

導入できるエンジンは次で列挙する。

```sh
pacman -Ss '^fcitx5-'
paru -Ss '^fcitx5-'
```
