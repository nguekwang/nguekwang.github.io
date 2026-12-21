---
title: MDN JavaScript
---

`https://developer.mozilla.org/en-US/`

## ヘッダー（ハンバーガー）

### リファレンス`docs/Web`

`docs/Web/JavaScript`

- `docs/Web/JavaScript/Refernece`
    - `Global_Objects`
        
        `docs/Web/JavaScript/Reference/Global_Objects`
        
        [標準組み込みオブジェクト](https://www.notion.so/Standard-built-in-objects-22fb4925b8f7813885b8ff316fd39be5?pvs=21)
        
    - `Operators`
        
        `docs/Web/JavaScript/Reference/Operators`
        
    - `Statements`
        
        `docs/Web/JavaScript/Reference/Statements`
        
    - `Functions`
        
        `docs/Web/JavaScript/Reference/Functions`
        
    - `Classes`
        
        `docs/Web/JavaScript/Reference/Classes`
        
        [式と演算子](https://www.notion.so/Expressions-and-operators-22fb4925b8f78190a82ec975b146a60c?pvs=21)
        

`docs/Web/JavaScript/Guide`

`docs/Web/JavaScript/Language_overview`

`docs/Web/JavaScript/Data_structures`

`docs/Web/JavaScript/Equality_comparisons_and_sameness`

`docs/Web/JavaScript/Enumerability_and_ownership_of_properties`

`docs/Web/JavaScript/Closures`

`docs/Web/JavaScript/Inheritance_and_the_prototype_chain`

`docs/Web/JavaScript/Memory_management`

`docs/Web/JavaScript/Event_loop`

### ガイド`docs/Learn`

`docs/Learn/Tools_and_testing/Client-side_JavaScript_frameworks`

`docs/Learn/JavaScript`

`docs/Learn/JavaScript/First_steps`

`docs/Learn/JavaScript/Building_blocks`

`docs/Learn/JavaScript/Objects`

`docs/Learn/JavaScript/Asynchronous`

`docs/Learn/JavaScript/Client-side_web_APIs`

# JavaScript

**JavaScript**（**JS**）は、

- [第一級関数](https://developer.mozilla.org/en-US/docs/Glossary/First-class_Function)を備えた、軽量なインタプリタ型（または[ジャストインタイム](https://en.wikipedia.org/wiki/Just-in-time_compilation)コンパイル型）のプログラミング言語である
    - 用途
        - Web ページのスクリプト言語として最もよく知られている
        - [ブラウザー以外の多くの環境](https://en.wikipedia.org/wiki/JavaScript#Other_usage)でも使用されている。例えば次のとおり。
            - [Node.js](https://developer.mozilla.org/en-US/docs/Glossary/Node.js)
            - [Apache CouchDB](https://couchdb.apache.org/)
            - [Adobe Acrobat](https://opensource.adobe.com/dc-acrobat-sdk-docs/acrobatsdk/)
- [プロトタイプベース](https://developer.mozilla.org/en-US/docs/Glossary/Prototype-based_programming)である
- マルチパラダイムで[シングルスレッド](https://developer.mozilla.org/en-US/docs/Glossary/Thread)の[動的](https://developer.mozilla.org/en-US/docs/Glossary/Dynamic_typing)言語であり、オブジェクト指向、命令型、宣言型（例：関数型プログラミング）のスタイルをサポートする。
- その動的な機能には次のものが含まれる。
    - 実行時のオブジェクト構築
    - 可変長引数リスト
    - 関数変数
    - 動的なスクリプト生成（[`eval`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/eval) による）
    - オブジェクトのイントロスペクション（[`for...in`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...in) および [`Object` のユーティリティ](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object#static_methods)による）
    - ソースコードの復元（JavaScript の関数はソーステキストを保持しており、[`toString()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/toString) で取得できる）。

本セクションが扱うのは、

- JavaScript 言語そのものであり、
- Web ページやその他のホスト環境に固有の部分ではない。
    - Web ページに固有の [API](https://developer.mozilla.org/en-US/docs/Glossary/API) については、[Web API](https://developer.mozilla.org/en-US/docs/Web/API) および [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) を参照されたい。
- JavaScript の標準規格
    - [ECMAScript 言語仕様](https://tc39.es/ecma262/)（ECMA-262）
    - [ECMAScript 国際化 API 仕様](https://tc39.es/ecma402/)（ECMA-402）
    
    <aside>
    <img src="/icons/calculator_lightgray.svg" alt="/icons/calculator_lightgray.svg" width="40px" />
    
    いずれかのブラウザーが機能を実装した時点で、我々はそれを文書化するよう努めている。
    
    つまり、[ECMAScript の新機能の提案](https://github.com/tc39/proposals)の一部がすでにブラウザーに実装されている場合、MDN の記事の文書や例でそれらの新機能の一部が使用されることがある。
    
    多くの場合、これは[ステージ](https://tc39.es/process-document/) 3 から 4 の間に起こり、通常は仕様が正式に公開される前である。
    
    </aside>
    
- JavaScript を [Java プログラミング言語](https://en.wikipedia.org/wiki/Java_(programming_language))と混同しないこと
    
    **JavaScript は「インタプリタ型 Java」*ではない*。**
    
    「Java」と「JavaScript」はいずれも、米国およびその他の国における Oracle の商標または登録商標である。
    
    しかし、この二つのプログラミング言語は、構文、意味論、用途が大きく異なる。
    
- コア言語機能（大部分は純粋な [ECMAScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview)）に関する JavaScript の文書には、次のものがある。
    - [JavaScript ガイド](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide)
    - [JavaScript リファレンス](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference)
- JavaScript の仕様および関連技術の詳細については、
    
    [JavaScript 技術概要](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview)を参照されたい。
    

## [チュートリアル](https://developer.mozilla.org/en-US/docs/Web/JavaScript#tutorials)

ガイドとチュートリアルで JavaScript のプログラミング方法を学ぶ。

### [完全な初心者向け](https://developer.mozilla.org/en-US/docs/Web/JavaScript#for_complete_beginners)

- `docs/Learn/JavaScript`**JavaScript — 動的なクライアントサイドスクリプト（自分は初心者ではないと考えているので読まない）**
    
    [JavaScript](https://developer.mozilla.org/en-US/docs/Glossary/JavaScript) は、Web ページに複雑な機能を実装できるプログラミング言語である。Web ページが、ただそこにあって静的な情報を表示するだけでなく、タイムリーなコンテンツ更新、インタラクティブな地図、アニメーションする 2D/3D グラフィックス、スクロールする動画ジュークボックスなどを表示するときには、ほぼ確実に JavaScript が関わっている。
    
    ## [前提条件](https://developer.mozilla.org/en-US/docs/Learn/JavaScript#prerequisites)
    
    JavaScript は、[HTML](https://developer.mozilla.org/en-US/docs/Learn/HTML) や [CSS](https://developer.mozilla.org/en-US/docs/Learn/CSS) といった関連技術よりも習得が難しいといえる。JavaScript の学習に取り組む前に、少なくともこの二つの技術、できればその他の技術にも慣れておくことを強く勧める。まず次のモジュールに取り組むとよい。
    
    - [Web 入門](https://developer.mozilla.org/en-US/docs/Learn/Getting_started_with_the_web)
    - [HTML 入門](https://developer.mozilla.org/en-US/docs/Learn/HTML/Introduction_to_HTML)
    - [CSS 入門](https://developer.mozilla.org/en-US/docs/Learn/CSS/First_steps)
    
    他のプログラミング言語の経験があることも役立つであろう。
    
    JavaScript の基本に慣れたら、例えば次のような、より高度なトピックを学ぶ準備が整っているはずである。
    
    - 当サイトの [JavaScript ガイド](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide)で扱う JavaScript の詳細
    - [Web API](https://developer.mozilla.org/en-US/docs/Web/API)
    
    ## [モジュール](https://developer.mozilla.org/en-US/docs/Learn/JavaScript#modules)
    
    **最新の JavaScript に関する方針**
    
    JavaScript は活発に進化を続ける言語であり、長年にわたり大きく変化してきた。特に、2015 年に導入された第 6 版（ECMAScript 2015 または ES6 とも呼ばれる）では、多くの新機能が追加された。同時に、古い Web サイトとの後方互換性を維持するため、もはや良い慣行とはみなされない機能であっても、言語の古い機能は維持されている。
    
    ECMAScript 2015 以降のバージョンで JavaScript に追加された機能により、開発者はより読みやすく、信頼性が高く、表現力豊かなコードを書けるようになると我々は考えており、それらについて学ぶことは重要である。
    
    本コースで教える機能は安定しており、数年前からすべての主要ブラウザーでサポートされている。
    
    このトピックには次のモジュールが含まれており、推奨される学習順に並べている。
    
    [JavaScript の第一歩](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/First_steps)最初の JavaScript モジュールでは、まず「JavaScript とは何か」「どのような見た目か」「何ができるのか」といった基本的な疑問に答え、その後、JavaScript を書く最初の実践的な体験へと案内する。続いて、変数、文字列、数値、配列といった JavaScript の主要な機能を詳しく論じる。[JavaScript の構成要素](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Building_blocks)このモジュールでは、JavaScript の主要な基本機能をすべて引き続き扱い、条件文、ループ、関数、イベントなど、よく見かける種類のコードブロックに注目する。これらはすでに本コースで目にしているが、触れた程度にすぎない。ここではそれらすべてを明示的に論じる。[JavaScript オブジェクト入門](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Objects)JavaScript では、文字列や配列といったコア機能から、JavaScript の上に構築されたブラウザー API に至るまで、ほとんどのものがオブジェクトである。関連する関数や変数を効率的なパッケージにカプセル化するために、独自のオブジェクトを作成することもできる。この言語の知識をさらに深め、より効率的なコードを書きたいのであれば、JavaScript のオブジェクト指向的な性質を理解することが重要である。そのため、その助けとなるよう本モジュールを用意した。ここでは、オブジェクトの理論と構文を詳しく教え、独自のオブジェクトの作成方法を見ていき、JSON データとは何か、それをどのように扱うかを説明する。[非同期 JavaScript](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Asynchronous)このモジュールでは、非同期 JavaScript について、それがなぜ重要なのか、そしてサーバーからのリソース取得など、ブロッキングを引き起こす可能性のある操作を効果的に処理するためにどのように使えるのかを見ていく。[クライアントサイド Web API](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Client-side_web_APIs)Web サイトやアプリケーション向けにクライアントサイド JavaScript を書いていると、すぐに API を使い始めることになる。API とは、サイトが動作しているブラウザーやオペレーティングシステムのさまざまな側面、さらには他の Web サイトやサービスのデータを操作するためのインターフェースである。このモジュールでは、API とは何か、そして開発作業でよく出会う最も一般的な API のいくつかをどのように使うかを探る。
    
    ## [JavaScript のよくある問題の解決](https://developer.mozilla.org/en-US/docs/Learn/JavaScript#solving_common_javascript_problems)
    
    [JavaScript コードのよくある問題を解決する](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Howto)では、初心者が JavaScript プログラミングで犯しがちな誤りを避ける方法についての助言と、JavaScript プログラミングのよくある問題の解決方法を示すトピックへの有用なリンクを多数提供している。
    
    ## [関連項目](https://developer.mozilla.org/en-US/docs/Learn/JavaScript#see_also)
    
    [MDN の JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript)MDN におけるコア JavaScript 文書の主要な入口である。JavaScript 言語のあらゆる側面に関する詳細なリファレンス文書や、経験豊富な JavaScript 開発者を対象とした高度なチュートリアルがここにある。[Learn JavaScript](https://learnjavascript.online/)Web 開発者を目指す人にとって優れたリソースである。短いレッスンとインタラクティブなテストを備えた対話的な環境で、自動評価に導かれながら JavaScript を学べる。最初の 40 レッスンは無料である。[Coding math](https://www.youtube.com/user/codingmath)[Keith Peters](https://www.bit-101.com/2017/about-me/) による、有能なプログラマーになるために理解すべき数学を教える優れた動画チュートリアルシリーズである。
    

JavaScript を学びたいが、JavaScript やプログラミングの経験がない場合は、[学習領域の JavaScript トピック](https://developer.mozilla.org/en-US/docs/Learn/JavaScript)CK を参照されたい。そこで利用できるモジュールの全体は次のとおりである。

- [JavaScript の第一歩](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/First_steps)CK
    
    「JavaScript とは何か」「どのような見た目か」「何ができるのか」といった基本的な疑問に答えるとともに、変数、文字列、数値、配列といった JavaScript の主要な機能を論じる。
    
- [JavaScript の構成要素](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Building_blocks)CK
    
    JavaScript の主要な基本機能を引き続き扱い、条件文、ループ、関数、イベントなど、よく見かける種類のコードブロックに注目する。
    
- [JavaScript オブジェクト入門](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Objects)CK
    
    この言語の知識をさらに深め、より効率的なコードを書きたいのであれば、JavaScript のオブジェクト指向的な性質を理解することが重要である。そのため、その助けとなるよう本モジュールを用意した。
    
- [非同期 JavaScript](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Asynchronous)CK
    
    非同期 JavaScript について、それがなぜ重要なのか、そしてサーバーからのリソース取得など、ブロッキングを引き起こす可能性のある操作を効果的に処理するためにどのように使えるのかを論じる。
    
- [クライアントサイド Web API](https://developer.mozilla.org/en-US/docs/Learn/JavaScript/Client-side_web_APIs)CK
    
    API とは何か、そして開発作業でよく出会う最も一般的な API のいくつかをどのように使うかを探る。
    

### [JavaScript ガイド](https://developer.mozilla.org/en-US/docs/Web/JavaScript#javascript_guide)

- [JavaScript ガイド](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide)CK
    
    JavaScript 言語に関するはるかに詳細なガイドであり、JavaScript または他の言語でのプログラミング経験がある人を対象としている。
    

### [中級](https://developer.mozilla.org/en-US/docs/Web/JavaScript#intermediate)

- [クライアントサイド JavaScript フレームワークを理解する](https://developer.mozilla.org/en-US/docs/Learn/Tools_and_testing/Client-side_JavaScript_frameworks)CK
    
    JavaScript フレームワークは、現代のフロントエンド Web 開発に不可欠な要素であり、スケーラブルでインタラクティブな Web アプリケーションを構築するための実績あるツールを開発者に提供する。本モジュールでは、まずクライアントサイドフレームワークの仕組みと、それらがツールセットの中でどのように位置付けられるかについての基礎的な背景知識を提供し、その後、現在最も人気のあるフレームワークのいくつかを扱う一連のチュートリアルへと進む。
    
- [JavaScript 言語概要](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Language_overview)CK
    
    他のプログラミング言語から移ってきた人がすばやく習得できるよう、JavaScript の基本的な構文と意味論を概説する。
    
- [JavaScript のデータ構造](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Data_structures)CK
    
    JavaScript で利用可能なデータ構造の概要。
    
- [等価性の比較と同一性](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Equality_comparisons_and_sameness)CK
    
    JavaScript には三つの異なる値の比較操作がある。`===` を用いる厳密等価、`==` を用いる緩い等価、そして [`Object.is()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/is) メソッドである。
    
- [プロパティの列挙可能性と所有権](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Enumerability_and_ownership_of_properties)CK
    
    オブジェクトのプロパティ群を一つずつ走査するさまざまなメソッドが、プロパティの列挙可能性と所有権をどのように扱うか。
    
- [クロージャ](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Closures)CK
    
    クロージャとは、関数と、その関数が宣言されたレキシカル環境との組み合わせである。
    

### [上級](https://developer.mozilla.org/en-US/docs/Web/JavaScript#advanced)

- [継承とプロトタイプチェーン](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Inheritance_and_the_prototype_chain)CK
    
    広く誤解され、過小評価されているプロトタイプベースの継承についての解説。
    
- [メモリ管理](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Memory_management)CK
    
    JavaScript におけるメモリのライフサイクルとガベージコレクション。
    
- [イベントループ](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Event_loop)CK
    
    JavaScript には「イベントループ」に基づく実行時モデルがある。
    

## [リファレンス](https://developer.mozilla.org/en-US/docs/Web/JavaScript#reference)

[JavaScript リファレンス](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference)CK の文書全体を閲覧する。

- [標準オブジェクト](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects)CK
    
    標準組み込みオブジェクト [`Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)、[`Boolean`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean)、[`Date`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)、[`Error`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)、[`Function`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function)、[`JSON`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON)、[`Math`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math)、[`Number`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number)、[`Object`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object)、[`RegExp`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp)、[`String`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String)、[`Map`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map)、[`Set`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set)、[`WeakMap`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakMap)、[`WeakSet`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakSet) などについて知る。
    
- [式と演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators)CK
    
    JavaScript の演算子 [`instanceof`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/instanceof)、[`typeof`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof)、[`new`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new)、[`this`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this) の動作、[演算子の優先順位](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Operator_precedence)などについて詳しく学ぶ。
    
- [文と宣言](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements)CK
    
    [`do-while`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/do...while)、[`for-in`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...in)、[`for-of`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...of)、[`try-catch`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch)、[`let`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/let)、[`var`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/var)、[`const`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/const)、[`if-else`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/if...else)、[`switch`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/switch) などの JavaScript の文やキーワードがどのように動作するかを学ぶ。
    
- [関数](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions)CK
    
    JavaScript の関数を扱ってアプリケーションを開発する方法を学ぶ。
    
- [クラス](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes)CK
    
    JavaScript のクラスは、オブジェクト指向プログラミングを行うための最も適切な方法である。

---

MDN リファレンスの Expressions and operators と Standard built-in objects の抜粋は [mdn-js-reference.md](../mdn-js-reference/) に分割した。
