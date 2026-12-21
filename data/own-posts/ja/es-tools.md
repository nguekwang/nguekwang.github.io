---
title: Tooling
genre: dev-tools
---

The runtime and tooling that run JavaScript outside the browser or support its development. The axis is the role each tool plays.

| Path | Role |
| --- | --- |
| `node-js/` | Server-side runtime, and npm package management |
| `bun-sh/` | Fast runtime and package manager |
| `vanilla-js/` | Building without a framework, the approach this base follows |
| `CLAUDE.md` (section Mermaid below) | Mermaid diagrams |

---

## Mermaid

Mermaid renders diagrams from text in a fenced code block tagged `mermaid`. It is the diagram format this knowledge base uses.

- `style.md` covers styling Mermaid diagrams.

`![](https://storage.googleapis.com/zenn-user-upload/555ca6dc2ba6-20240529.jpeg)`
```js:main.js
%%{
  init: {
    'theme': 'base',
    'themeVariables': {
      'primaryColor': '#BB2528',
      'primaryTextColor': '#fff',
      'primaryBorderColor': '#7C0000',
      'lineColor': '#F8B229',
      'secondaryColor': '#006100',
      'tertiaryColor': '#fff'
    }
  }
}%%
```


## Frameworks Note

---
layout: '@layout/Layout.astro'
---
# スクラッチはやめよう
スクラッチ開発は、コスパが悪すぎるのでやめましょう。フレームワークを敬遠する人がよく言う「重くなる」「CSRだとUXが悪化する」は全くの嘘で、フレームワークでデフォルトで再現できること（レスポンシブやミニマムサイズ）を0からCSSやJS/TSで書くとその方が何百倍も重く、可読性の低いプロジェクトになります。
# PostCSS
# Sass
# Tailwind
良い。ドキュメント読破するのには時間がかかる。Bulmaの上位互換
# Bulma
簡単でいい感じになるが、もうちょっとカスタマイズしたくなる。特に色のバリエSassコードでカスタマイズできるが、ならいっそTailwind使った方がいい。Sassは細かすぎる。
