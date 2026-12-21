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
