---
title: CSSの`display`プロパティの完全ガイド
genre: web
---

`display`プロパティは**2つの側面**を決定します：
1. **外側の振る舞い**（要素自身がどう配置されるか）
2. **内側のレイアウト方式**（子要素をどう配置するか）

---

## 1 基礎：ブロックレベルとインラインの違い

### ブロックレベル要素（Block-level）

**視覚イメージ:**
```
┌─────────────────────────────┐
│ ブロックレベル要素1          │ ← 親の幅100%を占める
└─────────────────────────────┘
┌─────────────────────────────┐
│ ブロックレベル要素2          │ ← 必ず改行される
└─────────────────────────────┘
```

**特徴:**
- 改行される（前後に必ず改行が入る）
- デフォルトで親要素の幅100%を占める
- OK `width`/`height`指定可能
- OK `margin`/`padding`が全方向で効く

**デフォルトでブロックレベルの要素:**
```html
<div>, <p>, <h1>-<h6>, <ul>, <ol>, <li>,
<section>, <article>, <header>, <footer>
```

### インライン要素（Inline）

**視覚イメージ:**
```
これは文章です。<span>インライン要素</span>は<a>行内</a>に配置されます。
```

**特徴:**
- 改行されない（文章の流れの中に配置）
- コンテンツ分の幅・高さのみ占める
- NG `width`/`height`が効かない
- `margin`/`padding`は左右のみ効く（上下は効かない）

**デフォルトでインラインの要素:**
```html
<span>, <a>, <strong>, <em>, <img>, <input>, <label>
```

### インラインブロック要素（Inline-block）

**視覚イメージ:**
```
文章の流れに [インラインブロック] と [もう一つ] が並びます
```

**特徴（両方のいいとこ取り）:**
- 改行されない（インラインのように行内配置）
- OK `width`/`height`が効く（ブロックのようにサイズ指定可能）
- OK `margin`/`padding`が全方向で効く

### 比較表

| 特性 | ブロックレベル | インライン | インラインブロック |
|------|--------------|-----------|------------------|
| **改行** | される | されない | されない |
| **デフォルト幅** | 親の100% | コンテンツ分 | コンテンツ分 |
| **width/height** | OK 効く | NG 効かない | OK 効く |
| **margin上下** | OK 効く | NG 効かない | OK 効く |
| **margin左右** | OK 効く | OK 効く | OK 効く |
| **padding上下** | OK 効く | ^ 見た目は変わるが、レイアウトに影響しない | OK 効く |
| **padding左右** | OK 効く | OK 効く | OK 効く |

---

## 2 要素の分類（MECE階層構造）

### レベル1：要素の存在性
```
display値
├─ 表示される要素
│  └─ (下記のレベル2へ)
└─ 表示されない要素
   └─ none（DOM上は存在、レンダリングしない）
```

### レベル2：ボックスの種類（外側の振る舞い）
```
表示される要素
├─ ブロックレベル (block-level)
│  ├─ block
│  ├─ flex
│  ├─ grid
│  ├─ table
│  └─ list-item
│
└─ インラインレベル (inline-level)
   ├─ inline
   ├─ inline-block
   ├─ inline-flex
   ├─ inline-grid
   └─ inline-table
```

**ブロックレベル要素の特徴:**
- 新しい行から始まる
- 親要素の幅100%を占める
- width/height指定可能

**インラインレベル要素の特徴:**
- 行内に配置される
- コンテンツ幅のみ占める
- width/height指定不可（inline-block除く）

### レベル3：内側のレイアウト方式

```
内部レイアウト
├─ フローレイアウト（通常フロー）
│  ├─ block → 子要素は縦に並ぶ
│  ├─ inline → 子要素は横に並ぶ
│  └─ inline-block → 子要素は横に並ぶ
│
├─ Flexboxレイアウト
│  ├─ flex → 1次元レイアウト（主軸方向）
│  └─ inline-flex → 同上（要素自体はインライン）
│
├─ Gridレイアウト
│  ├─ grid → 2次元レイアウト（行×列）
│  └─ inline-grid → 同上（要素自体はインライン）
│
└─ テーブルレイアウト
   ├─ table → テーブル構造
   ├─ inline-table → 同上（要素自体はインライン）
   ├─ table-row → <tr>のような振る舞い
   ├─ table-cell → <td>のような振る舞い
   └─ その他（table-header-group等）
```

## 3 完全な分類図（MECE）

```
display プロパティ
│
├─【A】表示制御
│   ├─ none（非表示）
│   └─ contents（ボックス自体を消し、子要素のみ表示）
│
├─【B】外側の振る舞い × 内側のレイアウト
│   │
│   ├─ ブロックレベル要素
│   │   ├─ block（フロー）
│   │   ├─ flex（Flexbox）
│   │   ├─ grid（Grid）
│   │   ├─ table（テーブル）
│   │   ├─ flow-root（新BFC生成）
│   │   └─ list-item（リスト）
│   │
│   └─ インラインレベル要素
│       ├─ inline（フロー、width/height無効）
│       ├─ inline-block（ブロックコンテナ、width/height有効）
│       ├─ inline-flex（Flexbox）
│       ├─ inline-grid（Grid）
│       └─ inline-table（テーブル）
│
└─【C】テーブル内部要素（特殊）
    ├─ table-row（行）
    ├─ table-cell（セル）
    ├─ table-column（列）
    ├─ table-row-group（<tbody>）
    ├─ table-header-group（<thead>）
    ├─ table-footer-group（<tfoot>）
    └─ table-caption（キャプション）
```

## 4 実用的な判断フロー

```
何を実現したいか？
│
├─ 要素を消したい → none
│
├─ 1次元の配置（横並び/縦並び）→ flex / inline-flex
│
├─ 2次元の配置（行と列）→ grid / inline-grid
│
├─ 普通の文章フロー
│   ├─ 改行して表示 → block
│   └─ 行内に表示
│       ├─ width/height不要 → inline
│       └─ width/height必要 → inline-block
│
└─ テーブル構造 → table系
```

---

## 5 実例で理解する

### 5.1 基本の3タイプの比較

```html
<!DOCTYPE html>
<html>
<head>
<style>
  .block {
    display: block;
    width: 200px;
    height: 50px;
    background: lightblue;
    margin: 10px 0;
  }

  .inline {
    display: inline;
    width: 200px;  /* ❌ 効かない！ */
    height: 50px;  /* ❌ 効かない！ */
    background: lightcoral;
    margin: 10px 0; /* ❌ 上下margin効かない！ */
  }

  .inline-block {
    display: inline-block;
    width: 200px;
    height: 50px;
    background: lightgreen;
    margin: 10px;
  }
</style>
</head>
<body>
  <!-- ブロックレベル -->
  <div class="block">ブロック1</div>
  <div class="block">ブロック2</div>

  <!-- インライン -->
  <span class="inline">インライン1</span>
  <span class="inline">インライン2</span>

  <!-- インラインブロック -->
  <span class="inline-block">インラインブロック1</span>
  <span class="inline-block">インラインブロック2</span>
</body>
</html>
```

**レンダリング結果:**
```
┌─────────────────────────────┐
│ ブロック1                    │
└─────────────────────────────┘
┌─────────────────────────────┐
│ ブロック2                    │
└─────────────────────────────┘

インライン1インライン2

┌──────────┐ ┌──────────┐
│インライン│ │インライン│
│ブロック1 │ │ブロック2 │
└──────────┘ └──────────┘
```

### 5.2 Flexbox vs Grid の使い分け

```html
<!-- Flexbox: 1次元レイアウト（横並びまたは縦並び） -->
<div style="display: flex; gap: 10px;">
  <div>アイテム1</div>
  <div>アイテム2</div>
  <div>アイテム3</div>
</div>

<!-- Grid: 2次元レイアウト（行と列） -->
<div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 10px;">
  <div>アイテム1</div>
  <div>アイテム2</div>
  <div>アイテム3</div>
  <div>アイテム4</div>
  <div>アイテム5</div>
  <div>アイテム6</div>
</div>
```

### 5.3 inline-flex vs flex の違い

```html
<style>
  .container {
    background: #f0f0f0;
    padding: 10px;
  }
</style>

<!-- flex: コンテナ自体がブロックレベル（改行される） -->
<div class="container" style="display: flex;">
  <div>Item 1</div>
  <div>Item 2</div>
</div>
<div class="container" style="display: flex;">
  <div>Item 3</div>
  <div>Item 4</div>
</div>

<!-- inline-flex: コンテナ自体がインライン（横に並ぶ） -->
<div class="container" style="display: inline-flex;">
  <div>Item 1</div>
  <div>Item 2</div>
</div>
<div class="container" style="display: inline-flex;">
  <div>Item 3</div>
  <div>Item 4</div>
</div>
```

**結果:**
```
flex の場合:
┌────────────────┐
│ Item 1  Item 2 │
└────────────────┘
┌────────────────┐
│ Item 3  Item 4 │
└────────────────┘

inline-flex の場合:
┌────────────────┐ ┌────────────────┐
│ Item 1  Item 2 │ │ Item 3  Item 4 │
└────────────────┘ └────────────────┘
```

---

## 6 よくあるユースケース

### ナビゲーションメニュー（横並び）
```css
nav {
  display: flex;
  gap: 20px;
}
```

### カードグリッド（レスポンシブ）
```css
.card-container {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
}
```

### ボタンを横並びにしたい
```css
.button-group {
  display: flex;
  gap: 10px;
}
```

### 文章中の強調テキスト
```css
.highlight {
  display: inline; /* デフォルトだがあえて明示 */
  background: yellow;
}
```

### 文章中のアイコンにサイズ指定したい
```css
.icon {
  display: inline-block; /* width/heightを効かせるため */
  width: 20px;
  height: 20px;
}
```

---

## 7 まとめ

### 7.1 `display`プロパティの本質

`display`プロパティは以下を**MECE（漏れなく重複なく）**に制御：

1. **表示の有無**（none / 表示）
2. **外側の振る舞い**（block-level / inline-level）
3. **内側のレイアウト方式**（flow / flex / grid / table）

この3つの軸の組み合わせで、すべての`display`値を説明できます。

### 7.2 最もよく使う値（頻度順）

```css
display: block;         /* ブロック要素に変換 */
display: flex;          /* Flexboxコンテナ */
display: inline-block;  /* インラインだけどサイズ指定可能 */
display: grid;          /* Gridコンテナ */
display: none;          /* 非表示 */
display: inline;        /* インライン要素に変換 */
display: inline-flex;   /* インライン配置のFlexboxコンテナ */
```

### 7.3 選択のポイント

| やりたいこと | 使うべき値 |
|------------|-----------|
| 要素を非表示にしたい | `none` |
| 横並びレイアウト | `flex` |
| グリッドレイアウト | `grid` |
| ブロック要素にしたい | `block` |
| インライン要素にしたい | `inline` |
| インラインだけどサイズ指定したい | `inline-block` |
| Flexコンテナを横並びにしたい | `inline-flex` |

### 7.4 覚えておくべき重要な違い

**`display: none` vs `visibility: hidden`**
- `display: none`: 要素が存在しないかのようにレイアウトから完全に削除
- `visibility: hidden`: 見えないだけで、スペースは確保される

**`flex` vs `inline-flex`**
- `flex`: コンテナ自体がブロックレベル（改行される）
- `inline-flex`: コンテナ自体がインライン（横に並ぶ）

**`grid` vs `inline-grid`**
- `grid`: コンテナ自体がブロックレベル（改行される）
- `inline-grid`: コンテナ自体がインライン（横に並ぶ）

### 7.5 モダンなフロントエンド開発での推奨

**推奨される使い方:**
- レイアウトには `flex` または `grid` を使う
- `float` や `position` でのレイアウトは避ける（特定用途のみ）
- `inline-block` はアイコンなど小さな要素に限定

**避けるべき古い手法:**
- `float: left` でのレイアウト -> `flex` または `grid` を使う
- `display: table` でのレイアウト -> `grid` を使う

---

## 参考リンク

- [MDN: display](https://developer.mozilla.org/ja/docs/Web/CSS/display)
- [CSS Display Module Level 3](https://www.w3.org/TR/css-display-3/)
- [A Complete Guide to Flexbox](https://css-tricks.com/snippets/css/a-guide-to-flexbox/)
- [A Complete Guide to Grid](https://css-tricks.com/snippets/css/complete-guide-grid/)

---

## Display Module Classification (補足)

# 文章の流れに載せるなら`inline`
```css
.box {
    display: inline;
}
```
# 文章から独立させるなら`block`
```css
.box {
    display: block;
}
```

```css
display: flow;
display: flow-root;
display: table;
display: flex;
display: grid;
display: ruby;
display: block flow;
display: inline table;
display: list-item;
display: list-item block
display: list-item inline;
display: list-item flow;
display: list-item flow-root;
display: list-item block flow;
display: list-item block flow-root;
display: flow list-item block;
display: table-row-group;
display: table-header-group;
display: table-footer-group
display: table-row;
display: table-cell;
display: table-column-group;
display: table-column;
display: table-caption;
display: ruby-base;
display: ruby-text;
display: ruby-base-container;
display: ruby-text-container;
display: contents;
display: none;
display: inline-block;
display: inline-table;
display: inline-flex;
display: inline-grid;
```

# Display-legacy
```css:style.css
.box {
    display: inline-block;
    display: inline-table;
    display: inline-flex;
    display: inline-grid;
}
```
# ほとんど使わない表示形式
a block element if it stands alone, but as an inline element if it is immediately followed by another block element
```css:style.css
.box {
    display: run-in;
}
```
|条件|`run-in`ディスプレイの結果|
|---|---|
|blockboxを内包|ブロックボックスになる|
|blockboxが後続|ブロックボックスの最初のインラインボックス|
|inlineboxが後続|ブロックボックス|

# Modules
## Display-outside
## Display-inside
## Display-outside & Display-inside
## Display-listitem
## Display-internal
## Display-box
## Display-legacy

## 【永久保存版】フレキシブルボックス

```yaml
emoji: "🎃"
type: "tech" # tech: 技術記事 / idea: アイデア
topics: []
published: false
```

# FlexBoxを使ってデザインをする３STEP
1.HTMLを作る
2. フレキシブルボックスの枠組みを作る
3. 枠組みに嵌めていくアイテムを作る
# HTMLを作る
HTMLがなければ何も始まりません。

```html
<div class="container">
    <div class="box">Item1</div>
    <div class="box">Item2</div>
    <div class="box">Item3</div>
</div>
```

# 骨組みを作る
## 1.Flex Boxを有効にする
```css
.container {
    display: flex;
}
```
### 2 アイテムを並べる順番と折り返しに関する設定をする
「フレキシブル」モードを有効にしただけなので、何も変わりません。
## 2 「アイテムの並び順」と「折り返し方向」を設定をする
2.1. 方向と折り返しを個別に設定する。
2.1. 方向と折り返しを個別に設定する。
```css
```css
.container {
.container {
    flex-direction: (row, row-reverse, column, column-reverse);
    flex-direction: (row, row-reverse, column, column-reverse);　/* 
    flex-wrap: (nowrap, wrap, wrap-reverse);
    flex-wrap: (nowrap, wrap, wrap-reverse);
}
}
```
```
2.2. 方向と折り返しを纏めて設定する。
2.2. 方向と折り返しを纏めて設定する。
```css
```css
.container {
.container {
    flex-flow: (row, row-reverse, column, column-reverse) (nowrap, wrap, wrap-reverse);
    flex-flow: (row, row-reverse, column, column-reverse) (nowrap, wrap, wrap-reverse);
}
}
```
```
### 3 コンテナの中で配置する
### 3 コンテナの中で配置する
#### 3.1 コンテナの中の全てのアイテムを統一的に並べる
#### 3.1 コンテナの中の全てのアイテムを統一的に並べる
```css
```css
.item {
.item {
    /* 横・縦で分けて設定する */
    /* 横・縦で分けて設定する */
    justify-items: ;
    justify-items: ;
    align-items: ;
    align-items: ;
    /* 纏めて設定する */
    /* 纏めて設定する */
    place-items: ALIGN JUSTIFY;
    place-items: ALIGN JUSTIFY;
}
}
```
```
#### 3.2 コンテナの中のアイテムたちが、それぞれ自分に与えられたスペースの中でどう並べられるか設定する
#### 3.2 コンテナの中のアイテムたちが、それぞれ自分に与えられたスペースの中でどう並べられるか設定する
```css
```css
.item {
.item {
    /* 横・縦分けて設定する */
    /* 横・縦分けて設定する */
    justify-content: {
    justify-content: {
            normal,
            normal,
            start, end,
            start, end,
            flex-start, flex-end,
            flex-start, flex-end,
            <!-- 先頭詰め、後ろ詰め -->
            <!-- 先頭詰め、後ろ詰め -->
            center,
            center,
            <!-- 中央詰め -->
            <!-- 中央詰め -->
            space-between, space-around, space-evenly,
            space-between, space-around, space-evenly,
            stretch, baseline, fistr baseline, last baseline,
            stretch, baseline, fistr baseline, last baseline,
            safe, unsafe
            safe, unsafe
        };
        };
    align-content: {
    align-content: {
            normal,
            normal,
            start, end,
            start, end,
            flex-start, flex-end,
            flex-start, flex-end,
            center,
            center,
            space-between, space-around, space-evenly
            space-between, space-around, space-evenly
            stretch, baseline, first baseline, last baseline,
            stretch, baseline, first baseline, last baseline,
            safe, unsafe
            safe, unsafe
        };
        };
}
}
    /* 纏めて設定する */
    /* 纏めて設定する */
    place-content: ALIGN-CONTENT JUSTIFY-CONTENT;
    place-content: ALIGN-CONTENT JUSTIFY-CONTENT;
}
}
```
```
## 骨組みに嵌め込むアイテムに関する設定をする
## 骨組みに嵌め込むアイテムに関する設定をする
### 4 並べられる順番を設定する
### 4 並べられる順番を設定する
```css
```css
.item {
.item {
    order: ;
    order: ;
}
}
```
```
### 5 アイテム自体の大きさ・拡張/縮小率を設定する
### 5 アイテム自体の大きさ・拡張/縮小率を設定する
いくつかのアイテムが並んだ時に、コンテナに入り切らなかったり、逆にコンテナに余白ができてしまうことがあります。それらの場合でどのようにボックスの大きさを変えるか設定しておきます。
いくつかのアイテムが並んだ時に、コンテナに入り切らなかったり、逆にコンテナに余白ができてしまうことがあります。それらの場合でどのようにボックスの大きさを変えるか設定しておきます。
5.1. 伸び率・縮み率・デフォルトの大きさを別々に設定する
5.1. 伸び率・縮み率・デフォルトの大きさを別々に設定する
```css
```css
.item {
.item {
    flex-grow: ;
    flex-grow: ;
    flex-shrink: ;
    flex-shrink: ;
    flex-basis: ;
    flex-basis: ;
}
}
```
```
5.2. 伸び率・縮み率・デフォルトの大きさを纏めて設定する
5.2. 伸び率・縮み率・デフォルトの大きさを纏めて設定する
```css
```css
.item {
.item {
    flex: GROW SHRINK BASIS;
    flex: GROW SHRINK BASIS;
}
}
```
```
### 6 アイテムごとに個別に場所を設定する
### 6 アイテムごとに個別に場所を設定する
6.1. 縦方向の位置と横方向の位置を別々に設定する
6.1. 縦方向の位置と横方向の位置を別々に設定する
```css
```css
.item {
.item {
    justify-self: ;
    justify-self: ;
    align-self: ;
    align-self: ;
}
}
```
```
6.2. 縦方向の位置と横方向の位置を纏めて設定する
6.2. 縦方向の位置と横方向の位置を纏めて設定する
```
```
.item {
.item {
    place-self: ALIGN JUSTIFY;
    place-self: ALIGN JUSTIFY;
}
}
```
```

## CSSのグリッドとは

グリッドは２次元の配置を設定するためのツールです。
### グリッドとは、Webページ上を区切って整理するマス目のような物
以下のスクリーンショットの様に、Webページを区切って、その中に様々なコンテンツを追加していく。
```text
┌───┬───┬───┐
│ 1 │ 2 │ 3 │
├───┼───┼───┤
│ 4 │ 5 │ 6 │
├───┼───┼───┤
│ 7 │ 8 │ 9 │
└───┴───┴───┘
```*[W3の公式ドキュメント](https://www.w3schools.com/css/css_grid.asp)より*
# CSSのグリッドで使われる概念
### カラム(column)
「列」という意味です。COLUMNAはラテン語で「柱」という意味です。新聞や雑誌などの「コラム」と同じ語源です。
```text
 Column  Column  Column
┌──────┐┌──────┐┌──────┐
│      ││      ││      │
│      ││      ││      │
│      ││      ││      │
│      ││      ││      │
│      ││      ││      │
└──────┘└──────┘└──────┘
```

### ロー(row)
「行」という意味です。横書きの本やノートで1行, 2行, ...と数える時と同じです。
```text
     ┌──────────────────────┐
 Row │                      │
     └──────────────────────┘
     ┌──────────────────────┐
 Row │                      │
     └──────────────────────┘
     ┌──────────────────────┐
 Row │                      │
     └──────────────────────┘
```

### ライン(line)
「線」という意味です。
```text
         Column Lines
        1      2      3      4
Row  1  ┼──────┼──────┼──────┼
Lines   │      │      │      │
     2  ┼──────┼──────┼──────┼
        │      │      │      │
     3  ┼──────┼──────┼──────┼
        │      │      │      │
     4  ┼──────┼──────┼──────┼
```

# グリッドの骨組みの作り方
### 1 HTMLを用意する
コンテナとアイテムに分けます。
|名称|働き|
|---|---|
|アイテム|骨組みに嵌め込む要素|
|コンテナ|骨組み|

これは、僕が個人サイトにある学習ページの実際のコードです。
```html:index.html
<div class="container">
    <div class="item">言語</div>
    <div class="item">チーム・個人のDX</div>
    <div class="item">情報工学</div>
    <div class="item">人文学</div>
    <div class="item">経済学</div>
</div>
```
以上のコードだけだと、下のようになりました。
```text
言語
チーム・個人のDX
情報工学
人文学
経済学
```
### 2 グリッドを有効にする
CSSでコンテナのプロパティとして`display: grid;`を追加することで、グリッドが使えるようになる。
```css:style.css
.container {
    display: grid;
    ...
}
```
グリッドを有効にしただけなので、まだ変化はありません。
```text
言語
チーム・個人のDX
情報工学
人文学
経済学
```
### 3 グリッドの骨組みのサイズを設定する(`-template-`)
```css:style.css
.container {
    <!-- 縦と横で分けて設定する -->
    grid-template-columns: [line-name] WIDTH;
    grid-template-rows: [line-name] HEIGHT;

    <!-- 纏めて設定する -->
    grid-template: ROWS COLUMNS AREAS;
}
```
同じ大きさの行や列を複数回繰り返す場合は、`repeat()`関数を使う。`repeat()`関数は２つの引数をとる。
|第1引数|第2引数|
|---|---|
|それを並べる個数|一つあたりのカラムの幅、ローの高さ|
```css:style.css
.container {
    grid-template-columns: repeat(n, Xpx);
    <!-- Xpxの列を横にn個並べる -->
    grid-template-rows: repeat(m, Ypx);
    <!-- Ypxの行を縦にm個並べる -->
}
```
3.番外編: グリッドエリアに名前をつける
例えば横に2, 縦に3のグリッドがある場合は以下のように名前をつける。
```css:style.css
.container {
    grid-template-areas:
        "area1 area2"
        "area3 area4"
        "area5 area6";
}
```
例えば横に3, 縦に5のグリッドがある場合は以下のように名前をつける。
```css:style.css
.container {
    grid-template-areas:
        "area1 area2 area3"
        "area4 area5 area6"
        "area7 area8 area9"
        "area10 area11 area12"
        "area13 area14 area15";
}
```
### 4 グリッド同士の間隔の大きさを設定する
4.1. 横方向の間隔、縦方向の間隔をそれぞれ設定する
```css:style.css
.container {
    row-gap: ;
    column-gap: ;
}
```
4.2. 横方向・縦方向を纏めて設定する
```css:style.css
.container {
    gap: ROW COLUMN;
}
```
### 5 明示的にグリッドの値を設定しなかった時の大きさ(`-auto-`)
```css:style.css
.container {
    grid-auto-rows: HEIGHT;
    grid-auto-columns: WIDTH;
    <!-- `grid-auto-`には`-areas`がない -->
}
```
# 作った骨組みにアイテムを配列する
### 6 アイテムが骨組みに並ぶ順番を変更する
自動のアイテム配列設定を変更する。デフォルトでは、左上から右下に配置されるように設定されている。これを変更したい場合は`{row, column, dense}`の中から選ぶ。
```css:style.css
.container {
    grid-auto-flow: {row, column, dense};
}
```
### 7 行・列の始点・終点を基準に設定する
#### 行の始点・終点を基準
7.1. 始点と終点を別々に設定する。
```css:style.css
.container {
    grid-row-start: ;
    grid-row-end: ;
}
```
7.2. 始点・終点を基準に纏めて設定する。
```css:style.css
.container {
    grid-row: START END;
}
```
#### 列の始点・終点を基準
7.3. 始点と終点を別々に設定する。
```css:style.css
.item {
    grid-column-start: ;
    grid-column-end: ;
}
```
7.4. 始点と終点を纏めて設定する。
```css:style.css
.item {
    grid-column: START END;
}
```
#### 列も行も纏めて設定する
7.5. 
```css:style.css
.item {
    grid-area: ROW-START COLUMN-START ROW-END COLUMN-END;
}
```
# 全てを一発で設定する神要素
ここまで「骨組みを作る」と「そこにアイテムを嵌め込む」の二段階に大きく分けてグリッドの使い方を紹介しました。しかし、これらの中の重要な部分を取り出して一発で全て設定できる要素があります。
```css:style.css
.container {
    grid: TEMPLATE-ROWS TEMPLATE-COLUMNS TEMPLATE-AREAS AUTO-ROWS AUTO-COLUMNS AUTO-FLOW;
}
```
> この記事で直す所
> * Explain more about `grid-auto-`

## CSSでHTML要素の位置を変更する手順

要素の位置を動かすときは、以下の3段階を踏みます。
1. HTML要素を用意する
2. `position`でモードを選択
3. `top`,　`right`,　`bottom`,　`left`で位置を指定する

それぞれ解説します。

## 1 HTML要素を用意する
```html
<div class="box">This is box!</div>
```
何もCSSが適用されていない、裸のHTMLです。

## 2 `position`で配置方法を選択
以下の5つの配置方法があります。**1つのHTML要素につき1つだけ**選べます。
同一の要素に対して複数のモードを指定した場合は、一番最後に指定されたものが適用されます。
```css
.box {
    position: static;
    position: relative;
    position: absolute;
    position: fixed;
    position: sticky;
}
```

|選ぶ値|使い方|注意点|
|---|---|---|
|`static`|本来あるべき場所に留まります。|`top`,　`right`,　`bottom`,　`left`を書いても適用されません。|
|`relative`|本来あるべき場所から移動します。|`top`と`bottom`は、どちらかしか書けません。`right`か`left`は、どちらかしか書けません。|
|`absolute`|親要素かHTML要素を基準に|
|`fixed`|パソコンの画面を基準に決められます。|
|`sticky`|パソコンの画面を基準に決められます。|
モードによって、`top`,　`right`,　`bottom`,　`left`の適用の仕方が変わります。
「HTML要素の場所の決め方」を決める

### ２.1 元々の位置のままなら`static`
**機能**
もしこのように書いた場合、そのHTML要素は、元々あった場所に配置されます。そのため、その後に`top`,　`right`,　`bottom`,　`left`を書いても何も変わりません。当たり前ですね。
ちなみに、HTML要素が重なる順番を指定する`z-index`も`position:static;`では固定され、変更できません。
```css
.box {
    position: static;
}
```
固定されているので、何も変わりません。

### 2.2 微調整には`relative`
下の画像を見てください。これが、`position:relative;`の配置設定のイメージです。
```text
本来の配置場所
┌──────────┐
│          │   bottom: 下へ
│    ┌─────┼────┐
│    │     │    │   right: 右へ
└────┼─────┘    │
     │          │
     └──────────┘
     新しい配置場所
```
また、`top`と`bottom`がどちらも定義された場合は`top`が適用されます。
そして、`left`と`right`がどちらも定義された場合は`left`が適用されます。
例えば、元々の位置から**右に**`50px`, **下に**`100px`ズラしたところにHTML要素を置きたい時を考えましょう。その場合は、
```css
.box {
    position: relative;
    top: 100px;
    rigt: right: 50px;
}
```
あるいは、元々の位置から**左に**`50px`, **下に**`100px`ズラしたところにHTML要素を置きたい時は、
```css
.box {
    position: relative
    top: 100px;
    left: 50px;
}
```
```text
     本来の配置場所
     ┌──────────┐
     │          │   bottom: 下へ
┌────┼─────┐    │
│    │     │    │   left: 左へ
│    └─────┼────┘
│          │
└──────────┘
新しい配置場所
```

### 2.3 子要素を親要素上で配置する`absolute`
Webサイトを開発していると、親要素の中に小要素を並べる時があります。
その時に、小要素は親要素を基準に位置を決める必要があります。そのような時に`absolute`を使います。
その前にまず、配置の基準となる親要素に`relative`を与える必要があります。もし、親要素に`relative`が与えられなかった場合、ユーザのデバイスの画面(ビューポートと言います)を基準に配置されてしまいます。
次に、小要素に`absolute`を与えます。
```css
.container {
    position: relative;
}
```
コンテナというクラスをもつ親要素と、その中に属するボックスというクラスをもつ子要素を作りました。
```html
<div class="container">
    <div class="box">This is box!</div>
</div>
```
基準としたい親要素は`relative`にします。そして、実際に配置したい小要素は`absolute`にします。
```css
.container {
    position: relative;
}

.box {
    position: absolute;
}
```
### 2.4 固定するなら`fixed`
`fixed`を持つHTML要素は画面の端っこを基準に大きさを変えたり配置したりできます。
`fixed`を与えられたHTML要素は、元々あった場所からその姿を消します。そして、指定したところに
`fixed`を適用されたHTML要素は、固定されます。いくらスクロールしても、ずっとその場所にあります。
```css
.box {
    position: fixed;
    top: 100px;
    right: 50px;
    bottom: 80px;
    left: 60px;
}
```
### 2.5 画面内にある時はスクロールできる`sticky`
画面の端っこを基準に固定するのは`fixed`と同じです。しかし、`sticky`は`fixed`と異なり、通常フロー残ります。そのため、通常フローが画面上にある時は普通にスクロールできます。
下のような広告を見たことはありますか...？海外のデスクトップアプリのサイトでよくあります。
![スクロールしても画面の上に残る sticky の帯](../../../blog-images/31-position/sticky.gif)

## 3 `top`,　`right`,　`bottom`,　`left`で位置を指定する
`top`,　`right`,　`bottom`,　`left`とその数値を記述することで、「**どの方向に**、**どれだけ**移動するか」を設定できます。

**コード**
```css:style.css
.box {
    position: relative;
    top: 50px;
    left: 100px;
}
```

なぜこのように動くかは後で話します。とにかく、`top`や`left`というプロパティによって`<div class="box">this is box!</div>`というhtml要素が動いた、ということだけ理解してもらえたらokです！

**結果**
![結果の画面 This is box!](../../../blog-images/31-position/relative-result.png)
