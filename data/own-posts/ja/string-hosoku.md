---
title: string の補足
genre: programming
---

[string](../string/) の書きかけの部分を補う記事である。元の記事は書いたときのまま残している。

## unicode-bidi の値

元の記事で未完成になっていた `unicode-bidi` の続きである。`unicode-bidi` は、アラビア語やヘブライ語のような右から左に書く文字と、左から右に書く文字が混ざったときに、Unicode 双方向アルゴリズム (bidi) をその要素でどう働かせるかを決める。書く方向そのものは `direction` プロパティで決める。なお元の記事の `enbed` は `embed` の打ち間違いである。

```css
p {
  unicode-bidi: normal; /* 新しい埋め込みの段を作らない。双方向アルゴリズムをそのまま働かせる */
  unicode-bidi: embed; /* インライン要素に新しい埋め込みの段を作り、中の方向を direction の値にする */
  unicode-bidi: bidi-override; /* 双方向アルゴリズムを止め、中の文字をすべて direction の向きに強制して並べる */
  unicode-bidi: isolate; /* 中身を外の文章から切り離して方向を決める。外の並びに影響させない */
  unicode-bidi: isolate-override; /* isolate と同じく切り離し、さらに中を bidi-override と同じく強制する */
  unicode-bidi: plaintext; /* 中身の方向を direction でなく、中の最初の強い方向の文字から決める */
}
```

## 書く方向の衝突をどう解決するか

元の記事のコメントの「書字方向の設定のコンフリクトをどう解決するか」への答えである。

- ふつうは `unicode-bidi` を CSS で書かず、HTML の `dir` 属性と `<bdi>`、`<bdo>` 要素を使う。CSS の仕様は、HTML のような方向を示す仕組みを持つ文書では、その仕組みを使うよう勧めている。MDN も、Web の作り手は `unicode-bidi` を上書きしないように書いている。
- 中身の方向が分からない文字列 (利用者の名前など) を文章に埋め込むときは、`<bdi>` で囲む。これは `unicode-bidi: isolate` と同じ働きをする。
- 文字を表示順そのままに並べたいときは、`<bdo dir="rtl">` で囲む。これは `bidi-override` と同じ働きをする。

```html
<p>投稿者: <bdi>إيان</bdi> さんのコメント</p>
```

## 出典

- [MDN: unicode-bidi](https://developer.mozilla.org/ja/docs/Web/CSS/unicode-bidi)
- [W3C: CSS Writing Modes Level 4 の unicode-bidi](https://www.w3.org/TR/css-writing-modes-4/#unicode-bidi)
- [MDN: bdi 要素](https://developer.mozilla.org/ja/docs/Web/HTML/Element/bdi)
