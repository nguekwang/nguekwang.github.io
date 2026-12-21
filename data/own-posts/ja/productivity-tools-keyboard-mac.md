---
title: キーボード操作と作業効率化ツール (画像の書き起こし)
genre: dev-tools
---

## 作業手段の階層 (AIツール / スクリプト / 手作業) (`nda9b0a4d40ca.md`)

> Source: `notes/images/nda9b0a4d40ca.png`

ピラミッド図。3 層が上から下へ並ぶ。

```mermaid
flowchart TD
  A["AIツール"] --> B["スクリプト(自動化)"]
  B --> C["ショートカットを使った手作業"]
```

左の軸: 形になるまでのスピード (上が「速」、下が「遅」)
右の軸: カスタマイズのしやすさ / 使い回しのしやすさ (上が「低」、下が「大」)

上層ほど形になるのが速く、下層ほどカスタマイズと使い回しがしやすい。

## 記事のアイキャッチ画像: タイピング時間を9割削る神ソフト (`n40c08e1523a0.md`)

> Source: `notes/images/n40c08e1523a0.png`

橙色の背景に、テキスト展開ソフトの使用例を示すアイキャッチ画像。

見出し: タイピング時間を9割削る神ソフト

左上の入力欄: `/itumo` (カーソルが末尾にある)

手描きの矢印が入力欄から右下の展開結果を指す。

展開結果のテキスト:

```
さま
大変お世話になっております。
〇〇大学の鈴木です。

引き続き、どうぞよろしくお願いいたします。
--
〇〇大学 鈴木太郎
E-mail: susuzuki_taro@gmail.com
```

最終行以降は画像の下端で断ち切れている。

## YouTube 検索結果「Typedesk使い方」 (`n40c08e1523a0-1725950084-z7evusmfy2ntix10crtgz9p3.md`)

> Source: `notes/images/n40c08e1523a0-1725950084-z7-evusm-fy2-ntix10-crtgz9p3.png`

YouTube の検索結果画面のスクリーンショット。

検索欄: Typedesk使い方

フィルタのタブ: All / Shorts / Videos / Unwatched / Watched / Recently uploaded / Live / Subscriptio[ns]

動画 1 件

- タイトル: typedesk使い方
- 2 views・5 months ago
- 投稿者: 熊倉大輔
- 再生時間: 0:20

サムネイルは ChatGPT の画面で、以下の見出しが読み取れる。

- マーケティング担当者がtypedeskを使用するメリット
- typedeskとChatGPTを組み合わせる方法
- まとめ

サムネイル内の本文は解像度が低く判読できない。画面下部に typedesk Quick Access のポップアップが重なり、`prompt` / `Get started` / `テストプロンプト` / `review` などのラベルが並ぶが、内容は判読できない。左下に「1-click prompts」のトグル、下端に「Change / Preview / Insert / esc Close」の操作案内が見える。

## Maccy の説明図 (クリップボードマネージャ) (`nefe4e4f4cded-1728329269-stvxqhjuypbfqujkiizzg5o2.md`)

> Source: `notes/images/nefe4e4f4cded-1728329269-stvx-qhj-uy-pbfqu-jki-iz-zg5-o2.png`

Maccy のポップアップ画面に、吹き出しで機能の説明を添えた図。

画面の内容

| 項目 | ショートカット |
| --- | --- |
| Hello! [手を振る絵文字] | Command X |
| This is Maccy. | Command 1 |
| Lightweight clipboard manager for Mac. [ノートPCの絵文字] | Command 2 |
| Search as you type. [虫眼鏡の絵文字] | Option Shift 3 |
| Open source. [歯車の絵文字] | Option 4 |
| No fluff! [顔の絵文字] | Command 5 |
| Clear | Option Command Delete |
| Preferences... | Command , |
| About | |
| Quit | Command Q |

検索欄のプレースホルダ: type to search...

周囲の注記

- Start typing to search
- Pin items with Option P
- Clear the copy history
- Customize the behavior
- Use shortcuts to select faster
- Select with Option Shift to remove formatting
- Select with Option to paste

## キー操作の置き換え図 (delete / esc / 左矢印) (`n58eeaac291f3.md`)

> Source: `notes/images/n58eeaac291f3.png`

紫の背景に、使わないキーと置き換え先のショートカットを 3 組並べた図。左のキーには赤いx印が重なる。

| 使わないキー | 置き換え先 |
| --- | --- |
| delete | Control + H |
| esc | Command + . |
| <- (左矢印) | Control + B |

置き換え先の 1 つ目のキーは `^` (Control) の記号、2 組目は `⌘` (Command) の記号で示される。

## Spotlight 検索 (karabiner-Elements) (`n58eeaac291f3-1726753431-osakpiwvxidmzf0kuqhnrcj2.md`)

> Source: `notes/images/n58eeaac291f3-1726753431-o-sakpiwvxid-mz-f0k-uqhn-rc-j2.png`

macOS の Spotlight 検索欄のスクリーンショット。

karabiner-Elements - Open

入力した `karabiner` に続けて `-Elements — Open` が補完され、その部分が選択状態で表示される。右端に Karabiner-Elements のアプリアイコンが並ぶ。

## Karabiner-Elements の Simple Modifications 画面 (`n58eeaac291f3-1726753875-gkx7tt0syzvqkcrn5jafbjan.md`)

> Source: `notes/images/n58eeaac291f3-1726753875-gk-x7t-t0sy-zvq-kc-rn5-jafbja-n.png`

Karabiner-Elements の設定画面のスクリーンショット。

左サイドバーの項目 (上から):

Simple Modifications (選択中) / Function Keys / Complex Modifications / Parameters / Devices / Virtual Keyboard / Profiles / UI / Update / Misc / Uninstall / Log / Expert / Quit, Restart

デバイス一覧:

- For all devices (選択中)
- Apple Internal Keyboard / Trackpad (Apple Inc.) [1452,638]
- TouchBarUserDevice (Apple Inc.) [1452,34304]

キーの割り当て:

| From key | To key |
| --- | --- |
| fn | caps_lock |
| caps_lock | left_control |
| left_control | left_option |
| left_option | fn |
| right_shift | grave_accent_and_tilde (`) |

一覧の下に「Add item」ボタン、各行の右端に削除ボタンがある。

## Karabiner-Elements のサイドバー (`n58eeaac291f3-1726753921-dpyzqd7nxvpwuu3o6astxb8c.md`)

> Source: `notes/images/n58eeaac291f3-1726753921-dp-yz-qd7nxv-pwu-u3-o6-ast-xb8c.png`

Karabiner-Elements のサイドバーだけを切り出したスクリーンショット。4 つの区切りに分かれる。

- Simple Modifications (青く選択中)
- Function Keys
- Complex Modifications
- Parameters
- Devices
- Virtual Keyboard
- Profiles
- UI
- Update
- Misc
- Uninstall
- Log
- Expert
- Quit, Restart

## Karabiner-Elements サイドバーの拡大 (2項目を強調) (`n58eeaac291f3-1726754145-mr7hrlovp8jiqvnlezdykcf6.md`)

> Source: `notes/images/n58eeaac291f3-1726754145-mr7-hrlovp8-jiqv-nl-ezd-ykcf6.png`

Karabiner-Elements のサイドバー上部を拡大したスクリーンショット。紫の帯で 2 項目が強調される。

- Simple Modifications (強調)
- Function Keys
- Complex Modifications (強調)
- Parameters

## Karabiner-Elements の Complex Modifications 画面 (ルールなし) (`n58eeaac291f3-1726754741-xqobjsm0twj4aihdts9kp3ge.md`)

> Source: `notes/images/n58eeaac291f3-1726754741-xqo-bjsm0-twj4a-ihdts9-kp3g-e.png`

Karabiner-Elements の設定画面のスクリーンショット。サイドバーで Complex Modifications が選択されている。

サイドバーの項目: Simple Modifications / Function Keys / Complex Modifications (選択中) / Parameters / Devices / Virtual Keyboard / Profiles / UI / Update / Misc / Uninstall / Log / Expert / Quit, Restart

右側の操作ボタン: Add predefined rule / Add your own rule

ルール一覧の領域は空で、登録済みのルールはない。

## Mac の JIS キーボード (control キーを強調) (`n799d0b7b8136-1718315577730-nygzimgpmx.md`)

> Source: `notes/images/n799d0b7b8136-1718315577730-nygz-img-pmx.png`

Apple の JIS 配列キーボード (Magic Keyboard) の俯瞰図。左側の `control` キーが青く強調される。

最上段: esc / F1 (輝度下) / F2 (輝度上) / F3 (Mission Control) / F4 (Spotlight) / F5 (音声入力) / F6 (おやすみモード) / F7 (巻き戻し) / F8 (再生・一時停止) / F9 (早送り) / F10 (消音) / F11 (音量下) / F12 (音量上) / ロック

数字段: 1 ぬ / 2 ふ / 3 あ / 4 う / 5 え / 6 お / 7 や / 8 ゆ / 9 よ / 0 わ / - ほ / ^ へ / ¥ / delete

上段: tab / Q た / W て / E い / R す / T か / Y ん / U な / I に / O ら / P せ / @ / [

中段: control (強調) / A ち / S と / D し / F は / G き / H く / J ま / K の / L り / ; れ / : け / ] む / return

下段: shift / Z っ / X さ / C そ / V ひ / B こ / N み / M も / , ね / . る / / め / ろ / shift

最下段: caps lock / option / command / 英数 / スペース / かな / command / fn / 矢印キー

## Mac の JIS キーボード (左 command キーを強調) (`n799d0b7b8136-1718316418869-mse9yaflnm.md`)

> Source: `notes/images/n799d0b7b8136-1718316418869-m-se9-ya-flnm.png`

Apple の JIS 配列キーボード (Magic Keyboard) の俯瞰図。最下段の左 `command` キーが青く強調される。

キー配列は `n799d0b7b8136_1718315577730-nygzImgPmx.png` と同一で、強調されるキーだけが異なる。

最上段: esc / F1 - F12 / ロック
数字段: 1 ぬ / 2 ふ / 3 あ / 4 う / 5 え / 6 お / 7 や / 8 ゆ / 9 よ / 0 わ / - ほ / ^ へ / ¥ / delete
上段: tab / Q た / W て / E い / R す / T か / Y ん / U な / I に / O ら / P せ / @ / [
中段: control / A ち / S と / D し / F は / G き / H く / J ま / K の / L り / ; れ / : け / ] む / return
下段: shift / Z っ / X さ / C そ / V ひ / B こ / N み / M も / , ね / . る / / め / ろ / shift
最下段: caps lock / option / command (強調) / 英数 / スペース / かな / command / fn / 矢印キー

## タッチタイピングの運指図 (US 配列) (`nef7f751f2af2-1718150445396-gd35sjjcfe.md`)

> Source: `notes/images/nef7f751f2af2-1718150445396-gd35s-jjc-fe.png`

US 配列キーボードのキーを指ごとに色分けし、下に両手のイラストを添えた図。同じ色のキーを同じ指で打つことを示す。

キー配列

- 最上段: esc / F1 - F12 / イジェクト
- 数字段: ` 1 2 3 4 5 6 7 8 9 0 - = / delete
- 上段: tab / Q W E R T Y U I O P [ ] \
- 中段: caps lock / A S D F G H J K L ; ' \ / enter
- 下段: shift / Z X C V B N M , . / / shift
- 最下段: ctrl / fn / alt / スペース / alt / ctrl / 矢印キー

指と色の対応 (左手)

| 指 | 色 | 担当キーの例 |
| --- | --- | --- |
| 小指 | 赤 | ` 1 Q A Z |
| 薬指 | 橙 | 2 W S X |
| 中指 | 緑 | 3 E D C |
| 人差し指 | 水色 | 4 5 R T F G V B |
| 親指 | 青 | スペース |

指と色の対応 (右手)

| 指 | 色 | 担当キーの例 |
| --- | --- | --- |
| 人差し指 | 水色 / 桃 | 6 7 Y U H J N M |
| 中指 | 緑 | 8 I K , |
| 薬指 | 橙 | 9 O L . |
| 小指 | 赤 | 0 - = P [ ] \ ; ' / |
| 親指 | 青 | スペース |

## タッチタイピングをおぼえよう (JIS 配列) (`nef7f751f2af2-1718150548894-qhnvqixe2n.md`)

> Source: `notes/images/nef7f751f2af2-1718150548894-qhn-vqix-e2-n.png`

タッチタイピングをおぼえよう

JIS 配列キーボードを指ごとに色分けし、下に両手のイラストを添えた図。中央の縦線で左手と右手の担当を分ける。

左手 <- | -> 右手

ホームポジションの説明:

キーボードの のついた場所が【ホームポジション】といって、指をのせる基本の位置です。

打ち終わるたびに、いつもここに指をもどすようにしましょう。

赤い枠で囲まれた中段のキー (A S D F G H J K L ; :) がホームポジションを示し、F と J に が付く。両手のイラストの各指先にも赤い が描かれる。

画像右上に © ひらがな.jp の表記とURL (http://hiragana.jp/tsukatu.html) が入る。

## ダイアクリティカルマークの入力ショートカット (Windows) (`jissen-eigo-screenshot-untitled-7.md`)

> Source: `notes/images/Jissen Eigo Screenshot_Untitled 7.png`
>
> 表の左端は画角で切れており、入力文字の先頭の一部が読めない。

| 入力文字 | ショートカット |
| --- | --- |
| [判読不能], è, ù, À, È, Ù | [Ctrl]と[Shift]を同時に押しながら``[`]([@]と同じキーです)``を打ち、次に打ちたい文字のキーを押す |
| [判読不能], É | [Ctrl]と[Shift]を同時に押しながら`[']([7]と同じキーです)`を打ち、次にe / Eのキーを押す |
| [判読不能], ê, î, û, ô, Â, Ê, [判読不能], Û, Ô | [Ctrl]を押しながら`[^](右上の方にあります)`を打ち、次に打ちたい文字のキーを押す |
| [判読不能], ï, ü, ÿ, Ë, Ï, Ü, [判読不能] | [Ctrl]を押しながら[:]を打ち、次に打ちたい文字のキーを押す |
| [判読不能]e, Œ | [Ctrl]と[Shift]を同時に押しながら[&]を打ち、次にo / Oを押す |
| [判読不能], Ç | [Ctrl]を押しながら[,]を打ち、次にc / Cのキーを押す |

## PowerPoint のリボン (キーヒント表示) (`n81dd38664d92.md`)

> Source: `notes/images/n81dd38664d92.png`

PowerPoint のリボンを Alt キーで操作した状態のスクリーンショット。タブ名の下にキーヒントが表示される。

| タブ | キーヒント |
| --- | --- |
| Home | H |
| Insert | N |
| Draw | JI |
| Design | G |
| Transitions | K |

Insert タブが選択中で、下線と赤い線で示される。

リボン内のボタン: New Slide / Table / Pictures / Screenshot / Cameo

左下にスライド 1 のサムネイルが見える。

## ウィンドウのシステムメニュー (ブラウザ) (`n862d294698fe-1721933868534-qesnifyezj.md`)

> Source: `notes/images/n862d294698fe-1721933868534-qesn-ify-ezj.png`

Windows のタイトルバーを右クリックしたときに出るメニューのスクリーンショット。上部 3 項目は淡色表示で選択できない。

| 項目 | ショートカット |
| --- | --- |
| 元のサイズに戻す(R) | |
| 移動(M) | |
| サイズ変更(S) | |
| 最小化(N) | |
| 最大化(X) | |
| 新しいタブ(T) | Ctrl+T |
| 閉じたタブを開く(R) | Ctrl+Shift+T |
| すべてのタブをブックマークに追加... | Ctrl+Shift+D |
| ウィンドウに名前を付ける(W)... | |
| タスク マネージャ(I) | Shift+Esc |
| 閉じる(C) | Alt+F4 |

## Amazon のロゴ (`n69633fbffa0e.md`)

> Source: `notes/images/n69633fbffa0e.png`

紺色の背景に Amazon のロゴ。

amazon

文字の下に橙色の矢印 (a から z へ向かう曲線) が置かれる。

## YouTube のロゴ (`neae9cf0eddad.md`)

> Source: `notes/images/neae9cf0eddad.png`

白背景に YouTube のロゴ。赤い角丸四角に白い再生三角のマークと、黒い文字。

YouTube
