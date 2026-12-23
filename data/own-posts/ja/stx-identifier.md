---
title: Orthographic rules -JS
genre: programming
---

### Case and width

1. Case sensitivity is distinguished.
2. Full-width and half-width characters are distinguished.
3. Half-width spaces, tabs (indents), and line breaks (if between sentences, they help distinguish different sentences) are ignored.

### `;` and line break

1. `;` is used to separate sentences on the same line.
2. If there is a line break between sentences, it is considered a different sentence even without `;`.

### Commenting out (in VS Code or Cursor, use `CMD`+`/`)

1. Single line `//`
2. Multi-line `/* */`

---

---
layout: '@layout/Layout.astro'
---
| Key | Value |
| --- | --- |
| What | プログラムで使われる値を名前付きで管理するラベル。 |
| Why | 同じ値をなん度も使ったり、一時的に値を保存したりしたい時に繰り返し使用するためある。 |
- 変数の本質
    
    プログラム上で使われる数値で表現される。メモリ（メモリ空間、メモリスペース）上の場所はアドレスという数値で表現される。
    
    一般的にアドレスを表す時に16進数が使われる。番地を使ってメモリ空間表現する。
    
    - Image
        
        ```mermaid
        graph TD
            A["console.log(hello);"] --> B["Start retrieving value (1)"]
            B --> C["Check the address where hello is stored (2)"]
            C --> D["hello at location3"]
            D --> E["Memory Space"]
            E --> F["Find the value! (3)"]
            F --> G["こんにちは"]
            G --> H["Retrieve the value (4)"]
            
            E -->|Reference| D
            D -->|Location 3| G
        ```
        
    1. 変数名を指定する
    2. 変数が保持しているアドレスの値を取得する
    3. 変数は値の保管アドレスを保持している（変数は値への参照を保持する）
    4. プログラムの実行中に変数を取得する時、JavaScript Engineは変数が保持している参照先の値を取得
- `var`
    
    使わないようにする。
    

# Variable

```jsx
let myVariable = myValue;
```

### 何度でも変更できる

値を変更したい変数を、新しい値と繋げることで代入できる。

```jsx
let myVariable = myValue;
myVariable = newValue;
```

古くて使われなくなった値は自動でメモリから削除される。

`![Screenshot 2024-09-01 at 13.58.16.png](https://prod-files-secure.s3.us-west-2.amazonaws.com/d36be01f-c315-4c3e-890b-9b2043984cc4/2953971a-e8b0-4797-b1f1-bad0e3404b6d/Screenshot_2024-09-01_at_13.58.16.png)`

# Constant

```jsx
const MY_CONSTANT = myValue;
```

```jsx
 myVariable = myValue;
```

一度定義すると変更できない

`![Screenshot 2024-09-01 at 14.05.18.png](https://prod-files-secure.s3.us-west-2.amazonaws.com/d36be01f-c315-4c3e-890b-9b2043984cc4/4d2ce4b6-6140-4226-82b9-a28f4a06f147/Screenshot_2024-09-01_at_14.05.18.png)`

変数のコピー

定数のコピー

```jsx
let myVariable = myValue;
let newVariable = myVariable;
```

`![Screenshot 2024-09-01 at 13.59.26.png](https://prod-files-secure.s3.us-west-2.amazonaws.com/d36be01f-c315-4c3e-890b-9b2043984cc4/106a832c-6f7b-460a-931d-a40a9a2f98f0/Screenshot_2024-09-01_at_13.59.26.png)`

- Naming convention for Identifiers(Name of variables and constants)
    - Reserved words cannot be used.
        - List of Reserved Words
            
            
            | break | case | catch | class | const | continue | debugger |
            | --- | --- | --- | --- | --- | --- | --- |
            | default | delete | do | else | export | extends | finally |
            | for | function | if | import | in | instanceof | new |
            | return | super | switch | this | throw | try | typeof |
            | var | void | while | with | enum |  |  |
    - The first character must start with an alphabet letter, underscore (`_`), or dollar sign (`$`).
    - Digits (`0`-`9`) can be used from the second character onwards.
    - Uppercase and lowercase letters are distinguished.
    - Unicode alphabets like `å`, `ü`, and characters like `\u` (escape sequences) are also allowed. However, it is advisable not to use them unless there is a specific reason, as they may cause bugs.
    - More strict convention
        - Do not use reserved words.
            
            NG `break`
            
            o `breakSomething`
            
        - The first character should generally start with a lowercase alphabet letter.
            
            NG `_world`
            
            o `world`
            
            ※ `_` and `$` are generally used for variables with special meanings.
            
        - Do not use identifiers that are distinguished only by uppercase and lowercase letters in the same character sequence.
            
            NG `Metal` and `metal`
            
            o `gold` and `silver`
            
        - The variable name should suggest the role of the data.
            
            NG `s`, `m`
            
            o `sports`, `music`, etc.
            
    - Uppercase and Lowercase
        
        
        |  | Upper or Lower |  | Where to use |
        | --- | --- | --- | --- |
        | snake_case |  |  | Used to be used as name of variables, constants, and functions (until ES5) |
        | camelCase |  |  | Name of variables, constants, and functions |
        | PascalCase. |  |  | Name of Constructor function or Class |

## Variable Declaration

### JS

- `const`, `let`, `var`どれも、数同士を`,`で区切ると、同時に複数の変数を定義できる。
    
    例:`bookTitle`と`bookCategory`という変数を順番に定義
    
    ```jsx
    const bookTitle = "JavaScript Primer", bookCategory = "プログラミング";
    /*
    It is just like following.
    const (A=B, C=D)
    */
    
    const bookTitle = "JavaScript Primer";
    const bookCategory = "プログラミング";
    //Here the two variables are defined separately.
    ```
    
- `var` <-> `const`&`let`
    
    `var`: 同じ名前の変数を再定義できてしまう。
    
    `let`や`const`: 同じ名前の変数を再定義しようとすると、`SyntaxError`が発生。 間違えて変数を二重に定義してしまうというミスを防げる。
    
    ```jsx
    // 変数を定義
    let x;
    const y;
    
    // 同じ名前の変数を定義するとSyntaxError
    let x; // => SyntaxError: redeclaration of let x
    const y; // => SyntaxError: redeclaration of const y
    ```
    
    一方、`var`は同じ名前の変数を再定義できます。 これは意図せずに同じ変数名で定義してもエラーとならずに、値を上書きしてしまいます。
    
    ```jsx
    // "x"という変数を定義する
    var x = 1;
    // 同じ名前の変数"x"を定義できる
    var x = 2;
    // 変数xは2となる
    ```
    
    [コラム] なぜ`let`や`const`は追加されたのか？
    
- `const` <-> `let`
    
    変数への再代入はという参照透過性(変数の値はfirst-defined-valueと常に同じ)を壊すため、in generalバグを発生させやすい要因。Basically, `const` should be used.
    
    - `const`:変数に値を再代入不可能
        
        初期値を指定しない変数も定義できます。
        
        初期値が指定されなかった変数はデフォルト値として`undefined`という値で初期化される。
        
    - `let`:変数に値を再代入可能:
        
        反復処理の途中で特定の変数が参照する値を変化させたい場合。
        
- `var`
    
    もっとも古くからある変数宣言のキーワードだが、意図しない動作を作りやすい.
    
    - ECMAScript 2015
        
        `var`の問題を改善するために`const`と`let`という新しいキーワードが導入されました。
        
    
    `var`値の再代入が可能な変数を宣言可能。 `var`の使い方は`let`とほとんど同じです。
    
    ```jsx
    var bookTitle = "JavaScript Primer";
    ```
    
    `var`では、`let`と同じように初期値がない変数を宣言でき、変数に対して値の再代入もできます。
    
    ```jsx
    var bookTitle;
    bookTitle = "JavaScript Primer";
    bookTitle = "新しいタイトル";
    ```
    
    - **`var`の問題1: 再定義可能性**
        - **`var`の問題2: 変数の巻き上げ**
            
            `let`や`const`ではこの問題が解消されている。
            
            `var`による変数の巻き上げの問題については「[関数とスコープ](https://jsprimer.net/basic/function-scope/)」の章で解説します。 そのため、現時点では「`let`は`var`を改善したバージョン」ということだけ覚えておくとよいです。
            
    
    ほぼ全ケースで`var`は`const`か`let`に置き換えが可能->これから書くコードに対して`var`を使うことは避けるべき。
    
    ```jsx
    const variable_band = primary_value;
    ```
    
    再代入できない変数の宣言とその変数が参照する値（初期値）を定義できます。後から値を代入することはできません。
    
    - Example of error
        
        次のコードでは、`const`で宣言した変数`bookTitle`に対して値を再代入しているため、次のようなエラー（`TypeError`）が発生します。 エラーが発生するとそれ以降の処理は実行されなくなります。
        
        ```
        const bookTitle = "JavaScript Primer";
        bookTitle = "新しいタイトル"; // => TypeError: invalid assignment to const 'bookTitle'
        
        ```
        
    - 例
        
        
        ```jsx
        bookTitleという変数を宣言し、初期値が"JavaScript Primer"という文字列であることを定義しています。
        let bookTitle = "JavaScript Primer";
        
        let bookTitle;
        //bookTitleという変数を宣言し、このときbookTitleには初期値が指定されていないため、デフォルト値としてundefinedで初期化されます
        ```
        
    
    この`let`で宣言された`bookTitle`という変数には、代入演算子（`=`）を使うことで値を代入できます。 代入演算子（`=`）の右側には変数へ代入する値を書きますが、ここでは`"JavaScript Primer"`という文字列を代入しています。
    
    ```jsx
    let bookTitle;
    bookTitle = "JavaScript Primer";
    
    ```
    
    `let`で宣言した変数に対しては何度でも値の代入が可能です。
    
    ```jsx
    let count = 0;
    count = 1;
    count = 2;
    count = 3;
    ```
    
- ECMAScript 2015
    
    `var`そのものを改善するのではなく、新しく`const`と`let`というキーワードを追加することで、`var`の問題を回避できるようにしました。
    
    `var`自体の動作を変更しなかったのは、後方互換性(`var`で書かれたコードの動作が変わってしまい、動かなくなるアプリケーションが出てくるため)のため。
    
    新しく`const`や`let`などのキーワードをECMAScript仕様に追加しても、そのキーワードを使っているソースコードは追加時点では存在しません。[1](https://jsprimer.net/basic/variables/#fn_1) そのため、`const`や`let`が追加されても後方互換性には影響がありません。
    
    このように、ECMAScriptでは機能を追加する際にも後方互換性を重視しているため、`var`自体の挙動は変更されませんでした。
    

### 

```python
AAA = BBB
```

### 

```java
/type name;/
```

## manner_of_typing

**dynamically typed language**

**statically typed language**

## Overview of named function

```yaml
layout: '@layout/Layout.astro'
```

## 3 components of functions

- **input** `()`[optional]
    
    input_identifierは関数の`()`の中で定義する。
    
    JSでは、引数の名前を指定して値を渡すことはできない。
    
    - Omission
        
        Nothing happens. There are a lot of methods without parameters 
        
    - Radical omission
        
        `()` is necessary.
        
    - Multiple inputs
        
        複数個指定するときは`,`で区切る
        
        指定した順に渡される。ss
        
        実引数と仮引数の数が違った時の挙動
        
        <detials><summary>JS and Python</summary>
        
          There are differences between JavaScript (JS) and Python in how they handle arguments and defaults. Here are some key differences highlighted by your images:
            1. Default Argument Values:
            Python: You can specify default values for function arguments, and these can be skipped if not provided. In the example shown, arg1 and arg2 have values, but if you only pass one, Python fills in the rest using the defaults.
            JavaScript: You can also specify default argument values in modern JavaScript, but if you want to skip an argument and only provide values for later arguments, you would have to explicitly pass undefined for the skipped ones.

            2. Named Arguments:
            Python: Supports named arguments, allowing you to specify values out of order by directly assigning them. For example, python_fn(arg2="World", arg1="Hello") allows flexibility with argument placement.
            JavaScript: Does not support named arguments in the same way. You need to pass arguments in the order they are defined unless you use an object to group named arguments.

            3. Handling Multiple Arguments:
            Python: Handles a variable number of arguments easily with *args and **kwargs, where you can pack and unpack positional and keyword arguments.
            JavaScript: With ES6, JavaScript introduced "rest parameters" (...args), which is similar to Python’s *args. However, in older versions, arguments had to be passed sequentially, and skipping arguments was cumbersome.

            In summary, both languages allow for default argument values, but Python's named arguments provide more flexibility in argument ordering. When dealing with many arguments, both languages offer solutions, but JavaScript usually employs objects or rest parameters to group arguments, while Python has its own packing/unpacking mechanism.
            Let me know if you need more detailed comparisons or code examples!
        
        </details>

        `![1000011823.png](https://prod-files-secure.s3.us-west-2.amazonaws.com/d36be01f-c315-4c3e-890b-9b2043984cc4/6230aac3-4699-4241-af43-7732756fe875/1000011823.png)`
        
        `arguments`
        
    - Naming conventions
        
        the same as variable/constant
        
    
    [JS vs Python](https://www.notion.so/JS-vs-Python-113496eb7c9080cebf20d72d94e26777?pvs=21)
    
    <aside>
    
    
    変数として関数のスコープ内で使える。しかし、スキップできない上に数が多くなると順番間違いによるバグに繋がる。
    
    [Object as parameter](https://www.notion.so/Object-as-parameter-113496eb7c90800fb770d481c630e245?pvs=21)
    
    仮引数: 関数定義時に指定する
    
    実引数: 実行時に指定する
    
    - Default parameter
        
        実引数が `undefined`の時にデフォルトパラメーターが使われる。
        
        実引数が `null`の場合はデフォルトパラメータによる設定が行われない。
        
        ```jsx
        function myFunction(”input” = “defaultParameter”){
        	// Processing
        };
        ```
        
    </aside>
    
- **processing**
- **output** `return myOutput;`[optional]
    
    output_identifierは関数内の`return`で定義する。
    
    - Omission
        
        `return`のを省略した場合、 `undefined`が返される。
        
    - Radical omission
        
        `return`文をそもそも書かなかった場合、最後の処理まで実行した上で `undefined`が返される。
        
    - Multiple outputs
        
        最初の `return;`で処理を終える。
        
    - Naming conventions
        
        the same as variable/constant
        
    
    <aside>
    
    
    `return`文が実行されると、関数の処理がその時点で終了する。if文の中で処理を強制的に終わらせたりする際にもL使われる。
    
    `return`によって出力が関数から返されても、必ずしも実行文で出力を受け取る必要はない。
    
    ```jsx
    function add(a, b) {
        return a + b;
    }
    
    add(5, 3);          // The value 8 is returned, but it's not used anywhere
    result = add(5, 3)  // The value 8 is returned, and it's used as `result`
    ```
    
    </aside>
    

## Name of functions

<aside>


Functions without name cannot be called, which means they cannot be (1)**used repeatedly** nor (2)**as recursive function.**

</aside>

Both types of functions can be included as a property of an object.

### Named

```jsx
functionName(input){
  // Processing
}
```

### Anonymous

```jsx
function(input){
  // Processing
}
```

- Arrow notation
    1. number of input 
        1. 0
        2. 1
        3. 2~
    2. number of lines of processing 
        1. 1
        2. 2~
    3. number of output
        1. 0
        2. 1~
    
    ```jsx
    
    ```
    
- Difference between anonymous functions and arrow functions
    
    
    |  | Anonymous(Arrow) | Anonymous |
    | --- | --- | --- |
    | `this` |   |  |
    | `arguments` | Unavailable | Available |
    | `new` |  |  |
    | `prototype` |  |  |

## Initialization(Definition)

1. Function declaration
2. Function expression 
    1. `Function` constructor

### Function Declaration(Named function)

<aside>


重複しても、機能が書き換えられるだけでエラーにならない。ただ、`package.json` で `“type”: “module”;`としておけばエラーを吐かせるようにできる。

関数の処理内容を定義する前に実行できる。

</aside>

```jsx
function myFunction(myInput){
	// Processing
	return myOutput;
}
```

### Function Expression(Assign name to anonymous function)

右辺はAnonymous functionsである。ただ、変数や定数のように定義することで呼び出せるようになる。

<aside>


重複するとエラーになる。`const`で同じ関数を定義することになるから。

関数の処理内容を定義する前に実行しようとするとエラーになる。`const`で設定されていない識別子を呼び出したらエラーになるから。

</aside>

```jsx
const myFunction = function(myInput){
	// Processing
	return myOutput;
}
```

- `Function` constructor
    
    変数や定数と同じようにメソッドを定義する。文字列から入力/処理を定義できる。
    
    -> Though we can define methods **dynamically**, it’s not recomendable from the POV of security.
    
    `eval()`ではそもそも文字列をJSコードとして実行できる。これも単なる文字列からJSコードを実行できてしまうので絶対使わない。
    

```jsx
new Function(input1, input2, input3, ..., processing);
```

## Execution

```jsx
let myVariable = myFunction(input);
myFunction(input);
```

```jsx
let myVariable = myFunction(input);
```

# Application

## Learn built-in functions

When you learn method(function), get 3 points.

1. Input
2. Processing
3. Output

**To hoist: the built-in behavior of the language through which declarations of functions, variables, and classes are moved to the top of their scope – all before code execution**

## Built-in functions which can be used as callback

## Callback functions(=Functions as object)

関数の引数として使用できる、(シンタクスの観点からはオブジェクトである)関数のこと。

関数(`()`がついたもの)を入れるとエラーになる。

コールバック関数は関数のスコープ内で`()`をつけて実行する。

## Control structure

Control structure decides the order in which statements run. The axis is the four ways control moves through a program.

| Path | Structure |
| --- | --- |
| `sequential.md` | Sequence: statements run top to bottom |
| `conditional-branch.md` | Branching: `if`, `else`, `switch` |
| `iteration.md` | Iteration: `for`, `while`, and their variants |
| `break-continue/` | Loop control: `break` and `continue` |
| `exception-handling.md` | Exceptions: `try`, `catch`, `finally`, `throw` |
| `call-of-function.md` | Function call and return |

## Flowchart discipline

とにかく、基本はフローチャート。**フローチャートをどのようにコードに落とし込むのか。**これを意識してどんな言語も勉強する。

本当に簡単、基本は全て順次。

全てのプロセスは一つの矢印を受け取って一つの矢印を生やす。

しかし！！

それに反するものこそがconditional branch。一つの矢印を受け取っての二つの矢印を生やすのが条件分岐ブロック。

ただし、ここまでは「上から下に」という

非同期でできるはず

- Forward

    It must always proceed only in the direction from `Start` to `End`, and going in the reverse direction is never allowed.

- However, in reality, there are several examples where this rule is not followed.

    See `call-of-function.md` and `break-continue/`.

    - Goto-sentence: `Strictly prohibited`

- `Start` and `End` blocks
    1. Program must start and finish.

    **Stuck program**: Program never **start**s.

    **Program in infinite loop**: Program never **end**s.

    1. There mustn't be no program before `Start` and after `End`
    2. Start直後は必ず一本の線。
    3. Endは複数の線が入ってきても良い。

---

# Break/Continue

例外が発生した時点で、実行が停止される。

# break, continue

## break

文を使うことでbreak文を含むブロックの処理を抜けて後続の処理を行う。

while, for, switchの中で使える。

## continue

繰り返し処理の中で呼び出された場合…

1. 現在のループ中の処理を中断する。
2. 次のループをブロックの最初から実行する。

## label

```jsx
labelName: {break labelName;}
labelNmae: if(...){break labelName;}
labelName: switch(...){case ...: break labelName;}
labelName: for(...){continue labelName;}
labelName: for(...){break labelName;}
labelName: while(...){continue labelName;}
labelName: while(...){break labelName;}
```

ブロック`{}`に対して名前を与えることができる。

continue文やbreak文でラベルを指定することで、そのブロックに対してcontinueやbreakの操作を行う。

continueと組み合わせて使う場合

繰り返し処理(for文, while文)のブロックに付与したラベルのみ指定可能

break文と組み合わせて使う場合

繰り返し処理以外のブロックも指定可能

- 非推奨：goto文擬
