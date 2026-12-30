---
title: ツール群
---

ブラウザの外でJavaScriptを実行する、またはその開発を支援するランタイムおよびツール群である。分類の軸は、各ツールが果たす役割である。

| パス | 役割 |
| --- | --- |
| `node-js/` | サーバーサイドのランタイム、およびnpmによるパッケージ管理 |
| `bun-sh/` | 高速なランタイムおよびパッケージマネージャー |
| `vanilla-js/` | フレームワークを用いない構築。本ナレッジベースが従う手法 |
| `CLAUDE.md`（下記「Mermaid」の節） | Mermaidによる図 |

---

## Mermaid

Mermaidは、`mermaid`というタグを付けたフェンス付きコードブロック内のテキストから図を描画する。本ナレッジベースで用いる図の形式である。

- `style.md`では、Mermaidの図のスタイル設定を扱う。

| | | |
| --- | --- | --- |
| 図形のスタイル | `[rectangle]` | `(rounded rectangle)` |
| | `((circle))` | `{diamond}` |
| 接続線のスタイル | 矢印：`A-->B` | 点線：`A-.->B` |
| | 矢印なし：`A---B` | ラベル付き：`A-->\|label\|B` |
| 図の種類 | `graph` | `pie` |
| | `gantt` | `sequenceDiagram` |
| | `stateDiagram` | `classDiagram` |
| | `gitgraph` | `flowchart` |
| | `mindmap` | `requirementDiagram` |
| | `erDiagram` | `journey` |
| | `C4Context` | |
| ガントチャート | タスクの状態：`done`、`active`、`crit`、`after` | `section` |
| 円グラフ | `title` | |
| Gitグラフ | 操作：`commit`、`branch`、`checkout`、`merge` | |
| UML | ライフライン：`participant` | `activate` |
| | コンテナ：`loop`、`alt`、`opt` | `class` |
| 情報 | コメント：`%%` | `note` |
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

## フレームワークに関するメモ

# スクラッチはやめよう
スクラッチ開発は、コスパが悪すぎるのでやめましょう。フレームワークを敬遠する人がよく言う「重くなる」「CSRだとUXが悪化する」は全くの嘘で、フレームワークでデフォルトで再現できること（レスポンシブやミニマムサイズ）を0からCSSやJS/TSで書くとその方が何百倍も重く、可読性の低いプロジェクトになります。
# PostCSS
# Sass
# Tailwind
良い。ドキュメント読破するのには時間がかかる。Bulmaの上位互換
# Bulma
簡単でいい感じになるが、もうちょっとカスタマイズしたくなる。特に色のバリエSassコードでカスタマイズできるが、ならいっそTailwind使った方がいい。Sassは細かすぎる。
