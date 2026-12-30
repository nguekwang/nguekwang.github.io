---
title: Data type -JS
genre: programming
---

Data Types Available in JavaScript

# Primitive type in JavaScript


String | Text string: Enclosed in single quotes (' '), double quotes (" "), or backticks (` `).
Number | Numeric value:
A number from ($-(2^{53}-1)$ to $(2^{53}-1)$ (integer or floating-point number).
$\text{Cf. }2^{53} - 1$ = $9007199254740991$.
BigInt | Arbitrary-size integer.
Boolean | True/false value.
null | Null value: Represents an empty (non-existent) value.
undefined | Undefined: Represents a value that is not defined.
Symbol | Symbol: A unique and immutable value.

### String
Escaped Sequences List
| Escaped Sequence | Meaning |
| --- | --- |
| `\b` | Backspace |
| `\t` | Horizontal Tab |
| `\v` | Vertical Tab |
| `\n` | New Line |
| `\r` | Carriage Return |
| `\f` | Form Feed |
| `\"` | Double Quote |
| `\'` | Single Quote |
| `\`` | Backquote |
| `\\` | Backslash |
| `\0` | NULL Character |
| `\xXX` | Latin-1 Character Represented by 2 Hex Digits |
| `\uXXXX` | Unicode Character Represented by 4 Hex Digits |
| `\u{XXXXXX}` | Unicode Character Represented by Code Points |

### Number
In JS, Integer and Float aren’t distinguished.

#### Float number

`0.n` or `.n`

#### Exponent where base is 10

`eN` represents $10^N$ where $N\in\mathbb{Z}$

Example(to express $3\times 10^4$)

```jsx
console.log(3e4);
```

`![Screenshot 2024-09-01 at 17.06.06.png](https://prod-files-secure.s3.us-west-2.amazonaws.com/d36be01f-c315-4c3e-890b-9b2043984cc4/2db1c2ad-da0e-4bfc-8ef4-1ef06a31c568/Screenshot_2024-09-01_at_17.06.06.png)`

`e+15` represents $10^{15}$ here thus the above number indicates $9.0071993\times 10^{15}$

## Decimal(Start with number not 0)

## Binary(Start with `0b`/`0B`)

## Octal(Start with `0o`/`0O`)

## Hexadecimal(Start with `0x`/`0X`)


### BigInt
```mermaid
graph TD
	n[Number]
  i[Int]
  f[Float]
  b[BigInt]
  n --> i
  n --> f
  i --> b
```

To handle integers out of range of ordinary `Number` type, we need to use `BigInt` type.

The range of numbers in JavaScript is limited by the IEEE 754 double-precision floating-point format. Here are the key points:

- **Largest safe integer:** `Number.MAX_SAFE_INTEGER` (2^53 - 1 or 9,007,199,254,740,991)
- **Smallest safe integer:** `Number.MIN_SAFE_INTEGER` (-2^53 + 1 or -9,007,199,254,740,991)
- **Maximum value:** `Number.MAX_VALUE` (approximately 1.8 x 10^308)
- **Minimum value:** `Number.MIN_VALUE` (approximately 5 x 10^-324, closest to zero)

### Boolean
We dive deeper into in the section of conditional branch.

### null
Explicitly indicates that it does not hold a reference, or that the contents of the variable are empty.

`![Screenshot 2024-09-01 at 17.12.34.png](https://prod-files-secure.s3.us-west-2.amazonaws.com/d36be01f-c315-4c3e-890b-9b2043984cc4/44b935af-8e2b-46d8-912a-57f180f394e4/Screenshot_2024-09-01_at_17.12.34.png)`

- `typeof null`
    
    NetscapeのJavaScriptでは、`typeof null === 'object'`となるバグがあった。
    
    しかし、このバグを修正するとJavaScriptコードに影響が出るため修正が見送られ、現在の挙動(typeof nullがobjectを返す)使用になっています。
    
    This is a known quirk in JavaScript.

### undefined
When the variable or constant without value is called, the program add undefined type to it.

### Symbol
3.6.6　シンボル（Symbol） レベルアップ 初心者はスキップ可能 使用頻度低 シンボル（Symbol）は、ES6で追加された非常に特殊な型です。シンボル型はプリミティブ型に分類されますが、オブジェクトに深く関係するため、ここで説明していきます。 シンボルは、オブジェクトのプロパティに設定するための一意の値を生成するときに使います。「一意」とは、決して他の値と重複しないことが担保されていることを意味します。そのため、シンボルを使って設定したプロパティは、決して他のプロパティと重複することがありません。 それでは、シンボルの定義方法から確認していきましょう。 構文 シンボルの定義方法  let 変数名 = Symbol( [ "ラベル" ] );
ラベル　：コンソールでデバッグするときに表示されるラベル名。ラベル名が同じでも、シンボルの値は異なる点に注意が必要です。
シンボルを定義するには、Symbol()を実行します。このとき、ラベルを渡すことができますが、ラベルの値が同じでも生成される値は異なります。ラベルは、あくまでコンソール上でシンボルを区別するための目印です。 シンボルに渡すラベルは目印

console.log( Symbol() );

Symbol() ───どのシンボルかわからない！
console.log( Symbol( "ラベルは目印" ) );
Symbol( ラベルは目印 ) ───どのシンボルかわかる！ それでは、オブジェクトのプロパティとしてシンボルを使ってみましょう。 シンボルを使ってプロパティを設定（symbol.html）  let mySymbl1 = Symbol(); ───あるSymbolの値
let mySymbl2 = Symbol(); ───別のSymbolの値
　
const obj = {
`[ mySymbl1 ]: "値１", ───シンボルをキーにプロパティを定義`
 mySymbl2  { console.log( "こんにちは" ); } ───シンボルをキーにメソッドを定義
};
　
console.log( obj[ mySymbl1 ] ); ───シンボルをキーに値を取得
値１
　
obj mySymbl2 ; ───シンボルをキーにメソッドを実行
こんにちは シンボルを使ってプロパティを指定する場合は、必ずブラケット記法を使用する必要があります。ドット記法では指定できないので注意しましょう。

`![Screenshot 2024-09-01 at 17.22.09.png](https://prod-files-secure.s3.us-west-2.amazonaws.com/d36be01f-c315-4c3e-890b-9b2043984cc4/7d43651d-e9a4-4b51-840b-050de22ba1b2/Screenshot_2024-09-01_at_17.22.09.png)`

`![Screenshot 2024-09-01 at 17.21.48.png](https://prod-files-secure.s3.us-west-2.amazonaws.com/d36be01f-c315-4c3e-890b-9b2043984cc4/4ddef323-03a3-4676-b659-e10dec43baf7/Screenshot_2024-09-01_at_17.21.48.png)`

## Data type table
| Data Type | Literal(How to write data types in source code.) | Concatinate | 型変換 |
| --- | --- | --- | --- |
| **String** | `‘’`, `“”`, ```` (ES6 and later. variables or constants can be inserted into ``${ }``)
If the opening and closing quotes do not match, an error will occur.
シングルクォートやダブルクォートを文字列に含める時は、文字列に含めたいクォートの種類と別のクォートで全体を囲む。
もしダブルクォートの中でダブルクォートを文字として表示したい場合には、`\`を使う。 | `+`を間につける | `String()` |
| **Number** | Write the number as is. |  | `Number()` (Error: `NaN`) |
| **BigInt** | Write a number followed by `n`. |  | `BigInt()` |
| **Boolean** | `true` / `false` |  | `Boolean()` |
| **null** | `null` |  | `= null;` |
| **undefined** |  |  | `= undefined;` |
| **Symbol** |  |  | `Symbol()` |










## `null` and `undefined`

- **`null`**: It is an intentional absence of any object value. It's an assignment value that can be assigned to a variable to indicate that it has no value.
- **`undefined`**: This means that a variable has been declared but has not yet been assigned a value. It can also mean that a property does not exist or that a function does not return a value.

not directly stored in the memory location of a variable, but rather hold a reference to the memory location where the data is actually stored.

# 2 Non-primitive type (reference types) in JavaScript

﻿Title,Executable
Object[Collection],No
Map,No
WeakMap[Collection],No
Array[Collection],No
Set[Collection],No
WeakSet[Collection],No
Function,Yes
Promise,No
TypedArray,No
Error,No

# Non-primitive types

Non-primitive types, also called reference types, are held by reference rather than by value. The object is the base non-primitive type; specialized forms build on it.

- `error/` covers the `Error` type and its subclasses.

# Map

Executable: No

- A collection of key-value pairs where keys can be of any data type.
- Maintains the insertion order of its elements.

# WeakMap[Collection]

Executable: No

- Similar to `Map` but allows garbage collection of its keys.
- Only accepts objects as keys and does not prevent them from being garbage-collected.

# Set[Collection]

Executable: No

- A collection of unique values of any type, whether primitive or object.
- Does not allow duplicate values.

一意の値を格納する

```jsx
const Set mySet = new Set();
```

## Initialization

`empty`

```jsx
const mySet = new Set();
```

`Convert an iterable object into a set`

```jsx
const myNonIterable = new Set(myIterable);
```

##

# WeakSet[Collection]

Executable: No

- Similar to `Set`, but it only stores objects and does not prevent them from being garbage-collected.

# Function

Executable: Yes

- Functions in JavaScript are first-class objects and can be assigned to variables, passed as arguments, and returned from other functions.

A special type of object that is callable.

the main difference between function and the other object is whether it can be executed (executable objects have `()` at the end).

`function(){}`

# Promise

Executable: No

- An object representing the eventual completion (or failure) of an asynchronous operation.
- Provides methods for chaining asynchronous operations.

# TypedArray

Executable: No

Objects that provide a mechanism for accessing raw binary data.
- Examples include `Int8Array`, `Uint8Array`, `Float32Array`, etc.

# Error

Executable: No

Represents an error object that can be thrown or caught during runtime.
- Includes subtypes like `TypeError`, `ReferenceError`, `SyntaxError`, etc.

# Error

`Error` is the base type for exceptions. It carries a message and a stack trace, and subclasses such as `TypeError` and `RangeError` mark specific failures. Errors are raised with `throw` and caught in a `try` / `catch` block; see `../../../stx-identifier/exception-handling.md`.

- `error-type-in-javascript.md` covers the built-in error types.

# Error type in JavaScript

JavaScriptエンジンが自動的に発生させる例外

開発者が明示的に発生させる例外(`throw`を使う)

Errorオブジェクトを開発者自身で作ることも可能！

# ReferenceError

# SyntaxError

# TypeError

---
layout: '@layout/Layout.astro'
---
This page serves as a quick overview of various JavaScript language features, written for readers with background in other languages, such as C or Java.

# Data types
**「データ型」。**それはどんな言語においても重要な構成要素です。JavaScriptのプログラムでは多様な値を操作しますが、それらの全ての「値」が何かしらの「型」に属します。
JavaScriptには7種類の「型」があります。

## Number
used for all number values (integer and floating point) except for very big integers.

## BigInt
used for arbitrarily large integers.

## String
used to store text.

## Boolean
true and false — usually used for conditional logic.

## Symbol
used for creating unique identifiers that won't collide.

## Undefined
indicating that a variable has not been assigned a value.

## Null
indicating a deliberate non-value.

Everything else is known as an Object. Common object types include:

## Function
## Array
## Date
## RegExp
## Error
