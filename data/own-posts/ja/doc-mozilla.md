---
title: JavaScriptの詳細な全体像
genre: programming
---

```yaml
emoji: "🌊"
type: "tech"
topics: []
published: false
```

JavaScript is a multi-paradigm, dynamic language with 1types and 2operators, 3standard built-in objects, and 4methods.  JavaScript supports object-oriented programming with object prototypes and classes. It also supports functional programming since functions are first-class objects that can be easily created via expressions and passed around like any other object.

# JavaScriptは、正式名称ではない！
ECMAScript
# Java言語と関係あるの？
**同じ会社の商標ですが、全く異なる言語です。**
プログラミングにおいては何も関係のない、全く異なるプログラミング言語です。文法も、それらの意味も、使われる用途も全く異なります。
文法はJava言語やC言語をもとにしていて、多くの構造がJavaScriptにも取り入れられています。

しかし、どちらもアメリカの[Oracle](https://www.oracle.com/)社の商標或いは登録商標という点で共通しています。

# JavaScriptが使われるのは、Webサイトだけじゃない！
* [Node.js](https://developer.mozilla.org/en-US/docs/Glossary/Node.js)
*  [Apache CouchDB](https://couchdb.apache.org/)
*  [Adobe Acrobat](https://opensource.adobe.com/dc-acrobat-sdk-docs/acrobatsdk/)

# JavaScriptはどのように実行されるのか？
**「JavaScriptはインタプリタ言語です。つまり、実行される度に自動でコンパイルが行われます。**

と言われても難しいです。より分かりやすく説明します。

「インタプリタ言語？」「コンパイル？」これらの用語を理解していただくために、「そもそもプログラミング言語がどのように実行されるのか」を説明します。

## そもそもプログラムはどのように実行されるのか
まずそもそも、コンピュータは、0と1しか理解できません。そのため、実際にコンピュータが実行するコードはこのようなものになります。
```text
01001010101
10110010101
10001110100
110010101011
110101010101
```
*[こちらのサイト](https://www.geeksforgeeks.org/what-is-machine-language/)の画像を文字に起こしたもの*

本当に0と1の組み合わせだけでできた文章です。これを「機械語」と言います。しかし、これでは人間の我々にとってはさっぱりわかりませんね。

そこで、人間にも（機械語よりかは）理解しやすい**プログラミング言語**という言語でコードを書き、それを0と1だけの機械語に**翻訳**してもらうことにします。

この「**プログラミング言語**から**機械語**に翻訳すること」を**コンパイル**と言います。

## コンパイル言語とインタプリタ言語とは？
そして、コンパイル(翻訳)のタイミングによって、プログラミング言語は大きく2つに分かれます。

||説明|具体例|
|---|---|---|
|**コンパイラ言語**|コードを書き終わった後に手動でコンパイル|C言語, JAVAなど|
|**インタプリタ言語**|コードを実行するときに自動でコンパイル|JavaScript, Pythonなど|

#### コンパイラ言語
プログラミグ言語でコードを書き終わった後、まず、そのコードを書いたファイルを**コンパイル**した(0と1だけに書き直した)新しいファイルを作成します。これはターミナルで1行コマンドを書いてエンターキーを押すだけで実行できるので、何にも難しいことはありません。

#### インタプリタ言語
JavaScriptやPythonでは、実行ボタンを押すと、コンピュータが1行ずつ勝手にコンパイル(翻訳)&実行していってくれます。コンパイル(翻訳)と実行を同時に行なってくれるので、コンパイル言語で行うようなコンパイルという下処理をする必要がありません。

## コンパイル言語とインタプリタ言語それぞれのメリット・デメリット
||メリット|デメリット|
|---|---|---|
|**コンパイラ言語**|最終的にはコンパイル（翻訳）済みの機械語を実行するため、速い。|コンパイル（翻訳）処理をする手間が要る。|
|**インタプリタ言語**|実行するだけなので、楽。|コンパイル（翻訳）と同時並行で実行されるため、実行が遅い。|

# JavaScriptの基準
# 他のWeb系言語の中でのJavaScriptの位置
| 言語 | 働き |
| --- | --- |
| HTML | Webページの構造やコンテンツを定義する。 |
| CSS | データ形式や見た目を整える。 |
| JavaScript | Webサイトと交流できるようにしたり、柔軟なインターフェースを持つWebアプリを作ったりする。 |

# JavaScriptという用語
ただ、JavaScript という用語は、下のような色んな意味を含んでいる。
* 中心となる言語であるECMAScript
* DOMを含む[Web APIs](https://developer.mozilla.org/en-US/docs/Web/API)の集合

## [JavaScript, the core language (ECMAScript)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview#javascript_the_core_language_ecmascript)
The core language of JavaScript is standardized by the ECMA TC39 committee as a language named ECMAScript. "ECMAScript" is the term for the language standard, but "ECMAScript" and "JavaScript" can be used interchangeably.


JavaScriptの中心となる言語は、ECMA TC39という会議でECMAScriptという名前として決められた。ECMAScriptとは基準となる言語のことだが、JavaScriptと同じ意味で使ってもよい。

### ECMAScriptの範疇にあるもの

Among other things, ECMAScript defines:

- Language syntax (parsing rules, keywords, control flow, object literal initialization, ...)
- Error handling mechanisms ([`throw`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/throw), [`try...catch`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch), ability to create user-defined [`Error`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error) types)
- Types (boolean, number, string, function, object, ...)
- A prototype-based inheritance mechanism
- Built-in objects and functions, including [`JSON`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON), [`Math`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math), [Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array) methods, [`parseInt`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/parseInt), [`decodeURI`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/decodeURI), etc.
- [Strict mode](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Strict_mode)
- A [module system](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
- Basic memory model

### 標準化のプロセス

<aside>
 ECMAScript editions are approved and published as a standard by the ECMA General Assembly on a yearly basis. All development is public on the [Ecma TC39 GitHub organization](https://github.com/tc39), which hosts proposals, the official specification text, and meeting notes.

</aside>

<aside>
 Before the 6th edition of ECMAScript (known as ES6), specifications were published once every several years, and are commonly referred by their major version numbers — ES3, ES5, etc. After ES6, the specification is named by the publishing year — ES2017, ES2018, etc. ES6 is synonymous with ES2015. *ESNext* is a dynamic name that refers to whatever the next version is at the time of writing. ESNext features are more correctly called proposals, because, by definition, the specification has not been finalized yet.

</aside>

<aside>
 The current committee-approved snapshot of ECMA-262 is available in PDF and HTML format on Ecma International's [ECMA-262 language specification page](https://ecma-international.org/publications-and-standards/standards/ecma-262/). ECMA-262 and ECMA-402 are continuously maintained and kept up to date by the specification editors; the TC39 website hosts the latest, up-to-date [ECMA-262](https://tc39.es/ecma262/) and [ECMA-402](https://tc39.es/ecma402/) versions.

</aside>

<aside>
 New language features, including introduction of new syntaxes and APIs and revision of existing behaviors, are discussed in the form of proposals. Each proposal goes through a [4-stage process](https://tc39.es/process-document/), and is typically implemented by JavaScript engines at stage 3 or stage 4 and thus available for public consumption.

</aside>

<aside>
 See [Wikipedia ECMAScript entry](https://en.wikipedia.org/wiki/ECMAScript) for more information on ECMAScript history.

</aside>
JSの基準に関しては、下の二つがあります。

the [ECMAScript Language Specification](https://tc39.es/ecma262/) (ECMA-262)

the [ECMAScript Internationalization API specification](https://tc39.es/ecma402/) (ECMA-402)

ブラウザが何か新しい仕様を実行したら、[Mozilla](https://mozilla.org/en-US/)の皆さんは、それらをなるべく早く[MDN](https://developer.mozilla.org/en-US/)のドキュメントにするよう頑張っている。もし[proposals for new ECMAScript features](https://github.com/tc39/proposals)がもう実装されていたら、[MDN](https://developer.mozilla.org/en-US/)さんは、仕様書や例にそれらを取り入れるかもしれない。

大抵これらはステージ公式(3, 4の間の段階)に発表されるう前でこれらは起きる。


# 何から学べばいいか、公式からのおすすめ

公式(MDN)が勧める学習の順序、レファレンス、JavaScript technologies overview(Internationalization API, DOM APIs, JavaScript implementations, Shells, Tools & resources)は [doc-mozilla-learning-path.md](../doc-mozilla-learning-path/) に分割した。

# 何を持って「詳細な全体像」と呼んでいるのか
## 出典
この記事は、すべて[Mozilla](https://www.mozilla.org/en-US/)という企業の[MDN](https://developer.mozilla.org/en-US/)という開発者向けサイトのみをもとにしています。
具体的にこのページでは
https://developer.mozilla.org/en-US/docs/Learn/JavaScript

では、なぜでしょうか。結論は、[MDN](https://developer.mozilla.org/en-US/)最も"正統派"の文献だからです。
### FACT1： SEOでかなり優遇されている
もしネットでHTMLやCSS, JavaScript, HTTPに関して調べたら大抵[MDN](https://developer.mozilla.org/en-US/)のページが上位に出てくるはずです（日本語バージョンもあります）。
### FACT2： VS CodeでのDocumentとしても使われている
HTMLタグやCSSのプロパティ、JavaScriptのコマンドを選択してカーソルを数秒当てると、以下の写真のような説明が出てきます。そこに出てくる説明はすべて[MDN](https://developer.mozilla.org/en-US/)の本文をそのまま使っています。
```text
<div style="display: contents">%sveltekit.body%</div>

The div element has no special meaning at all. It represents its children.
It can be used with the class, lang, and title attributes to mark up
semantics common to a group of consecutive elements.

MDN Reference
```
### FACT3: 有名ブラウザを手がける企業である
[Mozilla](https://www.mozilla.org/en-US/)は[FireFox](https://www.mozilla.org/en-US/firefox/)というエンジニア好みのブラウザを手がけるテック企業です。
