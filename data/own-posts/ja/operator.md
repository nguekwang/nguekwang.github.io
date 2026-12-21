---
title: Operator
genre: programming
---

An operator takes one or more operands, performs an operation, and returns a single value. This page covers how operators are ordered and grouped; the per-operator reference lives in `list/`.

**Operand & Operator**: in `1 + 2`, `1` and `2` are the operands and `+` is the operator. An operator performs a computation and returns a value — if the result of a computation looks wrong, run it in the console to check its behavior directly.

```text
          演算子
            |
  +---+   +---+   +---+
  | 1 |   | + |   | 2 |
  +---+   +---+   +---+
    |               |
オペランド      オペランド
```

## Precedence and associativity

Two rules decide the order in which operators in one expression run.

- Precedence: the operator with the higher precedence runs first. In `a = 1 + 2`, `+` (precedence 14) runs before `=` (precedence 2).
- Associativity: when two operators share the same precedence, associativity decides the direction. Left-to-right runs the leftmost first; right-to-left runs the rightmost first.

The full precedence table follows, ordered from the highest precedence to the lowest.

| Operator | Description | Precedence | Associativity | Type |
| --- | --- | --- | --- | --- |
| (...) | Grouping | 21 | None |   |
| new ... ( ... ) | new (with argument list) | 20 | None |   |
| ... . ... | Member Access | 20 | Left to Right | Data Type |
| ?. | Optional Chaining | 20 | Left to Right | After ES6, Data Type |
| ... [ ... ] | Computed Member Access | 20 | Left to Right | Data Type |
| ... ( ... ) | Function Call | 20 | Left to Right |   |
| new ... | new (without argument list) | 19 | Right to Left |   |
| ... ++ | Postfix Increment | 18 | None | Arithmetic |
| ... -- |   | 18 | None | Arithmetic |
| await ... | await | 17 | Right to Left |   |
| ++ ... | Prefix Increment | 17 | Right to Left | Arithmetic |
| ! ... | Logical NOT | 17 | Right to Left | Unary |
| delete ... | Delete propety of object | 17 | Right to Left | Unary |
| typeof ... | Check the data type of value | 17 | Right to Left | Unary |
| - ... | Converts data of any type into a numeric data type Then changes the sign to negative | 17 | Right to Left | Unary |
| ~ ... | Bitwise NOT | 17 | Right to Left | Bitwise Operation |
| void ... | void | 17 | Right to Left |   |
| -- ... | Prefix Decrement | 17 | Right to Left | Arithmetic |
| + ... | Converts data of any type into a numeric data type | 17 | Right to Left | Unary |
| ... ** ... |   | 16 | Right to Left | Arithmetic |
| ... % ... | Modulo | 15 | Left to Right | Arithmetic |
| ... * ... |   | 15 | Left to Right | Arithmetic |
| ... / ... |   | 15 | Left to Right | Arithmetic |
| ... - ... |   | 14 | Left to Right | Arithmetic |
| ... + ... |   | 14 | Left to Right | Arithmetic |
| ... >> ... | Right Bitwise Shift | 13 | Left to Right | Bitwise Operation |
| ... << ... | Left Bitwise Shift | 13 | Left to Right | Bitwise Operation |
| ... >>> ... | Unsigned Right Bitwise Shift | 13 | Left to Right | Bitwise Operation |
| ... instanceof ... | instanceof | 12 | Left to Right |   |
| ... in ... | あるプロパティがあるオブジェクトのsubsetであることの確認 | 12 | Left to Right | Relational |
| ... >= ... | Greater Than or Equal | 12 | Left to Right | Relational |
| ... > ... | Greater Than | 12 | Left to Right | Relational |
| ... < ... | Less Than | 12 | Left to Right | Relational |
| ... <= ... | Less Than or Equal | 12 | Left to Right | Relational |
| ... === ... | Strict Equality | 11 | Left to Right | Equality |
| ... !== ... | Strict Inequality | 11 | Left to Right | Equality |
| ... == ... | Equality | 11 | Left to Right | Equality |
| ... != ... | Inequality | 11 | Left to Right | Equality |
| ... & ... | Bitwise AND | 10 | Left to Right | Bitwise Operation |
| ... ^ ... | Bitwise XOR | 9 | Left to Right | Bitwise Operation |
| \|... | Bitwise OR | 8 | Left to Right | Bitwise Operation |
| ... && ... | Logical AND | 7 | Left to Right | Logic |
| … \|\| ... | Logical OR | 6 | Left to Right | Logic |
| ... ?? ... | Nullish Coalescing | 5 | Left to Right | After ES6 |
| ... ? ... : ... | Conditional | 4 | Right to Left | Ternary |
| …??=… | Self-assignment | 3 | Right to Left | After ES6, Assignment |
| …\|\|=… | Assignment | 3 | Right to Left | Assignment, Logic |
| …&&=… | Assignment | 3 | Right to Left | Assignment, Logic |
| …\|=… | Assignment | 3 | Right to Left | Assignment, Bitwise Operation |
| ... ^= ... | Assignment | 3 | Right to Left | Assignment, Bitwise Operation |
| ... &= ... | Assignment | 3 | Right to Left | Assignment, Bitwise Operation |
| ... >>>= ... | Assignment | 3 | Right to Left | Assignment, Bitwise Operation |
| ... >>= ... | Assignment | 3 | Right to Left | Assignment, Bitwise Operation |
| ... <<= ... | Assignment | 3 | Right to Left | Assignment, Bitwise Operation |
| ... %= ... | Assignment | 3 | Right to Left | Assignment |
| ... /= ... | Assignment | 3 | Right to Left | Assignment |
| ... *= ... | Assignment | 3 | Right to Left | Assignment |
| ... **= ... | Assignment | 3 | Right to Left | Assignment |
| ... -= ... | Assignment | 3 | Right to Left | Assignment |
| ... += ... | Assignment | 3 | Right to Left | Assignment |
| ... = ... | Assignment | 3 | Right to Left | Assignment |
| yield ... | yield | 2 | Right to Left |   |
| yield* ... | yield* | 2 | Right to Left |   |
| ... , ... | Comma/Sequence | 1 | Left to Right | Comma |

## Classification

The axis is the number of operands and the kind of operation.

| Group | Members |
| --- | --- |
| Unary | Prefix and postfix operators that take one operand, such as `!`, `typeof`, `++` |
| Binary: arithmetic | `+`, `-`, `*`, `/`, `%`, `**` |
| Binary: equality | `===`, `==`, `!==`, `!=` |
| Binary: relational | `<`, `<=`, `>`, `>=`, `in`, `instanceof` |
| Binary: assignment | `=` and its self-assigning forms such as `+=`, `&&=` |
| Binary: logic | `&&`, `||`, `??` |
| Binary: bitwise | `&`, `|`, `^`, `~`, `<<`, `>>`, `>>>` |
| Comma | `,` |
| Ternary | `? :` |

## Equality

`===` compares value and type. `==` converts the operands to a common type before comparing values; the conversion rules are intricate, so prefer `===`. For non-primitive data, equality compares the memory address the object is stored at, not its contents.

## Truthy and falsy

A value used where a boolean is expected is coerced to `true` (truthy) or `false` (falsy).

| Type | Truthy | Falsy |
| --- | --- | --- |
| String | Any non-empty string | `""` |
| Number | Any value except the falsy ones | `0`, `-0`, `NaN` |
| BigInt | Any value except `0n` | `0n` |
| Boolean | `true` | `false` |
| `null` | Never | `null` |
| `undefined` | Never | `undefined` |

## Logical operator evaluation

`&&` and `||` return one of their operands, not a bare boolean.

- `&&` evaluates left to right, returns the first falsy operand, or the last operand if none is falsy.
- `||` evaluates left to right, returns the first truthy operand, or the last operand if none is truthy.

Wrap the result in `Boolean()` when an explicit `true` or `false` is needed.

## Bitwise operators

| Operation | Description | JavaScript |
| --- | --- | --- |
| AND | Binary AND between two numbers | `a & b` |
| OR | Binary OR between two numbers | `a \| b` |
| XOR | Binary XOR between two numbers | `a ^ b` |
| NOT | Binary NOT, inverts all bits | `~a` |
| Left shift | Shifts bits to the left | `a << n` |
| Right shift | Shifts bits to the right | `a >> n` |
| Unsigned right shift | Shifts right, filling zeros | `a >>> n` |

## Reference

`list/` holds one file per operator, named by the operator's spelled-out form.

---

## Additional Operator Examples

# Operator list

One file per JavaScript operator, named by the spelled-out form of its symbol. `operand-*` marks where an operand sits relative to the symbol, so `operand-plus-operand.md` is the binary `+` and `plus-plus-operand.md` is the prefix `++`. See `../CLAUDE.md` for the precedence table and the grouping.

# await ...

Associativity: Right to Left
Description: await
Precedence: 17

# delete ...

Associativity: Right to Left
Description: Delete propety of object
Precedence: 17
Type: Unary

# ! ...

Associativity: Right to Left
Description: Logical NOT
Precedence: 17
Type: Unary

# -- ...

Associativity: Right to Left
Description: Prefix Decrement
Precedence: 17
Type: Arithmetic

The operator is applied *before* the value is returned. The variable is decremented first, and then the new, updated value is used in the expression.

```jsx
let a = 0;
b = --a;
// `--` takes `a` and subtract 1 from it
```

```js
let c = 5;
let d = --c; // c becomes 4, then d is set to 4
console.log({ c, d }); // { c: 4, d: 4 }
```

# - ...

Associativity: Right to Left
Description: Converts data of any type into a numeric data type
Then changes the sign to negative
Precedence: 17
Type: Unary

# new ... ( ... )

Associativity: None
Description: new (with argument list)
Precedence: 20

# new ...

Associativity: Right to Left
Description: new (without argument list)
Precedence: 19

# ... && ...

Associativity: Left to Right
Description: Logical AND
Precedence: 7
Type: Logic

```jsx
console.log(true && true);
// true

cosole.log(true && false);
// false

console.log(false && true);
// false

console.log(false && false);
// false
```

# ... &= ...

Associativity: Right to Left
Description: Assignment
Precedence: 3
Type: Assignment, Bitwise Operation

# ... & ...

Associativity: Left to Right
Description: Bitwise AND
Precedence: 10
Type: Bitwise Operation

# ... **= ...

Associativity: Right to Left
Description: Assignment
Precedence: 3
Type: Assignment

```jsx
let a = 3;
a **= 2;

// `**=` takes `2` and その数だけ`a`を累乗する
// Then, assign the result of it to `a`
```

# ... *= ...

Associativity: Right to Left
Description: Assignment
Precedence: 3
Type: Assignment

```jsx
let a = 2;
a *= 3;

// `+=` takes `1` and multiply `a` by it
// Then, assign the result of it to `a`
```

# ... ^= ...

Associativity: Right to Left
Description: Assignment
Precedence: 3
Type: Assignment, Bitwise Operation

# ... ^ ...

Associativity: Left to Right
Description: Bitwise XOR
Precedence: 9
Type: Bitwise Operation

# ... , ...

Associativity: Left to Right
Description: Comma/Sequence
Precedence: 1
Type: Comma

# ... === ...

Associativity: Left to Right
Description: Strict Equality
Precedence: 11
Type: Equality

# ... == ...

Associativity: Left to Right
Description: Equality
Precedence: 11
Type: Equality

# ... = ...

Associativity: Right to Left
Description: Assignment
Precedence: 3
Type: Assignment

```jsx
a = 1
// 右のオペランドを左のオペランドに代入する
```

# ... != ...

Associativity: Left to Right
Description: Inequality
Precedence: 11
Type: Equality

# ... !== ...

Associativity: Left to Right
Description: Strict Inequality
Precedence: 11
Type: Equality

# ... >= ...

Associativity: Left to Right
Description: Greater Than or Equal
Precedence: 12
Type: Relational

# ... >>= ...

Associativity: Right to Left
Description: Assignment
Precedence: 3
Type: Assignment, Bitwise Operation

# ... >>>= ...

Associativity: Right to Left
Description: Assignment
Precedence: 3
Type: Assignment, Bitwise Operation

# ... -= ...

Associativity: Right to Left
Description: Assignment
Precedence: 3
Type: Assignment

```jsx
let a = 0;
a -= 1;

// `-=` takes `1` and substract it from `a`
// Then, assign the result of it to `a`
```

# ... --

Associativity: None
Precedence: 18
Type: Arithmetic

Postfix Decrement
The operator is applied *after* the value is returned: the original value is used in the expression first, then the variable is decremented.

```js
let m = 5;
let n = m--; // n is set to 5, then m becomes 4
console.log({ m, n }); // { m: 4, n: 5 }
```

# ... - ...

Associativity: Left to Right
Precedence: 14
Type: Arithmetic

Subtraction

# ... in ...

Associativity: Left to Right
Description: あるプロパティがあるオブジェクトのsubsetであることの確認
Precedence: 12
Type: Relational

# ... instanceof ...

Associativity: Left to Right
Description: instanceof
Precedence: 12

# ... <<= ...

Associativity: Right to Left
Description: Assignment
Precedence: 3
Type: Assignment, Bitwise Operation

# ... ( ... )

Associativity: Left to Right
Description: Function Call
Precedence: 20

# ... %= ...

Associativity: Right to Left
Description: Assignment
Precedence: 3
Type: Assignment

```jsx
let a = 10;
a %= 3;

// `%=` takes 3 as divider of `a` and calculate the modulo of it.
// Then assign the result of it to `a`
```

# ... % ...

Associativity: Left to Right
Description: Modulo
Precedence: 15
Type: Arithmetic

```jsx
10 % 3
// Take 10 and process it with 3
```

# ... += ...

Associativity: Right to Left
Description: Assignment
Precedence: 3
Type: Assignment

```jsx
let a = 0;
a += 1;

// `+=` takes `1` and add it to `a`
// Then, assign the result of it to `a`
```

# ... + ...

Associativity: Left to Right
Precedence: 14
Type: Arithmetic

Addition

# ... ++

Associativity: None
Description: Postfix Increment
Precedence: 18
Type: Arithmetic

```jsx
let a = 0;
let b = a++;
// 
```
The operator is applied *after* the value is returned: the original value is used in the expression first, then the variable is incremented.

```js
let x = 5;
let y = x++; // y is set to 5, then x becomes 6
console.log({ x, y }); // { x: 6, y: 5 }
```

# ... /= ...

Associativity: Right to Left
Description: Assignment
Precedence: 3
Type: Assignment

```jsx
let a = 6;
a += 2;

// `/=` takes `2` and divide `a` with it
// Then, assign the result of it to `a`
```

# ... <= ...

Associativity: Left to Right
Description: Less Than or Equal
Precedence: 12
Type: Relational

# ... [ ... ]

Associativity: Left to Right
Description: Computed Member Access
Precedence: 20
Type: Data Type

# (...)

Associativity: None
Description: Grouping
Precedence: 21

# + ...

Associativity: Right to Left
Description: Converts data of any type into a numeric data type
Precedence: 17
Type: Unary

# ++ ...

Associativity: Right to Left
Description: Prefix Increment
Precedence: 17
Type: Arithmetic

```jsx
a = 0;
b = ++a
// `++` takes `a` and add 1 to it.
```
The operator is applied *before* the value is returned: the variable is incremented first, then the new value is used in the expression.

```js
let a = 5;
let b = ++a; // a becomes 6, then b is set to 6
console.log({ a, b }); // { a: 6, b: 6 }
```

# ~ ...

Associativity: Right to Left
Description: Bitwise NOT
Precedence: 17
Type: Bitwise Operation

# typeof ...

Associativity: Right to Left
Description: Check the data type of value
Precedence: 17
Type: Unary

# void ...

Associativity: Right to Left
Description: void
Precedence: 17

# yield* ...

Associativity: Right to Left
Description: yield*
Precedence: 2

# yield ...

Associativity: Right to Left
Description: yield
Precedence: 2

---

## Operator Reference & Cross-Language Comparison

- Operand & Operator
    
    `![1000011404.png](https://prod-files-secure.s3.us-west-2.amazonaws.com/d36be01f-c315-4c3e-890b-9b2043984cc4/c1a9ce57-1949-475b-bdd2-9881c19b7060/1000011404.png)`
    

# Functionalities and Concepts of operator

1. 処理をする
2. 値を返す（処理を経て一つの値になると言ってもいい。）

もし処理がうまく行かない場合は、コンソールで実行して挙動を確認しよう

### Precedence

In the first place, in the code below, why is `+` executed before `=`? It’s because there are number defined in JavaScript. If there's difference between the precedence, operator with higher point will be executed. If all of them are same point, JavaScript engine will execute from left to right.

```jsx
a = 1 + 2
```

### Associativity

オペランドを処理する順番。

# List of operator

[JavaScript Operator](https://www.notion.so/eb8d7ea1b75c4645ababc6409b9ff190?pvs=21)

## Unary operator

[Untitled](https://www.notion.so/ac74e349f820464cb2ca8a6ee98cb65c?pvs=21)

## Binary operator

### Arithmetic

[Untitled](https://www.notion.so/242bf952bcfb437c87b5ee5506e80adf?pvs=21)

### Equality

[Untitled](https://www.notion.so/e8212fd31eef44b0be5e71ae5cc36756?pvs=21)

`===`は値と型を比較する。

`==`は、（オペランドの型が異なる場合、型の変換で左右のオペランドの方を揃えてから）オペランドの値を比較する。ここで行われる型変換は複雑なので、基本的には`===`を使うようにする。

**Equality of non-primitive data**

オブジェクトが格納されているメモリアドレスが比較される。

### Relational

[Untitled](https://www.notion.so/e7716217c71b47dc93ae65aa9c8227b8?pvs=21)

### Assignment

[Untitled](https://www.notion.so/edadab0ab6654aa89e0b1adeefa7872a?pvs=21)

Self-assignment: do both processing and assignment

### Logic

[Untitled](https://www.notion.so/c663ac7a13554a53aeee7a989ab90832?pvs=21)

Take boolean as operand.

**Truthy and Falsy**

|  | Truthy | Falsy |
| --- | --- | --- |
| String | `“”`以外 | `“”` |
| Number | `0`, `-0`, `NaN`以外 | `0`, `-0`, `NaN` |
| BigInt | `0n`以外 | `0n` |
| Boolean | `true` | `false` |
| `null` | No | `null` |
| `undefined` | No | `undefined` |
| Symbol | - |  |

**The processing of logical operator**

`&&`

1. 左から順にTruthy or Falsyを判断
2. Fasly valueがあったらその時点で処理を終了し、そのvalueを返す
3. 最後までfalsyがなかった場合は最後のoperandを返す。

`||`

1. 左から順にTruthy or Falsyを判断
2. Truthy valueがあったらその時点で処理を終了し、そのvalueを返す
3. 最後までtruthyがなかった場合は最後のoperandを返す。

<aside>


つまり、返された値がtruthyだったらtrue、falsyだったらfalse。

`Boolean()`を使って明確に`true`か`false`か表示することもできる。

</aside>

### Comma

[Untitled](https://www.notion.so/512a97415a6e4a778372b903a939f762?pvs=21)

### Bitwise

[Untitled](https://www.notion.so/7464db6b07f240f29816c02c486381b3?pvs=21)

| Operation | Description | JavaScript | Python | C++ |
| --- | --- | --- | --- | --- |
| AND | Performs a binary AND between two numbers | `a & b` | `a & b` | `a & b` |
| OR | Performs a binary OR between two numbers | `a | b` | `a | b` | `a | b` |
| XOR | Performs a binary XOR between two numbers | `a ^ b` | `a ^ b` | `a ^ b` |
| NOT | Performs a binary NOT (inverts all bits) | `~a` | `~a` | `~a` |
| Left Shift | Shifts bits of the number to the left | `a << n` | `a << n` | `a << n` |
| Right Shift | Shifts bits of the number to the right | `a >> n` | `a >> n` | `a >> n` |
| Unsigned Right Shift | Shifts bits to the right, filling zeros (only in unsigned) | `a >>> n` | Not applicable | Not applicable |

### Operators after ES6

[Untitled](https://www.notion.so/958d42702b7b4fb689e5ffff5034bc45?pvs=21)

## Ternary

[Untitled](https://www.notion.so/d008a99f43f64dcc85e1c87975051645?pvs=21)
