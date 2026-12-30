---
title: 式と演算子
genre: programming
---

本章では、JavaScript言語のすべての演算子、式及びキーワードについて記述する。

## [カテゴリー別の式と演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#expressions_and_operators_by_category)

アルファベット順の一覧については、左側のサイドバーを参照のこと。

### [一次式](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#primary_expressions)

JavaScriptにおける基本的なキーワード及び一般的な式。これらの式は最も高い優先順位を持つ（[演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Operator_precedence)よりも高い）。

[`this`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this)`this`キーワードは、実行コンテキストの特別なプロパティを参照する。[リテラル](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Lexical_grammar#literals)基本的な`null`、論理値、数値及び文字列のリテラル。[`[]`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)配列初期化子／リテラル構文。[`{}`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Object_initializer)オブジェクト初期化子／リテラル構文。[`function`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/function)`function`キーワードは関数式を定義する。[`class`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/class)`class`キーワードはクラス式を定義する。[`function*`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/function*)`function*`キーワードはジェネレーター関数式を定義する。[`async function`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/async_function)`async function`は非同期関数式を定義する。[`async function*`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/async_function*)`async function*`キーワードは非同期ジェネレーター関数式を定義する。[`/ab+c/i`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp)正規表現リテラル構文。[``string``](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Template_literals)テンプレートリテラル構文。[`( )`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Grouping)グループ化演算子。

### [左辺式](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#left-hand-side_expressions)

左辺値は代入の対象である。

[プロパティアクセサー](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Property_accessors)メンバー演算子は、オブジェクトのプロパティ又はメソッドへのアクセスを提供する（`object.property`及び`object["property"]`）。[`?.`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Optional_chaining)オプショナルチェーン演算子は、参照が[nullish値](https://developer.mozilla.org/en-US/docs/Glossary/Nullish)（[`null`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/null)又は[`undefined`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/undefined)）である場合に、エラーを発生させる代わりに`undefined`を返す。[`new`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new)`new`演算子はコンストラクターのインスタンスを生成する。[`new.target`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new.target)コンストラクター内において、`new.target`は[`new`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/new)によって呼び出されたコンストラクターを参照する。[`import.meta`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import.meta)JavaScriptモジュールに対してコンテキスト固有のメタデータを公開するオブジェクト。[`super`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/super)`super`キーワードは、親コンストラクターを呼び出し、又は親オブジェクトのプロパティへのアクセスを可能にする。[`import()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import)`import()`構文は、モジュールではない可能性のある環境に、モジュールを非同期かつ動的に読み込むことを可能にする。

### [インクリメントとデクリメント](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#increment_and_decrement)

後置／前置インクリメント演算子及び後置／前置デクリメント演算子。

[`A++`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Increment)後置インクリメント演算子。[`A--`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Decrement)後置デクリメント演算子。[`++A`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Increment)前置インクリメント演算子。[`--A`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Decrement)前置デクリメント演算子。

### [単項演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#unary_operators)

単項演算とは、オペランドを1つだけ持つ演算である。

[`delete`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/delete)`delete`演算子はオブジェクトからプロパティを削除する。[`void`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/void)`void`演算子は式を評価し、その戻り値を破棄する。[`typeof`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof)`typeof`演算子は、与えられたオブジェクトの型を判定する。[`+`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Unary_plus)単項プラス演算子は、オペランドをNumber型に変換する。[`-`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Unary_negation)単項マイナス演算子は、オペランドをNumber型に変換した上で、その符号を反転する。[`~`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Bitwise_NOT)ビット否定演算子。[`!`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_NOT)論理否定演算子。[`await`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/await)非同期関数を一時停止及び再開し、プロミスの履行／拒否を待機する。

### [算術演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#arithmetic_operators)

算術演算子は、数値（リテラル又は変数）をオペランドとして受け取り、単一の数値を返す。

- [`*`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Exponentiation)
    
    べき乗演算子。
    
    - [``](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Multiplication)
    
    乗算演算子。
    
    [`/`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Division)
    
    除算演算子。
    
    [`%`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Remainder)
    
    剰余演算子。
    
    [`+`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Addition)（プラス）
    
    加算演算子。
    
    - [``](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Subtraction)
    
    減算演算子。
    

### [関係演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#relational_operators)

比較演算子は、オペランドを比較し、その比較が真であるかどうかに基づいて論理値を返す。

[`<`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Less_than)（小なり）小なり演算子。[`>`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Greater_than)（大なり）大なり演算子。[`<=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Less_than_or_equal)小なりイコール演算子。[`>=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Greater_than_or_equal)大なりイコール演算子。[`instanceof`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/instanceof)`instanceof`演算子は、あるオブジェクトが別のオブジェクトのインスタンスであるかどうかを判定する。[`in`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/in)`in`演算子は、オブジェクトが与えられたプロパティを持つかどうかを判定する。

**注：** `=>`は演算子ではなく、[アロー関数](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/Arrow_functions)の記法である。

### [等価演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#equality_operators)

等価演算子の評価結果は、比較が真であるかどうかに基づき、常に論理型となる。

[`==`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Equality)等価演算子。[`!=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Inequality)不等価演算子。[`===`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_equality)厳密等価演算子。[`!==`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_inequality)厳密不等価演算子。

### [ビットシフト演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#bitwise_shift_operators)

オペランドのすべてのビットをシフトする演算。

[`<<`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Left_shift)左ビットシフト演算子。[`>>`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Right_shift)右ビットシフト演算子。[`>>>`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Unsigned_right_shift)符号なし右ビットシフト演算子。

### [二項ビット演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#binary_bitwise_operators)

ビット演算子は、オペランドを32ビット（0と1）の集合として扱い、JavaScriptの標準的な数値を返す。

[`&`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Bitwise_AND)ビット論理積。[`|`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Bitwise_OR)ビット論理和。[`^`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Bitwise_XOR)ビット排他的論理和。

### [二項論理演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#binary_logical_operators)

論理演算子は論理（真偽）値を実装し、[短絡評価](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Operator_precedence#short-circuiting)の動作を持つ。

[`&&`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_AND)論理積。[`||`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR)論理和。[`??`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Nullish_coalescing)Null合体演算子。

### [条件（三項）演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#conditional_ternary_operator)

[`(condition ? ifTrue : ifFalse)`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_operator)条件演算子は、条件の論理値に基づいて2つの値のうちいずれかを返す。

### [代入演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#assignment_operators)

代入演算子は、右オペランドの値に基づいて左オペランドに値を代入する。

[`=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Assignment)代入演算子。[`*=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Multiplication_assignment)乗算代入。[`/=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Division_assignment)除算代入。[`%=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Remainder_assignment)剰余代入。[`+=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Addition_assignment)加算代入。[`-=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Subtraction_assignment)減算代入[`<<=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Left_shift_assignment)左シフト代入。[`>>=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Right_shift_assignment)右シフト代入。[`>>>=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Unsigned_right_shift_assignment)符号なし右シフト代入。[`&=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Bitwise_AND_assignment)ビット論理積代入。[`^=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Bitwise_XOR_assignment)ビット排他的論理和代入。[`|=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Bitwise_OR_assignment)ビット論理和代入。[`**=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Exponentiation_assignment)べき乗代入。[`&&=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_AND_assignment)論理積代入。[`||=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Logical_OR_assignment)論理和代入。[`??=`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Nullish_coalescing_assignment)Null合体代入。[`[a, b] = arr`、`{ a, b } = obj`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Destructuring_assignment)分割代入は、配列リテラル又はオブジェクトリテラルに類似した構文を用いて、配列又はオブジェクトのプロパティを変数に代入することを可能にする。

### [yield演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#yield_operators)

[`yield`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/yield)ジェネレーター関数を一時停止及び再開する。[`yield*`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/yield*)別のジェネレーター関数又は反復可能オブジェクトに委譲する。

### [スプレッド構文](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#spread_syntax)

[`...obj`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Spread_syntax)スプレッド構文は、配列や文字列等の反復可能オブジェクトを、0個以上の引数（関数呼出しの場合）又は要素（配列リテラルの場合）が期待される箇所で展開することを可能にする。オブジェクトリテラルにおいては、スプレッド構文はオブジェクトのプロパティを列挙し、そのキーと値の組を作成中のオブジェクトに追加する。

### [カンマ演算子](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#comma_operator)

[`,`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Comma_operator)カンマ演算子は、単一の文の中で複数の式を評価することを可能にし、最後の式の結果を返す。

## [仕様書](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators#specifications)

仕様書

---

[ECMAScript言語仕様# sec-addition-operator-plus](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-addition-operator-plus)

---

[ECMAScript言語仕様# sec-assignment-operators](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-assignment-operators)

---

[ECMAScript言語仕様# sec-async-function-definitions](https://tc39.es/ecma262/multipage/ecmascript-language-functions-and-classes.html#sec-async-function-definitions)

---

[ECMAScript言語仕様# sec-async-generator-function-definitions](https://tc39.es/ecma262/multipage/ecmascript-language-functions-and-classes.html#sec-async-generator-function-definitions)

---

[ECMAScript言語仕様# prod-BitwiseANDExpression](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#prod-BitwiseANDExpression)

---

[ECMAScript言語仕様# sec-bitwise-not-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-bitwise-not-operator)

---

[ECMAScript言語仕様# prod-BitwiseORExpression](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#prod-BitwiseORExpression)

---

[ECMAScript言語仕様# prod-BitwiseXORExpression](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#prod-BitwiseXORExpression)

---

[ECMAScript言語仕様# sec-class-definitions](https://tc39.es/ecma262/multipage/ecmascript-language-functions-and-classes.html#sec-class-definitions)

---

[ECMAScript言語仕様# sec-comma-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-comma-operator)

---

[ECMAScript言語仕様# sec-conditional-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-conditional-operator)

---

[ECMAScript言語仕様# sec-postfix-decrement-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-postfix-decrement-operator)

---

[ECMAScript言語仕様# sec-delete-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-delete-operator)

---

[ECMAScript言語仕様# sec-destructuring-assignment](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-destructuring-assignment)

---

[ECMAScript言語仕様# sec-destructuring-binding-patterns](https://tc39.es/ecma262/multipage/ecmascript-language-statements-and-declarations.html#sec-destructuring-binding-patterns)

---

[ECMAScript言語仕様# sec-multiplicative-operators](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-multiplicative-operators)

---

[ECMAScript言語仕様# sec-equality-operators](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-equality-operators)

---

[ECMAScript言語仕様# sec-exp-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-exp-operator)

---

[ECMAScript言語仕様# sec-function-definitions](https://tc39.es/ecma262/multipage/ecmascript-language-functions-and-classes.html#sec-function-definitions)

---

[ECMAScript言語仕様# sec-generator-function-definitions](https://tc39.es/ecma262/multipage/ecmascript-language-functions-and-classes.html#sec-generator-function-definitions)

---

[ECMAScript言語仕様# sec-relational-operators](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-relational-operators)

---

[ECMAScript言語仕様# sec-grouping-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-grouping-operator)

---

[ECMAScript言語仕様# sec-import-calls](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-import-calls)

---

[ECMAScript言語仕様# prod-ImportMeta](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#prod-ImportMeta)

---

[HTML Standard# hostgetimportmetaproperties](https://html.spec.whatwg.org/multipage/webappapis.html#hostgetimportmetaproperties)

---

[ECMAScript言語仕様# sec-postfix-increment-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-postfix-increment-operator)

---

[ECMAScript言語仕様# sec-left-shift-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-left-shift-operator)

---

[ECMAScript言語仕様# prod-LogicalANDExpression](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#prod-LogicalANDExpression)

---

[ECMAScript言語仕様# sec-logical-not-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-logical-not-operator)

---

[ECMAScript言語仕様# prod-LogicalORExpression](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#prod-LogicalORExpression)

---

[ECMAScript言語仕様# sec-new-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-new-operator)

---

[ECMAScript言語仕様# sec-built-in-function-objects](https://tc39.es/ecma262/multipage/ordinary-and-exotic-objects-behaviours.html#sec-built-in-function-objects)

---

[ECMAScript言語仕様# sec-null-value](https://tc39.es/ecma262/multipage/overview.html#sec-null-value)

---

[ECMAScript言語仕様# prod-CoalesceExpression](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#prod-CoalesceExpression)

---

[ECMAScript言語仕様# sec-object-initializer](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-object-initializer)

---

[ECMAScript言語仕様# prod-OptionalExpression](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#prod-OptionalExpression)

---

[ECMAScript言語仕様# sec-property-accessors](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-property-accessors)

---

[ECMAScript言語仕様# sec-signed-right-shift-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-signed-right-shift-operator)

---

[ECMAScript言語仕様# prod-SpreadElement](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#prod-SpreadElement)

---

[ECMAScript言語仕様# prod-ArgumentList](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#prod-ArgumentList)

---

[ECMAScript言語仕様# prod-PropertyDefinition](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#prod-PropertyDefinition)

---

[ECMAScript言語仕様# sec-subtraction-operator-minus](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-subtraction-operator-minus)

---

[ECMAScript言語仕様# sec-super-keyword](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-super-keyword)

---

[ECMAScript言語仕様# sec-this-keyword](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-this-keyword)

---

[ECMAScript言語仕様# sec-typeof-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-typeof-operator)

---

[ECMAScript言語仕様# sec-unary-minus-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-unary-minus-operator)

---

[ECMAScript言語仕様# sec-unary-plus-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-unary-plus-operator)

---

[ECMAScript言語仕様# sec-unsigned-right-shift-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-unsigned-right-shift-operator)

---

[ECMAScript言語仕様# sec-void-operator](https://tc39.es/ecma262/multipage/ecmascript-language-expressions.html#sec-void-operator)

---

[ECMAScript言語仕様# prod-YieldExpression](https://tc39.es/ecma262/multipage/ecmascript-language-functions-and-classes.html#prod-YieldExpression)

---

[ECMAScript言語仕様# sec-generator-function-definitions-runtime-semantics-evaluation](https://tc39.es/ecma262/multipage/ecmascript-language-functions-and-classes.html#sec-generator-function-definitions-runtime-semantics-evaluation)

---

---

# 標準組み込みオブジェクト

本章では、JavaScriptのすべての標準組み込みオブジェクトについて、そのメソッド及びプロパティを含めて記述する。

ここでいう「グローバルオブジェクト」（又は標準組み込みオブジェクト）という用語を、**グローバルオブジェクトそのもの**と混同してはならない。ここでの「グローバルオブジェクト」とは、**グローバルスコープ内のオブジェクト**を指す。

**グローバルオブジェクト**自体には、グローバルスコープにおいて[`this`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/this)演算子を用いてアクセスすることができる。実際、グローバルスコープは、継承されたプロパティがある場合はそれも含め、グローバルオブジェクトのプロパティ**から構成される**。

グローバルスコープ内のその他のオブジェクトは、[ユーザースクリプトによって作成される](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Working_with_objects#creating_new_objects)か、ホストアプリケーションによって提供される。ブラウザーコンテキストで利用可能なホストオブジェクトについては、[APIリファレンス](https://developer.mozilla.org/en-US/docs/Web/API)に記述されている。

[DOM](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)とコア[JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript)との区別に関する詳細については、[JavaScript技術概説](https://developer.mozilla.org/en-US/docs/Web/JavaScript/JavaScript_technologies_overview)を参照のこと。

## [カテゴリー別の標準オブジェクト](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects#standard_objects_by_category)

### [値プロパティ](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects#value_properties)

これらのグローバルプロパティは単純な値を返す。これらはプロパティやメソッドを持たない。

- [`globalThis`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/globalThis)
- [`Infinity`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity)
- [`NaN`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/NaN)
- [`undefined`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/undefined)

### [関数プロパティ](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects#function_properties)

これらのグローバル関数（オブジェクト上ではなくグローバルに呼び出される関数）は、その結果を呼出し元に直接返す。

- [`eval()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/eval)
- [`isFinite()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/isFinite)
- [`isNaN()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/isNaN)
- [`parseFloat()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/parseFloat)
- [`parseInt()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/parseInt)
- [`decodeURI()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/decodeURI)
- [`decodeURIComponent()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/decodeURIComponent)
- [`encodeURI()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/encodeURI)
- [`encodeURIComponent()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/encodeURIComponent)
- [`escape()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/escape)
    
    非推奨
    
- [`unescape()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/unescape)
    
    非推奨
    

### [基本オブジェクト](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects#fundamental_objects)

これらのオブジェクトは、言語の基本的な構成要素を表す。

- [`Object`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object)
- [`Function`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function)
- [`Boolean`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Boolean)
- [`Symbol`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol)

### [エラーオブジェクト](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects#error_objects)

エラーオブジェクトは、基本オブジェクトの特殊な一種である。これには、基本的な[`Error`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)型のほか、幾つかの特化したエラー型が含まれる。

- [`Error`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error)
- [`AggregateError`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AggregateError)
- [`EvalError`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/EvalError)
- [`RangeError`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RangeError)
- [`ReferenceError`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ReferenceError)
- [`SyntaxError`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
- [`TypeError`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypeError)
- [`URIError`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/URIError)
- [`InternalError`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/InternalError)
    
    非標準
    

### [数値と日付](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects#numbers_and_dates)

これらは、数値、日付及び数学的計算を表す基本オブジェクトである。

- [`Number`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number)
- [`BigInt`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt)
- [`Math`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math)
- [`Date`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)

### [テキスト処理](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects#text_processing)

これらのオブジェクトは、文字列を表し、その操作をサポートする。

- [`String`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String)
- [`RegExp`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp)

### [インデックス付きコレクション](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects#indexed_collections)

これらのオブジェクトは、インデックス値によって順序付けられたデータのコレクションを表す。これには（型付き）配列及び配列様の構造が含まれる。

- [`Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)
- [`Int8Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Int8Array)
- [`Uint8Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array)
- [`Uint8ClampedArray`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8ClampedArray)
- [`Int16Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Int16Array)
- [`Uint16Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint16Array)
- [`Int32Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Int32Array)
- [`Uint32Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint32Array)
- [`BigInt64Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt64Array)
- [`BigUint64Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigUint64Array)
- [`Float16Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Float16Array)
- [`Float32Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Float32Array)
- [`Float64Array`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Float64Array)

### [キー付きコレクション](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects#keyed_collections)

これらのオブジェクトは、キーを使用するコレクションを表す。反復可能なコレクション（[`Map`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map)及び[`Set`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set)）は、挿入順に容易に反復処理できる要素を含む。

- [`Map`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map)
- [`Set`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set)
- [`WeakMap`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakMap)
- [`WeakSet`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakSet)

### [構造化データ](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects#structured_data)

これらのオブジェクトは、構造化データバッファー及びJavaScript Object Notation（JSON）を用いて符号化されたデータを表し、それらと相互作用する。

- [`ArrayBuffer`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer)
- [`SharedArrayBuffer`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SharedArrayBuffer)
- [`DataView`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/DataView)
- [`Atomics`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Atomics)
- [`JSON`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON)

### [メモリー管理](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects#managing_memory)

これらのオブジェクトは、ガベージコレクションの仕組みと相互作用する。

- [`WeakRef`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakRef)
- [`FinalizationRegistry`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/FinalizationRegistry)

### [制御抽象化オブジェクト](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects#control_abstraction_objects)

制御抽象化は、コード、特に非同期コードを構造化するのに役立つ（例えば、深く入れ子になったコールバックを使用せずに済む）。

- [`Iterator`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator)
- [`AsyncIterator`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncIterator)
- [`Promise`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise)
- [`GeneratorFunction`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/GeneratorFunction)
- [`AsyncGeneratorFunction`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction)
- [`Generator`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Generator)
- [`AsyncGenerator`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGenerator)
- [`AsyncFunction`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncFunction)

### [リフレクション](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects#reflection)

- [`Reflect`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Reflect)
- [`Proxy`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy)

### [国際化](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects#internationalization)

言語に依存する機能のための、ECMAScriptコアへの追加。

- [`Intl`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl)
- [`Intl.Collator`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Collator)
- [`Intl.DateTimeFormat`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat)
- [`Intl.DisplayNames`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DisplayNames)
- [`Intl.DurationFormat`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DurationFormat)
- [`Intl.ListFormat`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/ListFormat)
- [`Intl.Locale`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Locale)
- [`Intl.NumberFormat`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat)
- [`Intl.PluralRules`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/PluralRules)
- [`Intl.RelativeTimeFormat`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/RelativeTimeFormat)
- [`Intl.Segmenter`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter)
