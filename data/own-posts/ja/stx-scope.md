---
title: stx-scope
genre: programming
---

プログラミングのファイルは、さらに行(Line)という最小単位に分割できる。

Top-level(関数やブロックで囲まれていないところ): 

関数: 

ブロック: 

Ordinally…
**Function scope: inside function scope**
**Block scope: inside block scope**
**Global: outside scope**

| Declaration Type | Top Level | Inside Function | Inside Block | Top Level in Module |
|---|---|---|---|---|
| `let` | Script Scope | Function Scope | Block Scope | Module Scope |
| `const` | Script Scope | Function Scope | Block Scope | Module Scope |
| `var` | Global Scope | Function Scope | Placed in the scope outside the block<sup>\*1</sup> | Module Scope |
| Function Declaration | Global Scope | Function Scope | Placed in the scope outside the block<sup>\*2</sup> | Module Scope |

\*1 For example, if the scope one level outside the `if` statement is a function scope, the variable is placed in the function scope.

\*2 In Strict mode (see section 16.5.2), block scope is enabled.

| Scope | Description |
|---|---|
| Global Scope | Variables and functions declared with `var` or declared as functions at the top level of a JavaScript file or within a script tag in an HTML file are accessible throughout the entire script. |
| Script Scope | Variables and functions declared with `let` or `const` at the top level of a JavaScript file or within a script tag in an HTML file are accessible within that script only. |
| Function Scope | Variables and functions declared within a function are accessible only within that function and any nested functions. |
| Block Scope | Variables and functions declared with `let` or `const` within a block (such as an `if` statement or `while` loop) are accessible only within that block and any nested blocks. |
| Module Scope | Variables and functions declared at the top level of a module (using ES modules) are accessible only within that module. |

# Purpose of scope

To prevent global-pollution

参照できるvariables/constants, functionsの範囲のこと。

variables/constants, functionsは、同じスコープにその宣言文がないと使用できない。

(Function scope)

(Module scope)

(Global scope/Script scope)

他のブロックスコープから参照することができる。

他のブロックスコープから参照することができない。

# Examples of scopes

## `var`

関数宣言を使った場合は他の

### Top-level

Top-level of `.js`file or `<script>` tag of `.html` file

Script scope

Block scope

Placed in the scope outside the block

### Script scope[Global scope without `Window`]

## `const`/`let`

## Script scope[Global scope without `Window`]

### Top-level

## `function`

# Scope

## Global scope

## Function scope

## Block scope

## Module scope

Execution context

Global context

Function context

# Dynamic scope

# Static scope

## stx-scope の補足

[stx-scope](../stx-scope/) の書きかけの部分を補う記事である。元の記事は書いたときのまま残している。

## スコープとは

スコープは、ある変数や関数の名前を参照できる範囲である。名前は、宣言した場所のスコープと、その内側のスコープからだけ参照できる。外側から内側の名前は参照できない。

## 各スコープ

### Global scope

最も外側のスコープである。スクリプトの最上位で `var` で宣言した変数と関数宣言は、ブラウザではグローバルオブジェクト `window` のプロパティにもなる。

```js
var a = 1;
function f() {}
console.log(window.a); // 1
console.log(typeof window.f); // "function"
```

### Script scope

スクリプトの最上位で `let` と `const` で宣言した名前の置き場である。他の `<script>` からも参照できる点はグローバルと同じだが、`window` のプロパティにはならない。仕様では、グローバル環境のうち宣言的環境レコードと呼ばれる部分にあたる。開発者ツールでは Script と表示される。

```js
let b = 2;
console.log(window.b); // undefined
```

### Function scope

関数の中で宣言した名前は、その関数の中と、その中に書いた関数からだけ参照できる。`var` も `let` も `const` も同じである。

```js
function g() {
  var c = 3;
  let d = 4;
}
console.log(typeof c); // "undefined"
```

### Block scope

`{}` で囲んだブロック (`if` や `for` の本体など) の中で `let` と `const` で宣言した名前は、そのブロックの中だけで参照できる。`var` はブロックを無視して、外側の関数スコープかグローバルスコープに置かれる。

```js
if (true) {
  var e = 5;
  let f2 = 6;
}
console.log(e); // 5
console.log(typeof f2); // "undefined"
```

### Module scope

ES Modules のファイルの最上位で宣言した名前は、そのファイルの中だけで参照できる。`var` で宣言しても `window` には載らない。他のファイルで使うには `export` と `import` を使う。

## 宣言の種類ごとの違い

| 宣言 | スコープ | 宣言より前に参照したとき | 再代入 |
| --- | --- | --- | --- |
| `var` | 関数 (ブロックは無視) | `undefined` | できる |
| `let` | ブロック | ReferenceError | できる |
| `const` | ブロック | ReferenceError | できない |
| 関数宣言 | 関数 (strict mode ではブロック) | 関数として使える | できる |

`let` と `const` で宣言より前に参照するとエラーになる区間を、TDZ (Temporal Dead Zone) と呼ぶ。

## スコープを分ける目的

元の記事の To prevent global-pollution のとおり、名前の衝突を防ぐためである。すべてをグローバルに置くと、別のスクリプトやライブラリが同じ名前を使ったときに上書きし合う。名前を使う範囲を狭くしておけば、衝突が起きず、どこで値が変わるかも追いやすい。

## Execution context

実行コンテキストは、コードを実行するときに JavaScript エンジンが作る、実行中の情報のまとまりである。どの名前が参照できるか (スコープ) や `this` の値を持つ。

- Global context: スクリプトを読み込んだとき最初に1つ作られる。
- Function context: 関数を呼び出すたびに1つ作られ、呼び出しが終わると捨てられる。

作られたコンテキストはコールスタックに積まれ、一番上のものが今実行中のコードになる。

## Static scope と Dynamic scope

| | Static scope (レキシカルスコープ) | Dynamic scope |
| --- | --- | --- |
| 名前を探す先 | 関数を書いた場所の外側 | 関数を呼び出した側 |
| 決まる時点 | コードを書いた時点 | 実行した時点 |
| 例 | JavaScript、Python、C | Bash の関数の local 変数 |

JavaScript は Static scope である。

```js
const x = "外側";
function show() {
  console.log(x);
}
function run() {
  const x = "run の中";
  show();
}
run(); // "外側" を出す。show を書いた場所の外側の x を見るため
```

Dynamic scope の言語なら、呼び出した側 (run) の x を見て "run の中" を出す。

## 出典

- [MDN: スコープ](https://developer.mozilla.org/ja/docs/Glossary/Scope)
- [MDN: let](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Statements/let)
- [MDN: var](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Statements/var)
- [MDN: クロージャ (レキシカルスコープ)](https://developer.mozilla.org/ja/docs/Web/JavaScript/Guide/Closures)
- [ECMAScript の仕様: Environment Records](https://tc39.es/ecma262/#sec-environment-records)
- [GNU Bash の説明書き: Shell Functions](https://www.gnu.org/software/bash/manual/html_node/Shell-Functions.html)
