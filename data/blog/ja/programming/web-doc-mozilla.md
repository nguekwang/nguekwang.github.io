---
title: JavaScriptの詳細な全体像
---

```yaml
emoji: "🌊"
type: "tech"
topics: []
published: false
```

JavaScriptは、1型と2演算子、3標準組み込みオブジェクト、4メソッドを備えた、マルチパラダイムの動的言語である。JavaScriptは、オブジェクトのプロトタイプとクラスによるオブジェクト指向プログラミングをサポートしている。また、関数は第一級オブジェクトであり、式によって容易に作成でき、他のオブジェクトと同様に受け渡しできるため、関数型プログラミングもサポートしている。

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

## [中核言語としてのJavaScript（ECMAScript）](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview#javascript_the_core_language_ecmascript)
JavaScriptの中核となる言語は、ECMA TC39委員会によってECMAScriptという名前の言語として標準化されている。「ECMAScript」は言語標準を指す用語であるが、「ECMAScript」と「JavaScript」は同じ意味で用いることができる。


JavaScriptの中心となる言語は、ECMA TC39という会議でECMAScriptという名前として決められた。ECMAScriptとは基準となる言語のことだが、JavaScriptと同じ意味で使ってもよい。

### ECMAScriptの範疇にあるもの

ECMAScriptが定義するものには、特に次のようなものがある。

- 言語の構文（構文解析の規則、キーワード、制御フロー、オブジェクトリテラルの初期化など）
- エラー処理の仕組み（[`throw`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/throw)、[`try...catch`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch)、ユーザー定義の[`Error`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)型を作成する機能）
- 型（真偽値、数値、文字列、関数、オブジェクトなど）
- プロトタイプベースの継承の仕組み
- 組み込みオブジェクトと関数（[`JSON`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON)、[`Math`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math)、[Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)のメソッド、[`parseInt`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/parseInt)、[`decodeURI`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/decodeURI)など）
- [厳格モード](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Strict_mode)
- [モジュールシステム](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
- 基本的なメモリーモデル

### 標準化のプロセス

>  ECMAScriptの各版は、Ecma総会によって毎年標準として承認・公開される。開発はすべて[Ecma TC39のGitHub organization](https://github.com/tc39)上で公開で行われており、そこでは提案、公式の仕様書本文及び会議録が公開されている。

>  ECMAScript第6版（ES6として知られる）以前は、仕様は数年に一度公開されており、一般にES3、ES5などのメジャーバージョン番号で呼ばれている。ES6以降は、仕様は公開年によってES2017、ES2018などと命名されている。ES6はES2015と同義である。*ESNext*は、執筆時点での次のバージョンを指す動的な名称である。ESNextの機能は、定義上、仕様がまだ確定していないため、より正確には「提案」と呼ばれる。

>  委員会が承認したECMA-262の現行スナップショットは、Ecma Internationalの[ECMA-262言語仕様のページ](https://ecma-international.org/publications-and-standards/standards/ecma-262/)でPDF形式及びHTML形式で入手できる。ECMA-262及びECMA-402は仕様の編集者によって継続的に保守・更新されており、TC39のウェブサイトでは最新の[ECMA-262](https://tc39.es/ecma262/)及び[ECMA-402](https://tc39.es/ecma402/)が公開されている。

>  新しい構文やAPIの導入、既存の動作の修正を含む新しい言語機能は、提案という形で議論される。各提案は[4段階のプロセス](https://tc39.es/process-document/)を経るものであり、通常はステージ3又はステージ4の段階でJavaScriptエンジンに実装され、一般に利用可能となる。

>  ECMAScriptの歴史についての詳細は、[WikipediaのECMAScriptの項目](https://en.wikipedia.org/wiki/ECMAScript)を参照のこと。
JSの基準に関しては、下の二つがあります。

[ECMAScript言語仕様](https://tc39.es/ecma262/)（ECMA-262）

[ECMAScript国際化API仕様](https://tc39.es/ecma402/)（ECMA-402）

ブラウザが何か新しい仕様を実行したら、[Mozilla](https://mozilla.org/en-US/)の皆さんは、それらをなるべく早く[MDN](https://developer.mozilla.org/en-US/)のドキュメントにするよう頑張っている。もし[ECMAScriptの新機能の提案](https://github.com/tc39/proposals)がもう実装されていたら、[MDN](https://developer.mozilla.org/en-US/)さんは、仕様書や例にそれらを取り入れるかもしれない。

大抵これらはステージ公式(3, 4の間の段階)に発表されるう前でこれらは起きる。


# 何から学べばいいか、公式からのおすすめ

公式(MDN)が勧める学習の順序、レファレンス、JavaScript technologies overview(Internationalization API, DOM APIs, JavaScript implementations, Shells, Tools & resources)は [doc-mozilla-learning-path.md](../web-doc-mozilla/) に分割した。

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

## 何から学べばいいか、公式からのおすすめ

### 完全初心者は…

JavaScriptを学びたいが、JavaScriptやプログラミングの経験がない場合は、[学習エリアのJavaScriptのトピック](https://developer.mozilla.org/en-US/docs/Learn/JavaScript)へ進んでほしい。そこで公開されている全モジュールは以下のとおりである。

[JavaScriptの第一歩](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/First_steps)「JavaScriptとは何か」「どのような見た目か」「何ができるか」といった基本的な疑問に答えるとともに、変数、文字列、数値、配列といったJavaScriptの主要な機能について解説する。[JavaScriptの構成要素](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Building_blocks)JavaScriptの主要な基本機能の解説の続きとして、条件文、ループ、関数、イベントなど、よく見かける種類のコードブロックに注目する。[JavaScriptオブジェクトの紹介](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Objects)この言語の知識をさらに深め、より効率的なコードを書きたいのであれば、JavaScriptのオブジェクト指向的な性質を理解することが重要であるため、その助けとなるようにこのモジュールを用意した。[非同期JavaScript](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Asynchronous)非同期JavaScriptについて、それがなぜ重要なのか、そしてサーバーからのリソースの取得のような、ブロッキングを引き起こす可能性のある操作を効果的に扱うためにどのように使えるのかを解説する。[クライアントサイドWeb API](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Client-side_web_APIs)APIとは何かを探り、開発作業でよく遭遇する最も一般的なAPIのいくつかの使い方を紹介する。

### ガイド

[JavaScriptガイド](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide)JavaScript又は他の言語でのプログラミング経験がある人を対象とした、JavaScriptという言語についてのはるかに詳細なガイド。

### 中級者は…

[クライアントサイドJavaScriptフレームワークを理解する](https://developer.mozilla.org/en-US/docs/Learn/Tools_and_testing/Client-side_JavaScript_frameworks)JavaScriptフレームワークは、現代のフロントエンドWeb開発に欠かせない要素であり、スケーラブルで対話的なWebアプリケーションを構築するための実績あるツールを開発者に提供する。このモジュールでは、現在最も人気のあるフレームワークのいくつかを扱う一連のチュートリアルに進む前に、クライアントサイドフレームワークがどのように動作し、ツールセットの中でどのように位置付けられるかについての基礎知識を提供する。[JavaScript言語概要](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Language_overview)他のプログラミング言語から来た人がすぐに習得できるよう、JavaScriptの基本的な構文と意味論を概観する。[JavaScriptのデータ構造](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Data_structures)JavaScriptで利用可能なデータ構造の概要。[等価性の比較と同一性](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Equality_comparisons_and_sameness)JavaScriptには、`===`を用いた厳密等価、`==`を用いた緩い等価、そして[`Object.is()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/is)メソッドという3種類の値の比較演算がある。[プロパティの列挙可能性と所有権](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Enumerability_and_ownership_of_properties)オブジェクトのプロパティを一つずつ辿る様々なメソッドが、プロパティの列挙可能性と所有権をどのように扱うか。[クロージャ](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Closures)クロージャとは、関数と、その関数が宣言されたレキシカル環境との組合せである。

### 上級者は…

[継承とプロトタイプチェーン](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Inheritance_and_the_prototype_chain)広く誤解され、過小評価されているプロトタイプベースの継承についての解説。[メモリー管理](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Memory_management)JavaScriptにおけるメモリーのライフサイクルとガベージコレクション。[イベントループ](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Event_loop)JavaScriptは「イベントループ」に基づく実行時モデルを持つ。






---

4. [第一級関数](https://developer.mozilla.org/en-US/docs/Glossary/First-class_Function)（変数として扱える関数）を使う
- [プロトタイプ](https://developer.mozilla.org/en-US/docs/Glossary/Prototype-based_programming)志向である
    - 説明
        
        元々「クラス」が明示的にあったわけではないが、後付けてそれに似たものを使えるようにした言語ということ。
        
        **プロトタイプベースプログラミング**は[オブジェクト指向プログラミング](https://developer.mozilla.org/en-US/docs/Glossary/OOP)の一形態であり、[クラス](https://developer.mozilla.org/en-US/docs/Glossary/Class)を明示的に定義するのではなく、別のクラスのインスタンスに、あるいは頻度は低いが空のオブジェクトに、プロパティやメソッドを追加することによってクラスを派生させるものである。
        
        簡単に言えば、この形態では、[クラス](https://developer.mozilla.org/en-US/docs/Glossary/Class)を先に定義することなく[オブジェクト](https://developer.mozilla.org/en-US/docs/Glossary/Object)を作成できる。
        
- [シングルスレッド](https://developer.mozilla.org/en-US/docs/Glossary/Thread)
    - 説明
        
        コンピュータ科学におけるスレッドとは、複数のタスクやプログラムを同時に実行することである。コードを実行できる各単位を**スレッド**と呼ぶ。
        
        [**メインスレッド**](https://developer.mozilla.org/en-US/docs/Glossary/Main_thread)は、ブラウザがユーザーイベントの処理、表示のレンダリングと描画、そして典型的なWebページやアプリを構成するコードの大部分の実行に使用するスレッドである。これらはすべて一つのスレッドで行われるため、動作の遅いWebサイトやアプリのスクリプトはブラウザ全体を遅くする。さらに悪いことに、サイトやアプリのスクリプトが無限ループに陥ると、ブラウザ全体がフリーズする。その結果、ユーザー体験は苛立たしく、もたついた（あるいはそれ以上に悪い）ものとなる。
        
        現代の[JavaScript](https://developer.mozilla.org/en-US/docs/Glossary/JavaScript)には追加のスレッドを作成する方法があり、各スレッドは互いに通信しながら独立して実行できる。これは[Web Worker](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API)などの技術を用いて行われ、Web Workerを使うと、メインスレッドと並行して独自のスレッドで動作するサブプログラムを切り出すことができる。これにより、遅い、複雑な、又は長時間実行されるタスクをメインスレッドから独立して実行でき、サイトやアプリ全体のパフォーマンス、ひいてはブラウザ全体のパフォーマンスを維持できる。また、スレッド化により、Webアプリケーションは現代のマルチコアプロセッサを活用でき、単一コア上で動作するマルチスレッドアプリケーションよりもさらに優れたパフォーマンスを実現できる。
        
        [**サービスワーカー**](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API)と呼ばれる特殊な種類のワーカーを作成することもでき、これはユーザーの許可を得た上でサイトによって残され、ユーザーがそのサイトを使用していないときでも動作できる。これは、ユーザーがサイトを能動的に利用していない間に何かが起きたときに、ユーザーに通知できるサイトを作るために使われる。例えば、ユーザーがメールサービスに現在ログインしていなくても、新しいメールを受信したことを通知するといったものである。
        
        全体として、オペレーティングシステム内のこれらのスレッドは極めて有用であることが分かる。スレッドは、コンテキストスイッチの時間を最小限に抑え、より効率的な通信を可能にし、マルチプロセッサアーキテクチャのさらなる活用を可能にする。
        
- [動的型付け](https://developer.mozilla.org/en-US/docs/Glossary/Dynamic_typing)
    - 説明
        
        **動的型付け言語**とは、（[JavaScript](https://developer.mozilla.org/en-US/docs/Glossary/JavaScript)のように）インタプリタが実行時に、その時点での[変数](https://developer.mozilla.org/en-US/docs/Glossary/Variable)の[値](https://developer.mozilla.org/en-US/docs/Glossary/Value)に基づいて変数に[型](https://developer.mozilla.org/en-US/docs/Glossary/Type)を割り当てる言語である。
        
- 「マルチパラダイム」
    - オブジェクト指向
    - 命令型プログラミング
    - 宣言型プログラミング（関数型プログラミング）

    JavaScriptの動的な機能には以下のようなものがある。

1. プログラムを実行中にオブジェクトを作ることができる。
2. 関数に渡される引数の個数を関数に伝えることができる=引数が何個でも良い
3. 【未完了】関数自体を変数として定義することができる。
    - ChatGPTによる説明
        - 第1級関数
        関数は他の関数から返すことができ、関数ファクトリやクロージャの作成が可能です。
            - 関数ファクトリ
                
                
            
            ```jsx
            // 関数を変数に割り当てる
            // 定義
            let greet = function() {
                console.log('Hello, world!');
            };
            
            // 呼び出し
            greet(); // Output: Hello, world!
            
            // 関数を他の関数の引数として渡す
            
            function executeFunction(fn) {
                fn(); // Call the function passed as an argument
            }
            
            // 呼び出し
            executeFunction(greet); // Output: Hello, world!
            
            // 関数が他の関数の返り値として出る
            ```
            
            - クロージャ
            
            ```jsx
            // 定義
            function createGreeter(greeting) {
                return function(name) {
                    console.log(`${greeting}, ${name}!`);
                };
            }
            
            // 呼び出し
            let sayHello = createGreeter('Hello');
            sayHello('Alice'); // Output: Hello, Alice!
            ```
            
        - **データ構造に格納できる**：
        関数は配列、オブジェクト、その他のデータ構造に格納できる。
            
            ```jsx
            let operations = {
                add: function(a, b) { return a + b; },
                multiply: function(a, b) { return b * a; }
            };
            
            console.log(operations.add(2, 3)); // Output: 5
            console.log(operations.multiply(2, 3)); // Output: 6
            ```
            
4. eval()関数を使って
    - 実行するプログラムの中で、コードを生成して実行することができる。
    - `eval()`
        
        [eval() - JavaScript | MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/eval)
        
5. プログラムを実行する際に、オブジェクトのプロパティやメソッドの中身を調べることができる。
    
    >  オブジェクトとは、メソッド（関数）とプロパティ（データ）のくみ合わせのことである。
    
    - まず、以下のようなオブジェクトがあるとする。
        
        ```jsx
        const person = {
        name: 'Alice',
        age: 30,
        occupation: 'Engineer'
        };
        ```
        
    - これを、下の `for … in` や `Object` を使って出力させることができる。
        - `for … in`
            
            ```jsx
            for (let key in person) {
            console.log(${key}: ${person[key]});
            }
            ```
            
        - `Object`
            
            ```jsx
            Object.keys(person); // ["name", "age", "occupation"]と、キーだけを出力する。
            Object.values(person); // ["Alice", 30, "Engineer"]と、値だけ出力する。
            Object.entries(person); // [["name", "Alice"], ["age", 30], ["occupation", "Engineer"]]と、キーと値のペアを出力する。
            ```
            
6. 関数名の後に `.toString()`をつけると、その関数のソースコードを返す。
    
    （JavaScriptの関数はソーステキストを保持しており、[`toString()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/toString)によって取得できる。）
    
    - ChatGPTによる説明
        
        ```jsx
        function exampleFunction(a, b) {
        return a + b;
        }
        
        // Using the toString() method to retrieve the source code of the function
        let functionSource = exampleFunction.toString();
        
        console.log(functionSource);
        ```



## レファレンス
###  [標準オブジェクト](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects)
標準組み込みオブジェクトである[`Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)、[`Boolean`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean)、[`Date`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)、[`Error`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)、[`Function`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function)、[`JSON`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON)、[`Math`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math)、[`Number`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number)、[`Object`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object)、[`RegExp`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp)、[`String`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String)、[`Map`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map)、[`Set`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set)、[`WeakMap`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakMap)、[`WeakSet`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakSet)などについて知る。
### 2 [式と演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators)
    1. JavaScriptの演算子の動作について詳しく学ぶ
        1.  [`instanceof`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/instanceof)
        2. [`typeof`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof)
        3. [`new`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new)
        4. [`this`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this)
        5. [演算子の優先順位](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Operator_precedence)
        
        など。
        
### 3 [文と宣言](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements)
    以下の
        1.  [`do-while`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/do...while)
        2. [`for-in`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...in)
        3. [`for-of`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...of)
        4. [`try-catch`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch)
        5. [`let`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let)
        6. [`var`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/var)
        7. [`const`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const)
        8. [`if-else`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/if...else)
        9. [`switch`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/switch)
        
        などのJavaScriptの文やキーワードがどのように動作するかを学ぶ。
        
### 4 [関数](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions)
    1. アプリケーションを開発するために、JavaScriptの関数の扱い方を学ぶ。
### 5 [クラス](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes)
    JavaScriptのクラスは、オブジェクト指向プログラミングを行うための最も適切な方法である。


    
- [developer.mozilla.org/en-US/docs/Web/JavaScript](https://developer.mozilla.org/ja/docs/Web/JavaScript) のTutorialにあったリンクたち
    
    [developer.mozilla.org/en-US/docs/Learn/Getting_started_with_the_web/JavaScript_basics](https://developer.mozilla.org/ja/docs/Learn/JavaScript/First_steps)
    
    [developer.mozilla.org/en-US/docs/Learn/JavaScript/First_steps](https://developer.mozilla.org/ja/docs/Learn/JavaScript/First_steps)
    
    [developer.mozilla.org/en-US/docs/Learn/JavaScript/Building_blocks](https://developer.mozilla.org/ja/docs/Learn/JavaScript/Building_blocks)
    
    [developer.mozilla.org/en-US/docs/Learn/JavaScript/Objects](https://developer.mozilla.org/ja/docs/Learn/JavaScript/Objects)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Introduction](https://developer.mozilla.org/ja/docs/Web/JavaScript/Guide/Introduction)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types](https://developer.mozilla.org/ja/docs/Web/JavaScript/Guide/Grammar_and_types)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling](https://developer.mozilla.org/ja/docs/Web/JavaScript/Guide/Control_flow_and_error_handling)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Loops_and_iteration](https://developer.mozilla.org/ja/docs/Web/JavaScript/Guide/Loops_and_iteration)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Functions](https://developer.mozilla.org/ja/docs/Web/JavaScript/Guide/Functions)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Expressions_and_operators](https://developer.mozilla.org/ja/docs/Web/JavaScript/Guide/Expressions_and_operators)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Numbers_and_dates](https://developer.mozilla.org/ja/docs/Web/JavaScript/Guide/Numbers_and_dates)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Text_formatting](https://developer.mozilla.org/ja/docs/Web/JavaScript/Guide/Text_formatting)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Regular_expressions](https://developer.mozilla.org/ja/docs/Web/JavaScript/Guide/Regular_expressions)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Keyed_collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Keyed_collections)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_classes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_classes)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Iterators_and_generators)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Meta_programming](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Meta_programming)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
    
    [developer.mozilla.org/en-US/docs/Learn/Tools_and_testing/Client-side_JavaScript_frameworks](https://developer.mozilla.org/en-US/docs/Learn/Tools_and_testing/Client-side_JavaScript_frameworks)
    
    `[developer.mozilla.org/en-US/docs/Learn/JavaScript/Client-side_web_APIs](http://developer.mozilla.org/en-US/docs/Learn/JavaScript/Client-side_web_APIs)`
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Language_overview](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Language_overview)
    
    `[developer.mozilla.org/en-US/docs/Web/JavaScript/Data_structures](http://developer.mozilla.org/en-US/docs/Web/JavaScript/Data_structures)`
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Equality_comparisons_and_sameness](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Equality_comparisons_and_sameness)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Enumerability_and_ownership_of_properties](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Enumerability_and_ownership_of_properties)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Closures](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Closures)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Inheritance_and_the_prototype_chain](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Inheritance_and_the_prototype_chain)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Memory_management](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Memory_management)
    
    [developer.mozilla.org/en-US/docs/Web/JavaScript/Event_loop](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Event_loop)

MDN Learn JavaScript ページの抜粋(Prerequisites, Modules, Solving common JavaScript problems, See also)は [documentation.md](../documentation/) を参照。

### [国際化API](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview#internationalization_api)

[ECMAScript国際化API仕様](https://402.ecma-international.org/1.0/)は、ECMAScript言語仕様に追加されるものであり、同じくEcma TC39によって標準化されている。国際化APIは、JavaScriptアプリケーションに照合（文字列比較）、数値の書式設定、日付と時刻の書式設定の機能を提供し、アプリケーションが言語を選択し、必要に応じて機能を調整できるようにする。最初の標準は2012年12月に承認された。ブラウザにおける実装状況は、[`Intl`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl)オブジェクトのドキュメントで追跡されている。国際化仕様も現在では毎年批准されており、ブラウザは実装を絶えず改善している。

### [関連リソース](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview#related_resources)

ECMAScript言語仕様、ECMAScript国際化API仕様及び関連リソースに関する現在の作業には、様々な方法で参加したり、単にその動向を追ったりすることができる。

- [ECMAScript言語仕様のリポジトリ](https://github.com/tc39/ecma262)
- [ECMAScript国際化API仕様のリポジトリ](https://github.com/tc39/ecma402)
- [ECMAScript提案のリポジトリ](https://github.com/tc39/proposals)
- [ECMAScript適合性テストスイートのリポジトリ](https://github.com/tc39/test262)
- [TC39会議録](https://github.com/tc39/notes)
- [ECMAScript仕様に関する議論：現在のメーリングリスト](https://es.discourse.group/)
- [ECMAScript仕様に関する議論：過去のメーリングリストのアーカイブ（2021年3月まで）](https://esdiscuss.org/)

## [DOM API](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview#dom_apis)

### [WebIDL](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview#webidl)

[WebIDL仕様](https://webidl.spec.whatwg.org/)は、DOM技術とECMAScriptとの橋渡しをする。

### [DOMの中核](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview#the_core_of_the_dom)

ドキュメントオブジェクトモデル（DOM）は、HTML、XHTML及びXML文書内のオブジェクトを表現し、それらとやり取りするための、クロスプラットフォームかつ**言語に依存しない規約**である。**DOMツリー**内のオブジェクトは、オブジェクトのメソッドを用いて指定し、操作することができる。[W3C](https://developer.mozilla.org/en-US/docs/Glossary/W3C)はコアドキュメントオブジェクトモデルを標準化している。これは、HTML文書及びXML文書をオブジェクトとして抽象化する言語非依存のインターフェースを定義するとともに、この抽象化を操作する仕組みも定義している。DOMによって定義されているものには、次のようなものがある。

- [DOMコア](https://dom.spec.whatwg.org/)における文書構造、ツリーモデル及びDOMイベントアーキテクチャ：[`Node`](https://developer.mozilla.org/en-US/docs/Web/API/Node)、[`Element`](https://developer.mozilla.org/en-US/docs/Web/API/Element)、[`DocumentFragment`](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment)、[`Document`](https://developer.mozilla.org/en-US/docs/Web/API/Document)、[`DOMImplementation`](https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation)、[`Event`](https://developer.mozilla.org/en-US/docs/Web/API/Event)、[`EventTarget`](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget)、…
- DOMイベントアーキテクチャのより緩やかな定義と、[DOMイベント](https://w3c.github.io/uievents/)における具体的なイベント。
- [DOMトラバーサル](https://www.w3.org/TR/DOM-Level-2-Traversal-Range/traversal.html)や[DOMレンジ](https://dom.spec.whatwg.org/#ranges)などのその他のもの。

ECMAScriptの観点からは、DOM仕様で定義されたオブジェクトは「ホストオブジェクト」と呼ばれる。

### [HTML DOM](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview#html_dom)

Webのマークアップ言語である[HTML](https://html.spec.whatwg.org/multipage/)は、DOMに基づいて仕様が定められている。HTMLは、DOMコアで定義された抽象的な概念の上に位置し、要素の*意味*も定義する。HTML DOMには、HTML要素の`className`プロパティや、[`document.body`](https://developer.mozilla.org/en-US/docs/Web/API/Document/body)のようなAPIなどが含まれる。

HTML仕様は文書に対する制約も定義している。例えば、順序なしリストを表す[`<ul>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/ul)要素の子は、すべてリスト項目を表す[`<li>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/li)要素でなければならない。また一般に、標準で定義されていない要素や属性の使用も禁止している。

[`Document`](https://developer.mozilla.org/en-US/docs/Web/API/Document)オブジェクト、[`Window`](https://developer.mozilla.org/en-US/docs/Web/API/Window)オブジェクト、その他のDOM要素を探しているのであれば、[DOMのドキュメント](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)を参照のこと。

## [その他の注目すべきAPI](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview#other_notable_apis)

- [`setTimeout`](https://developer.mozilla.org/en-US/docs/Web/API/setTimeout)関数と[`setInterval`](https://developer.mozilla.org/en-US/docs/Web/API/setInterval)関数は、HTML Standardにおいて[`Window`](https://developer.mozilla.org/en-US/docs/Web/API/Window)インターフェース上で初めて規定された。
- [XMLHttpRequest](https://xhr.spec.whatwg.org/)を使うと、非同期HTTPリクエストを送信できる。
- [Fetch API](https://fetch.spec.whatwg.org/)は、ネットワークリクエストのためのより使いやすい抽象化を提供する。
- [CSSオブジェクトモデル](https://drafts.csswg.org/cssom/)は、CSSルールをオブジェクトとして抽象化する。
- [WebWorkers](https://html.spec.whatwg.org/multipage/workers.html)により、並列計算が可能になる。
- [WebSockets](https://html.spec.whatwg.org/multipage/#network)により、低レベルの双方向通信が可能になる。
- [Canvas 2D Context](https://html.spec.whatwg.org/multipage//#2dcontext)は、[`<canvas>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/canvas)のための描画APIである。
- [WebAssemblyインターフェース](https://webassembly.github.io/spec/js-api)は、JavaScriptコードと[WebAssembly](https://developer.mozilla.org/en-US/docs/WebAssembly)モジュールとの間の通信のためのユーティリティを提供する。

（Node.jsのような）ブラウザ以外の環境は、文書とやり取りしないため、DOM APIを持たないことが多いが、それでも通常は[`fetch()`](https://developer.mozilla.org/en-US/docs/Web/API/fetch)や[`setTimeout()`](https://developer.mozilla.org/en-US/docs/Web/API/setTimeout)など、多くのWeb APIを実装している。

## [JavaScriptの実装](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview#javascript_implementations)

ブラウザ環境などで使われている主なJavaScriptの実装は、次の3つである。

- Mozillaの[SpiderMonkey](https://spidermonkey.dev/)。Firefoxで使われている。これは、NetscapeでBrendan Eichによって作られた、*史上初*のJavaScriptエンジンである。
- Googleの[V8](https://v8.dev/)。Google Chrome、Opera、Edge、[Node.js](https://nodejs.org/)、[Deno](https://deno.land/)、[Electron](https://www.electronjs.org/)などで使われている。
- Appleの[JavaScriptCore](https://trac.webkit.org/wiki/JavaScriptCore)（SquirrelFish/Nitroとしても知られる）。Apple SafariなどのWebKitブラウザや[Bun](https://bun.sh/)で使われている。

上記の実装のほかにも、次のような人気のあるJavaScriptエンジンがある。

- [Carakan](https://dev.opera.com/blog/carakan-faq/)。以前のバージョンのOperaで使われていた。
- Microsoftの[Chakra](https://en.wikipedia.org/wiki/Chakra_(JScript_engine))エンジン。Internet Explorerで使われている（ただし、商標の問題を避けるため、これが実装する言語は正式には「JScript」と呼ばれる）。以前のバージョンのEdgeでは、紛らわしいことに同じく[Chakra](https://en.wikipedia.org/wiki/Chakra_(JavaScript_engine))と呼ばれる新しいJavaScriptエンジンが使われていた。
- [LibJS](https://serenityos.github.io/libjs-website/)。[SerenityOS](https://serenityos.org/)のブラウザ実装で使われている。
- Mozillaの[Rhino](https://en.wikipedia.org/wiki/Rhino_(JavaScript_engine))エンジン。Javaで書かれたJavaScriptの実装であり、主にNorris Boyd（同じくNetscapeに在籍）によって作られた。

ブラウザ以外の用途に特化したエンジンもある。

- [Engine262](https://engine262.js.org/)。JavaScriptで書かれたJavaScriptエンジンである。JavaScript開発者が新しい言語機能を試したり、仕様のバグを見つけたりするために作られた。
- [Moddable XS](https://www.moddable.com/)。IoTなどの組込みシステムで使われている。
- [QuickJS](https://bellard.org/quickjs/)。小型で組込み可能なJavaScriptエンジンである。
- Metaの[Hermes](https://hermesengine.dev/)エンジン。[React Native](https://reactnative.dev/docs/hermes)向けに最適化されたエンジンである。
- Oracleの[GraalJS](https://www.graalvm.org/)。Oracle LabsによってGraalVM上に構築された高性能な実装である。

JavaScriptエンジンは公開APIを提供しており、アプリケーション開発者はそれを使ってJavaScriptを自身のソフトウェアに統合できる。JavaScriptの最も一般的なホスト環境は、圧倒的にWebブラウザである。Webブラウザは通常、公開APIを使って、[DOM](https://dom.spec.whatwg.org/)をJavaScriptに反映させる役割を担う**ホストオブジェクト**を作成する。

JavaScriptのもう一つの一般的な用途は、（Web）サーバーサイドのスクリプト言語としての用途である。JavaScriptのWebサーバーは、HTTPリクエスト及びレスポンスのオブジェクトを表すホストオブジェクトを公開し、JavaScriptプログラムはそれらを操作してWebページを動的に生成できる。[Node.js](https://nodejs.org/)はその代表的な例である。

## [シェル](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview#shells)

JavaScriptシェルを使うと、Webページを再読み込みすることなく、JavaScriptコードの断片をすばやくテストできる。シェルはコードの開発やデバッグに極めて有用である。

### [スタンドアロンのJavaScriptシェル](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview#standalone_javascript_shells)

以下のJavaScriptシェルは、PerlやPythonのようなスタンドアロンの環境である。

- [Node.js](https://nodejs.org/) - Node.jsは、高速でスケーラブルなネットワークアプリケーションを容易に構築するためのプラットフォームである。
- [ShellJS](https://github.com/shelljs/shelljs) - Node.js向けの移植可能なUnixシェルコマンド。

### [ブラウザベースのJavaScriptシェル](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview#browser-based_javascript_shells)

以下のJavaScriptシェルは、ブラウザのJavaScriptエンジンを通じてコードを実行する。

- Firefoxには[組み込みのJavaScriptコンソール](https://firefox-source-docs.mozilla.org/devtools-user/web_console/the_command_line_interpreter/index.html)があり、複数行の編集に対応している。
- [Babel REPL](https://babeljs.io/repl) - 将来のJavaScriptを試すためのブラウザベースの[REPL](https://en.wikipedia.org/wiki/REPL)。
- [TypeScript playground](https://www.typescriptlang.org/play) — 新しいJavaScriptの機能（tscコンパイラ経由）とTypeScriptの構文の両方を試すためのブラウザベースのプレイグラウンド。

## [ツールとリソース](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview#tools_resources)

JavaScriptコードの記述やデバッグに役立つツール。

[Firefox開発ツール](https://firefox-source-docs.mozilla.org/devtools-user/index.html)[Webコンソール](https://firefox-source-docs.mozilla.org/devtools-user/web_console/index.html)、[JavaScriptプロファイラー](https://firefox-source-docs.mozilla.org/devtools-user/performance/index.html)、[デバッガー](https://firefox-source-docs.mozilla.org/devtools-user/debugger/index.html)など。[Learn JavaScript](https://learnjavascript.online/)Web開発者を目指す人にとって優れたリソースである。短いレッスンと対話的なテストを備え、自動評価に導かれながら、対話的な環境でJavaScriptを学ぶことができる。最初の40レッスンは無料で、コース全体は少額の一回払いで利用できる。
* [TogetherJS](https://togetherjs.com/)共同作業を簡単に。サイトにTogetherJSを追加すると、ユーザーはWebサイト上でリアルタイムに互いに助け合うことができる！
* [Stack Overflow](https://stackoverflow.com/questions/tagged/javascript)「JavaScript」タグが付いたStack Overflowの質問。
* [JSFiddle](https://jsfiddle.net/)JavaScript、CSS、HTMLを編集し、結果をリアルタイムで確認できる。外部リソースを利用し、チームとオンラインで共同作業ができる。
* [Plunker](https://plnkr.co/)Plunkerは、Web開発のアイデアを作成し、共同で取り組み、共有するためのオンラインコミュニティである。JavaScript、CSS、HTMLのファイルを編集し、結果とファイル構造をリアルタイムで確認できる。
* [JSBin](https://jsbin.com/)JS Binは、オープンソースの共同Web開発デバッグツールである。
* [Codepen](https://codepen.io/)Codepenは、結果をリアルタイムで確認できるプレイグラウンドとして使われる、もう一つの共同Web開発ツールである。
* [StackBlitz](https://stackblitz.com/)StackBlitzは、もう一つのオンラインのプレイグラウンド兼デバッグツールであり、React、Angularなどを使ったフルスタックアプリケーションをホストし、デプロイできる。
* [RunJS](https://runjs.app/)RunJSは、デスクトップ向けのプレイグラウンド兼スクラッチパッドツールであり、結果をリアルタイムで表示し、NodeとブラウザのAPIの両方にアクセスできる。

## doc-mozilla-learning-path の補足

[doc-mozilla-learning-path](../web-doc-mozilla/) の書きかけの部分を補う記事である。元の記事は書いたときのまま残している。元の記事の「関数自体を変数として定義することができる」は【未完了】のままで、関数ファクトリの説明が空になっている。

## 第一級関数

JavaScript の関数は、数や文字列と同じ「値」として扱える。これを第一級関数 (first-class function) と呼ぶ。値なので、次の3つができる。

1. 変数に入れる (元の記事の `let greet = function () { ... }`)
2. 他の関数に引数として渡す (元の記事の `executeFunction(greet)`)
3. 他の関数の返り値として返す (元の記事の例では空になっていたところ)

## 関数を返り値として返す

```js
function makeAdder(x) {
  return function (y) {
    return x + y;
  };
}

const add5 = makeAdder(5);
console.log(add5(2)); // 7
```

`makeAdder(5)` を呼ぶと、「受け取った数に5を足す関数」が返ってくる。

## 関数ファクトリ

上の `makeAdder` のように、設定を受け取って、その設定を覚えた関数を作って返す関数を、関数ファクトリと呼ぶ。同じ形の関数を、設定だけ変えて何個でも作れる。

```js
const add10 = makeAdder(10);
console.log(add5(1)); // 6
console.log(add10(1)); // 11
```

元の記事のクロージャの例 `createGreeter` も、挨拶の言葉を受け取って関数を返す関数ファクトリである。

## クロージャとの関係

`add5` が呼ばれるときには `makeAdder` の実行は終わっているのに、`x` の値5を覚えている。関数は、作られた場所の外側の変数への参照を持ち続けるからである。この「関数と、それが作られた場所の変数の組」をクロージャと呼ぶ。関数ファクトリは、クロージャを使って設定を覚えさせている。

## 出典

- [MDN: 第一級関数](https://developer.mozilla.org/ja/docs/Glossary/First-class_Function)
- [MDN: クロージャ](https://developer.mozilla.org/ja/docs/Web/JavaScript/Guide/Closures)
