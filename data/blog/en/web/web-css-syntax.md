---
title: Syntax
genre: web
---

# Goal 

* Understand how to write CSS
* Understand the difference between 3 types of notations

## 書き方は3通りある
1. Style rules
2. At rules
3. Custom properties

## 1. Style rules
1. どのHTML要素を修飾するのか
2. 何をどうするのか

1. `<p></p>` 要素を修飾する
2. 文字の色を赤にする
```css
p {
    color: red; /* 「色は赤です。」という意味。 */
}
```

## 2. @ rules

@media (max-width: 600px) { ... }
@import "style.css";
@keyframes animation-name { ... }
@font-face { ... }
@layer { ... }
@supports (display: grid) { ... }

### 実際のコードを眺めてみよう
まず、下のコードを見てください。内容は理解できなくても全く問題ありません。
```css
@media (hover: hover) {
  abbr:hover {
    color: limegreen;
    transition-duration: 1s;
  }
}

@media not all and (hover: hover) {
  abbr::after {
    content: ' (' attr(title) ')';
  }
}
```
何やら、見慣れない`@media`という記述が見えますね。
今回のテーマ「@規則」は、まさにこのような`@`で始まるコマンドのことなのです。

### 何のために使う？

@規則とは、以下の2つを行うためのCSSの機能です。

* Conditional branch
* Additional features(file importation, extension)

# 条件分岐
まず「条件分岐」です。条件分岐とは、条件によって処理を変えることです。
よくあるのは、「スマホとPCによって文字の大きさを変える」「スマホで開いた時は縦画面構成にする」というような場面です。
### `@media`
#### 演算子
```css:style.css
/* and */
@media () and () { ... }

/* or */
@media () or () { ... }
@media (), () { ... }

/* not */
@media not () { ... }

/* only */
@media only () { ... }

/* comparison operators */
@media ( <, <=, =, >=, > ) { ... }
```

#### メディアタイプ
```css:style.css
@media all ...
@media print ...
@media screen ...
```
#### メディア特性
**デバイス関係**
```css:style.css
@media (dynamic-range: standard) { ... }
@media (dynamic-range: high) { ... }

@media (grid: 0) { ... }
@media (grid: 1) { ... }

@media (resolution: ) { ... }

@media (scan: ) { ... }
@media (update: ) { ... }
/* ポインティングデバイス */
@medai (pointer: ) { ... }

/* マウスがない時 */
@media (any-pointer: none) { ... }

/* 正確なマウスがある時 */
@media (any-pointer: fine) { ... }

/* 不正確でもとりあえずマウスがある時 */
@media (any-pointer: coarce) { ... }
``` 
**操作関係**
```css:style.css
@meida (hover: hover) { ... }
@meida (hover: none) { ... }
/* 閲覧するデバイスでホバリング可能な時 */
@media (any-hover: hover) { ... }
```
**デバイス関係**
```css:style.css

```
**色関係**
```css:style.css
@media color /**/
@media color-gamut /**/
@media color-index /**/
@media forced-colors /**/
@meida prefers-color-scheme /**/
@media prefers-contrast /**/
@media inverted-colors /**/
@media monochrome /**/
```
**ユーザ設定関係**
```css:style.css
@media (prefers-color-scheme) { ... }
@media (prefers-contrast) { ... }
@meida (prefers-reduced-data) { ... }
@media (prefers-reduced-motion) { ... }
@media (prefers-reduced-transparancy) { ... }
```
**サイズ関係**
```css:style.css
@media (min-aspect-ratio: ___), (max-acpect-ratio: ___) { ... }
@media (... aspect-ratio ...) { ... }
```

```css:style.css
@media (height ... ) { ... }
@media (max-height ... ) { ... }
@media (min-height ... ) { ... }

@media (width ... ) { ... }
@media (max-width ... ) { ... }
@media (min-width ... ) { ... }

@media horizontal-viewport-segments
@meida vertical-viewport-segments

@media overflow-block
@media overflow-inline
```
**JavaScriptの設定**
```css:style.css
@meida scripting
```

**表示方法関連**
```css:style.css
@media (display-mode: browser) { ... }
@media (display-mode: fullscreen) { ... }
@media (display-mode: minimal-ui) { ... }
@media (display-mode: standalone) { ... }
@media (display-mode: window-controls-overlay) { ... }

/* ブラウザーがナヴィゲーションを提供しているかを検出 */
@media (nav-controls) { ... }
    
/* 非推奨（非対応ブラウザが多い） */
@media (display-mode: picture-in-picture) { ... }

/*  */
@media (orientation: ) { ... }
```
# ファイルのインポート

### `@layer`
### `@supports`
そもそも、非対応ブラウザがあるスタイルは避けましょう。

---

## `@media` レスポンシブ分岐テンプレート

```css
@media (width <= 300px) {
    * {
        font-family: "Zen Kaku Gothic Antique", sans-serif; 
    }

    .container {
        display: none;
    }
}

@media (300px < width <= 600px) {
    * {
        font-family: "Zen Kaku Gothic Antique", sans-serif; 
    }

    .display {
        display: none;
    }
}

@media (600px < width <= 900px) {
    * {
        font-family: "Zen Kaku Gothic Antique", sans-serif; 
    }
}

@media (900px < width <= 1200px) {
    * {
        font-family: "Zen Kaku Gothic Antique", sans-serif; 
    }    
}

@media (1200px < width) {
    * {
        font-family: "Zen Kaku Gothic Antique", sans-serif; 
    }
}
```

3. カスタムプロパティ（css変数）
```css
:root {
    --main-color: red;
}
p {
    color: var(--main-color);
}
```

コメント

/* これはコメントです */

CSS のコメントは `/*` と `*/` で囲む書き方だけである。`//` の1行コメントは CSS にはなく、書くと次の宣言まで壊れることがある。

transform
transform-origin
transform-style
transform-box

perspective
perspective-origin
backface-visibility


## Style rules の各部の名前

```css
p {
  color: red;
}
```

| 部分 | 名前 | 意味 |
| --- | --- | --- |
| `p` | セレクタ | どの要素に当てるか |
| `{ ... }` | 宣言ブロック | 当てる宣言のまとまり |
| `color: red;` | 宣言 | プロパティと値の組 |
| `color` | プロパティ | 何を変えるか |
| `red` | 値 | どう変えるか |

## At-rules の例の意味

| 規則 | 働き |
| --- | --- |
| `@media (max-width: 600px) { ... }` | 画面の幅などの条件に合うときだけ中の規則を当てる |
| `@import "style.css";` | 別の CSS ファイルを読み込む。ファイルの先頭 (`@charset` と `@layer` の宣言の後) に書く |
| `@keyframes 名前 { ... }` | アニメーションの途中の状態を決める。`animation-name` で使う |
| `@font-face { ... }` | Web フォントを読み込み、名前を付ける |
| `@layer 名前 { ... }` | カスケードレイヤーを作る。後に宣言したレイヤーの規則が優先される |
| `@supports (display: grid) { ... }` | ブラウザがその書き方に対応しているときだけ中の規則を当てる |

## transform 関連のプロパティ

| プロパティ | 働き |
| --- | --- |
| `transform` | 要素を動かす、回す、拡大縮小する、傾ける。例: `transform: rotate(45deg) scale(1.2);` |
| `transform-origin` | 回転や拡大縮小の中心の位置。既定は要素の中央 (`50% 50%`) |
| `transform-style` | 子要素を3次元の空間に置くか (`preserve-3d`)、親の平面に描くか (`flat`、既定) |
| `transform-box` | `transform-origin` などの基準にする箱。主に SVG の要素で使う |
| `perspective` | 3次元に変形した子要素を見る視点の距離。小さいほど奥行きが強く見える |
| `perspective-origin` | 視点の位置。既定は要素の中央 |
| `backface-visibility` | 裏返った要素の裏面を見せるか (`visible`) 隠すか (`hidden`) |

## 出典
- [MDN: CSS の構文](https://developer.mozilla.org/ja/docs/Web/CSS/Syntax)
- [MDN: アット規則](https://developer.mozilla.org/ja/docs/Web/CSS/At-rule)
- [MDN: コメント](https://developer.mozilla.org/ja/docs/Web/CSS/Comments)
- [MDN: transform](https://developer.mozilla.org/ja/docs/Web/CSS/transform)
- [MDN: transform-style](https://developer.mozilla.org/ja/docs/Web/CSS/transform-style)
- [MDN: perspective](https://developer.mozilla.org/ja/docs/Web/CSS/perspective)
