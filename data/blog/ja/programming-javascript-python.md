---
title: 'プログラミング: JavaScript・Python・開発ツール (画像の書き起こし)'
genre: programming
---

## ECMAScript 誕生の経緯 (図解) (`external-screenshot-2024-08-31-at-20-44-09.md`)

> Source: `notes/images/external-screenshot-2024-08-31-at-20-44-09.png`

| ブラウザ | 実装 |
| --- | --- |
| Netscape Navigator | JavaScript |
| Internet Explorer | JScript |

両者の間には「非互換」と記した双方向矢印が置かれ、下向きの矢印に続けて次の注記がある。

仕様を統一するため ECMAScript が誕生

## Node.js インストール手段の一覧 (スクリーンショット) (`install-node-js-screenshot-2024-09-18-at-21-12-12.md`)

> Source: `notes/images/install-node-js-screenshot-2024-09-18-at-21-12-12.png`

暗い背景に縦並びの項目一覧。各項目にアイコンが付く。

nvm
fnm
Brew
Chocolatey
Docker

Chocolatey のみ文字色が灰色で、他より薄く表示される。

## オブジェクトとプロパティの概念図 (`opration-of-data-collection-untitled.md`)

> Source: `notes/images/opration-of-data-collection-untitled.png`

箱を 3 つ並べて、ヒトをオブジェクトに見立てた図。

| プロパティ | 値 |
| --- | --- |
| 名前 | 田中 |
| 性別 | 男 |
| 年齢 | 25 |

図の下のラベル: ヒト ( = オブジェクト)
右側の注記: プロパティ (「年齢」の箱を指す矢印)

## `object.md`

### コンソールに展開したオブジェクト (初期状態)

> Source: `notes/images/object-screenshot-2024-09-01-at-17-56-01.png`

ブラウザの開発者ツールでオブジェクトを展開した表示のスクリーンショット。

```
{myKey1: 'myValue1', myKey2: 'myValue2', myKey3: 'myValue3'}
  myKey1: "myValue1"
  myKey2: "myValue2"
  myKey3: "myValue3"
```


---

### コンソールに展開したオブジェクト (値を更新した後)

> Source: `notes/images/object-screenshot-2024-09-01-at-18-06-24.png`

ブラウザの開発者ツールでオブジェクトを展開した表示のスクリーンショット。`myKey1` の値だけが `newValue1` に変わっている。

```
{myKey1: 'newValue1', myKey2: 'myValue2', myKey3: 'myValue3'}
  myKey1: "newValue1"
  myKey2: "myValue2"
  myKey3: "myValue3"
```


---

### コンソールに展開したオブジェクト (キーを追加した後)

> Source: `notes/images/object-screenshot-2024-09-01-at-18-07-29.png`

ブラウザの開発者ツールでオブジェクトを展開した表示のスクリーンショット。`newKey` が末尾に追加されている。

```
{myKey1: 'myValue1', myKey2: 'myValue2', myKey3: 'myValue3', newKey: 'newValue'}
  myKey1: "myValue1"
  myKey2: "myValue2"
  myKey3: "myValue3"
  newKey: "newValue"
```


---

### Column: オブジェクトのメモリ空間イメージ

> Source: `notes/images/object-screenshot-2024-09-01-at-18-13-16.png`

Column　オブジェクトのメモリ空間イメージ

たとえば、人に関する値を管理する person オブジェクトを、次のように定義してメモリ空間上のイメージについて確認してみましょう (図3.B)。

名前と年齢を持ったオブジェクト

```javascript
let person = { name: "太郎", age: 18 };
```

図3.B　オブジェクトのメモリ空間イメージ

図の内容:

- 変数 `person` (7番地) の中身は「3番地」。吹き出し: 変数personはオブジェクトへの参照を保持している
- `person` から 3 番地のオブジェクトへ「参照」の矢印
- オブジェクト (3番地) は 2 つのプロパティを持つ
  - `name` (1番地) の中身は「4番地」。4番地へ「参照」の矢印
  - `age` (2番地) の中身は「5番地」。5番地へ「参照」の矢印
- メモリ空間側
  - 4番地: "太郎"
  - 5番地: 18
  - 6番地: (空欄)
  - 以降は縦の点で省略

図3.Bのように、オブジェクトが持つ各プロパティ (name や age) は、その値への参照を保持しています。こうしてみると、オブジェクトは変数 (プロパティ) を管理する入れ物のようなものです。そのため、オブジェクトのプロパティに対して値を設定する際や、値の再代入を行う際は、変数に値を設定するときと同じ考え方を適用できます。


---

### コンソール出力 (myValue1 が2行)

> Source: `notes/images/object-screenshot-2024-09-01-at-18-26-14.png`

コンソールの出力を切り出したスクリーンショット。同じ値が 2 行続く。

```
myValue1
myValue1
```


---

### コンソール出力 (undefined が2行)

> Source: `notes/images/object-screenshot-2024-09-01-at-18-38-55.png`

コンソールの出力を切り出したスクリーンショット。淡色の文字で同じ値が 2 行続く。

```
undefined
undefined
```


---

### コンソールに展開したオブジェクト (キーを削除した後)

> Source: `notes/images/object-screenshot-2024-09-01-at-18-39-31.png`

ブラウザの開発者ツールでオブジェクトを展開した表示のスクリーンショット。`myKey1` が削除され、残り 2 つのキーだけが並ぶ。

```
{myKey2: 'myValue2', myKey3: 'myValue3'}
  myKey2: "myValue2"
  myKey3: "myValue3"
```

## 表3.7 明示的な型変換 (`wrapper-object-img-3730.md`)

> Source: `notes/images/wrapper-object-img-3730.jpeg`

表3.7　明示的な型変換

| 関数 | 用途 | 例 | 結果 |
| --- | --- | --- | --- |
| Number( 値 ) | 数値へ変換する | Number( "1" ) | 1 |
| Number( 値 ) | 数値へ変換する | Number( "hello" ) | NaN |
| Number( 値 ) | 数値へ変換する | Number( true ) | 1 |
| Number( 値 ) | 数値へ変換する | Number( false ) | 0 |
| Boolean( 値 ) | 真偽値へ変換する | Boolean(1) | true |
| Boolean( 値 ) | 真偽値へ変換する | Boolean(0) | false |
| String( 値 ) | 文字列へ変換する | String(1) | "1" |
| String( 値 ) | 文字列へ変換する | String(true) | "true" |
| BigInt( 値 ) | BigInt型へ変換する | BigInt("20") | 20n |
| BigInt( 値 ) | BigInt型へ変換する | BigInt(true) | 1n |

## シンボル型が導入された理由 (書籍の本文) (`symbol-screenshot-2024-09-01-at-17-21-48.md`)

> Source: `notes/images/symbol-screenshot-2024-09-01-at-17-21-48.png`

[前文からの続き] を採用したとしても、これまで様々な開発者が記述してきた JavaScript コードと新しいプロパティ名が重複する、という危険性があります。

これを回避するために、ES6 でシンボルというデータ型が導入されました。シンボルは決して他の値と重複しないように作られているため、JavaScript エンジンが提供するオブジェクトの新機能は、このシンボル型を使って実装されています。こうすることで、既存の JavaScript コードを壊すことなく、新しい機能を追加できるようになっています。

そのため、シンボルを一般の開発者が使う機会はほとんどありません。シンボルは一般の開発者向けというよりも、JavaScript エンジンが新しい機能を追加するときに既存の機能を壊さないためのデータ型と覚えておいてください。

最後の強調部分は本文中で青字で示される。

## エキスパートに訊く: なぜシンボル型はできたのか (`symbol-screenshot-2024-09-01-at-17-22-09.md`)

> Source: `notes/images/symbol-screenshot-2024-09-01-at-17-22-09.png`

エキスパートに訊く

Q: シンボルの用途がよくわかりません。なぜシンボル型はできたのでしょうか。

A: 一般的に、プログラミング言語は時代に沿って機能が追加されていきます。JavaScript も例外ではなく、年々機能が追加されています。つまり、バージョン A ではなかったオブジェクトのプロパティが、最新のバージョン B で追加されるといったことがあります。このときに何が起こるか考えてみましょう。

たとえば、あなたがバージョン A の JavaScript を使って、Object.iterator というプロパティとそのメソッドを自前で定義していたとします。それが突然、次バージョン B の JavaScript の言語仕様に Object.iterator が機能追加されたらどうでしょう。あなたは、これまで自分のプログラムの中で使っていた Object.iterator というプロパティ名を別の名称に変更する必要があります (図3.12)。

図3.12　シンボルがない場合

図の内容:

- 横軸に「バージョンA」と「バージョンB」の 2 時点を取る
- ECMAScriptの仕様の帯
  - バージョンA: Object.iteratorは未定義
  - バージョンB: Object.iteratorをブラウザの機能として追加することが決定!!
- 開発者のコードの帯
  - バージョンA: コード内で独自のObject.iteratorで使用
  - バージョンB: コード改修が発生!!

これは極めて非合理的です。プログラミング言語によっては開発者は `__` から始まる名前を使用不可という決まりがありますが、JavaScript の場合にはそういった決まりがないまま利用されてきた経緯があります。そのため、JavaScript の言語仕様にオブジェクトの基本機能が新たに追加される場合、どんなに特殊なプロパティ名 [以降は次ページへ続く]

## メモリ空間と null 参照の図 (`null-screenshot-2024-09-01-at-17-12-34.md`)

> Source: `notes/images/null-screenshot-2024-09-01-at-17-12-34.png`

見出し: メモリ空間

変数と番地の対応を示す図。

左側の変数:

- `hello` (1番地) の中身は「3番地」
- `greeting` (2番地) の中身は「(空)」

`hello` から右側の 3 番地へ「参照」と書かれた矢印が伸びる。

右側のメモリ:

- 3番地: "こんにちは"
- 4番地: (空欄)
- 5番地: (空欄)
- 以降は縦の点で省略

`greeting` からの吹き出し: nullの場合

## アロー関数の制約 (MDN のスクリーンショット) (`defining-functions-processings-1000005997.md`)

> Source: `notes/images/defining functions(processings)_1000005997.png`

- アロー関数自身には `this`、`arguments`、`super` へのバインドがないので、メソッドとして使用することはできません。
- アロー関数はコンストラクターとして使用することはできません。 `new` をつけて呼び出すと `TypeError` が発生します。 `new.target` キーワードにアクセスすることもできません。
- アロー関数は本体内で `yield` を使用することができず、ジェネレーター関数として作成することもできません。

## ラベル付きブロックと break (JavaScript) (`break-continue-screenshot-2024-09-04-at-6-01-27.md`)

> Source: `notes/images/break-continue-screenshot-2024-09-04-at-6-01-27.png`

```javascript
block: {
  const rand = Math.random();
  if( rand > 0.5 ) {
    break block;
  }
  console.log( "0.5 より大きいときはスキップされます。" );
}
console.log( "block の後続処理です。" );
```

## 図10.2 ブラウザの位置と大きさ (`window-1000011484.md`)

> Source: `notes/images/window-1000011484.png`

図10.2　ブラウザの位置と大きさ

PC のディスプレイ上にブラウザウィンドウを置き、各プロパティが測る範囲を矢印で示した図。

図中のラベル

- PCのディスプレイ (最も外側の枠)
- ブラウザ画面外の画面に表示されていないWebページ全体 (ディスプレイ内側の破線の枠)
- ブラウザ画面内のWebページの領域 (ウィンドウ内側)

寸法の矢印

| ラベル | 測る範囲 |
| --- | --- |
| pageYOffset / scrollY | Webページ全体の上端からブラウザ画面の上端まで |
| screenTop / screenY | ディスプレイの上端からブラウザウィンドウの上端まで |
| pageXOffset / scrollX | Webページ全体の左端からブラウザ画面の左端まで |
| screenLeft / screenX | ディスプレイの左端からブラウザウィンドウの左端まで |
| innerWidth | ブラウザ画面内の横幅 |
| innerHeight | ブラウザ画面内の高さ |
| outerHeight | ツールバーを含むブラウザ全体の高さ |

## 表10.2 Window オブジェクトの代表的なプロパティ (`window-1000011485.md`)

> Source: `notes/images/window-1000011485.png`

表10.2　Windowオブジェクトの代表的なプロパティ

| プロパティ | 説明 |
| --- | --- |
| innerWidth | ブラウザウィンドウの内側境界の横幅を返す。これには、スクロールバーを含む |
| innerHeight | ブラウザウィンドウの内側境界の高さを返す。これには、スクロールバーを含む |
| outerWidth | スクロールバーを含めたブラウザ全体の外側境界の横幅を返す。これには、サイドバーやウィンドウの操作部分、ウィンドウをリサイズする境界やハンドルを含む。基本的には、ブラウザの外側境界は必要ないため、ブラウザウィンドウの横幅を取得するときには innerWidth を使用する |
| outerHeight | スクロールバー、ツールバーを含めたブラウザ全体の外側境界の高さを返す |
| pageXOffset / scrollX | Webページの水平方向へのスクロール量をピクセル数で返す。つまり、Webページが水平方向にスクロール可能なとき、ページの左端からどれだけスクロールしたかを取得できる |
| pageYOffset / scrollY | Webページの垂直方向のスクロール量をピクセル数で返す。つまり、Webページの一番上からどれだけスクロールしたかを取得できる |
| screenLeft / screenX | ディスプレイの左端からブラウザウィンドウの左端までをピクセル数で返す |
| screenTop / screenY | ディスプレイの上端からブラウザウィンドウの上端までをピクセル数で返す |
| self | Windowオブジェクトのエイリアス |
| frames | window内の iframe を配列風 (array-like) オブジェクトとして返す |
| parent | 現在の window の親の Window オブジェクトを返す。iframe などのサブ window で使用する |
| top | ウィンドウの階層での最上位の Window オブジェクトを返す |
| undefined | 未定義であることを意味する Undefined 型の値 |

outerWidth の説明の末尾「ブラウザウィンドウの横幅を取得するときには innerWidth を使用する」は青字で強調される。

## スレッドとは (図13.1) (`sync-async-screenshot-2024-10-11-at-4-17-25-am.md`)

> Source: `notes/images/sync-async-screenshot-2024-10-11-at-4-17-25-am.png`

スレッドとは、プログラムの開始から終了までの一連の処理の流れのことです。JavaScript のコードは JavaScript エンジンによって1行ずつ実行されていきますが、その処理の開始から終了までを一本の糸のように表すことができることを「1つのスレッドでコードが実行されている」と表現します (図13.1)。

図の左側のプログラム

```javascript
console.log( "処理A" );

if( true ) {
    console.log( "処理B" );
} else {
    console.log( "処理C" );
}

console.log( "処理D" );
```

図の右側のフローチャート

```mermaid
flowchart TD
  S["開始"] --> A["処理A"]
  A --> IF{"if文"}
  IF -->|true| B["処理B"]
  IF -->|false| C["処理C"]
  B --> D["処理D"]
  C --> D
  D --> E["終了"]
```

吹き出し: スレッド　プログラムの実行の流れは一本の糸のように表すことができる

## メインスレッドとシングルスレッド (`sync-async-screenshot-2024-10-11-at-4-18-00-am.md`)

> Source: `notes/images/sync-async-screenshot-2024-10-11-at-4-18-00-am.png`

ブラウザ上で JavaScript のコードが実行されるスレッドは、メインスレッドと呼びます。メインスレッドは、あくまで1つのスレッド (シングルスレッド) のため、並列してコードを実行することはありません。

「メインスレッド」と「シングルスレッド」は本文中で青字で示される。

## メインスレッドの実行順序とマルチスレッド (`sync-async-screenshot-2024-10-11-at-4-18-45-am.md`)

> Source: `notes/images/sync-async-screenshot-2024-10-11-at-4-18-45-am.png`

そのため、メインスレッド上で JavaScript のコードが実行される場合には、必ず実行中の処理の完了を待ってから次の処理が実行されるという決まりがあります (図13.2)。また、1つの処理を複数のスレッドに分けて実行することをマルチスレッドと呼びます。マルチスレッドは並列処理とも呼ばれ、C/C++ や Java などのプログラミング言語で記述できます。

「実行中の処理の完了を待ってから次の処理が実行される」「マルチスレッド」「並列処理」は本文中で青字で示される。

## Vite のコンパイルエラー画面の読み方 (`nb2295eea703f-1717856801655-fror5ltlsd.md`)

> Source: `notes/images/nb2295eea703f-1717856801655-f-ror5l-tlsd.png`

ターミナルに出たエラーメッセージのスクリーンショットに、緑の帯で注釈を重ねた画像。

エラー出力

```
[plugin:vite-plugin-svelte] /Users/yunaimatsu/yunai-hp/src/routes/about/+pag[以降は画面外]

/Users/yunaimatsu/yunai-hp/src/routes/about/+page.svelte:10:11
 8 |
 9 |      <div class="info"
10 |          <p class="info-key">学部生(2022.4-)</p>
   |          ^
11 |          <p class="info-value">大阪大学<wbr>外国語学部</p>
12 |          <p class="info-sub">外国語学科スペイン語専攻 B3</p>

CompileError: Attributes need to be unique
```

注釈

- (以上)エラーが起きたページ(+page.svelte)と位置(10行目の11文字目)
- ^という記号でエラーが起きてる箇所を指している
- <-エラーの内容を簡潔に書いてくれる

## インデント強制の利点 (スライドの一部) (`orthography-2d7697eb-2e66-48a1-80a8-ed3d8aee6ac7.md`)

> Source: `notes/images/orthography-2-d7697-eb-2-e66-48-a1-80-a8-ed3-d8-aee6-ac7.jpeg`

- インデント(字下げ)をルールによって強制するので、だれが書いてもわかりやすいコードになる。
- チームで開発を行うとき、統一性のあるコードを書くことが出来る。

## ファイルの open と close (Python の書式) (`os-manipulation-info-untitled.md`)

> Source: `notes/images/OS manipulation -info_Untitled.png`

変数 = open(ファイルのパス)

変数.close()

## python-pptx ドキュメントの目次 (Shapes / placeholders) (`pptx-python-py-untitled-2.md`)

> Source: `notes/images/pptx-python -py_Untitled 2.png`

箇条書きを切り出したスクリーンショット。

- Understanding Shapes
- Working with AutoShapes
- Understanding placeholders
- Working with placeholders

## python-pptx ドキュメントの目次 (placeholders から Notes Slides まで) (`pptx-python-py-untitled-3.md`)

> Source: `notes/images/pptx-python -py_Untitled 3.png`

箇条書きを切り出したスクリーンショット。

- Working with placeholders
- Working with text
- Working with charts
- Working with tables
- Working with Notes Slides

## ライセンス選択の一覧 (スクリーンショット) (`unttleddd.md`)

> Source: `notes/images/unttleddd.png`

リポジトリ作成時などに表示されるライセンス選択の一覧。先頭の項目が選択状態で強調される。

- Apache License 2.0 (選択中)
- GNU General Public License v3.0
- MIT License
- BSD 2-Clause "Simplified" License
- BSD 3-Clause "New" or "Revised" License
- Boost Software License 1.0
- Creative Commons Zero v1.0 Universal
- Eclipse Public License 2.0

一覧は画像下端で続く。
