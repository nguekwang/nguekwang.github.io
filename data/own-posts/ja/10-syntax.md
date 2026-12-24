---
title: Syntax
genre: web
---

## 書き方は3通りある
1. Style rules
2. At rules
3. Custom properties

## CSSの書き方
1. どのHTML要素を修飾するのか
2. 何をどうするのか

例文:
1. `<p></p>` 要素を修飾する
2. 文字の色を赤にする
```css
p {
    color: red; /* 「色は赤です。」という意味。 */
}
```


2. @規則（At-rules）

@media (max-width: 600px) { ... }
@import "style.css";
@keyframes animation-name { ... }
@font-face { ... }
@layer { ... }
@supports (display: grid) { ... }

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

---

---
layout: '@layout/Layout.astro'
---
transform
transform-origin
transform-style
transform-box

perspective
perspective-origin
<!-- backface-visibility -->

## Syntax の補足

[Syntax](../10-syntax/) の書きかけの部分を補う記事である。元の記事は書いたときのまま残している。元の記事は、At-rules の例を並べただけのところと、最後に transform 関連のプロパティ名を並べただけのところで止まっている。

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

## コメント

CSS のコメントは `/*` と `*/` で囲む書き方だけである。`//` の1行コメントは CSS にはなく、書くと次の宣言まで壊れることがある。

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
