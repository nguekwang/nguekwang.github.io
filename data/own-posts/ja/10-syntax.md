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
