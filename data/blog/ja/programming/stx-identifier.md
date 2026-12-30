---
title: 表記規則 -JS
---

### 大文字・小文字と全角・半角

1. 大文字と小文字は区別される。
2. 全角文字と半角文字は区別される。
3. 半角スペース、タブ（インデント）、改行（文と文の間にある場合は、異なる文を区別する助けとなる）は無視される。

### `;`と改行

1. `;`は、同じ行にある文を区切るために使用する。
2. 文と文の間に改行がある場合は、`;`がなくても別の文とみなされる。

### コメントアウト（VS CodeまたはCursorでは`CMD`+`/`を使用する）

1. 単一行 `//`
2. 複数行 `/* */`

---

---
layout: '@layout/Layout.astro'
---
| キー | 値 |
| --- | --- |
| 何か | プログラムで使われる値を名前付きで管理するラベル。 |
| なぜ | 同じ値をなん度も使ったり、一時的に値を保存したりしたい時に繰り返し使用するためある。 |
- 変数の本質
    
    プログラム上で使われる数値で表現される。メモリ（メモリ空間、メモリスペース）上の場所はアドレスという数値で表現される。
    
    一般的にアドレスを表す時に16進数が使われる。番地を使ってメモリ空間表現する。
    
    - イメージ
        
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
    

# 変数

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

# 定数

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

- 識別子（変数名および定数名）の命名規則
    - 予約語は使用できない。
        - 予約語一覧
            
            
            | break | case | catch | class | const | continue | debugger |
            | --- | --- | --- | --- | --- | --- | --- |
            | default | delete | do | else | export | extends | finally |
            | for | function | if | import | in | instanceof | new |
            | return | super | switch | this | throw | try | typeof |
            | var | void | while | with | enum |  |  |
    - 1文字目は、英字、アンダースコア（`_`）、ドル記号（`$`）のいずれかで始めなければならない。
    - 数字（`0`-`9`）は2文字目以降で使用できる。
    - 大文字と小文字は区別される。
    - `å`や`ü`のようなUnicodeのアルファベットや、`\u`のような文字（エスケープシーケンス）も使用できる。ただし、バグの原因となるおそれがあるため、特別な理由がない限り使用しないほうがよい。
    - より厳格な規則
        - 予約語を使用しない。
            
            NG `break`
            
            o `breakSomething`
            
        - 1文字目は原則として英小文字で始める。
            
            NG `_world`
            
            o `world`
            
            ※ `_`と`$`は、一般に特別な意味を持つ変数に使用される。
            
        - 同じ文字列で大文字・小文字のみが異なる識別子を使用しない。
            
            NG `Metal`と`metal`
            
            o `gold`と`silver`
            
        - 変数名はデータの役割を示すものにする。
            
            NG `s`、`m`
            
            o `sports`、`music`など
            
    - 大文字と小文字
        
        
        |  | 大文字か小文字か |  | 使用箇所 |
        | --- | --- | --- | --- |
        | snake_case |  |  | かつて変数名、定数名、関数名として使用されていた（ES5まで） |
        | camelCase |  |  | 変数名、定数名、関数名 |
        | PascalCase. |  |  | コンストラクタ関数名またはクラス名 |

## 変数宣言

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
    
    変数への再代入はという参照透過性（変数の値は最初に定義された値と常に同じ）を壊すため、一般にバグを発生させやすい要因。基本的には`const`を使用すべきである。
    
    - `const`:変数に値を再代入不可能
        
        初期値を指定しない変数も定義できます。
        
        初期値が指定されなかった変数はデフォルト値として`undefined`という値で初期化される。
        
    - `let`:変数に値を再代入可能:
        
        反復処理の途中で特定の変数が参照する値を変化させたい場合。
        
- `var`
    
    もっとも古くからある変数宣言のキーワードだが、意図しない動作を作りやすい.
    
    - ECMAScript 2015
        
        `var`の問題を改善するために`const`と`let`という新しいキーワードが導入されました。
        
    
    `var`値の再代入が可能な変数を宣言可能。 `var`の使い方は`let`とほとんど同じです。
    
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
    
    - エラーの例
        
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
    
    新しく`const`や`let`などのキーワードをECMAScript仕様に追加しても、そのキーワードを使っているソースコードは追加時点では存在しません。[1](https://jsprimer.net/basic/variables/#fn_1) そのため、`const`や`let`が追加されても後方互換性には影響がありません。
    
    このように、ECMAScriptでは機能を追加する際にも後方互換性を重視しているため、`var`自体の挙動は変更されませんでした。
    

### 

```python
AAA = BBB
```

### 

```java
/type name;/
```

## 型付けの方式

**動的型付け言語**

**静的型付け言語**

## 名前付き関数の概要

```yaml
layout: '@layout/Layout.astro'
```

## 関数の3つの構成要素

- **入力** `()`（任意）
    
    input_identifierは関数の`()`の中で定義する。
    
    JSでは、引数の名前を指定して値を渡すことはできない。
    
    - 省略
        
        何も起こらない。引数を持たないメソッドは数多くある。
        
    - 完全な省略
        
        `()`は必要である。
        
    - 複数の入力
        
        複数個指定するときは`,`で区切る
        
        指定した順に渡される。ss
        
        実引数と仮引数の数が違った時の挙動
        
        **JSとPython**
        
          JavaScript（JS）とPythonでは、引数とデフォルト値の扱い方に違いがある。画像で示されている主な違いは以下のとおりである。
            1. デフォルト引数値：
            Python：関数の引数にデフォルト値を指定でき、値が渡されない場合は省略できる。示した例ではarg1とarg2に値があるが、一方のみを渡した場合、Pythonは残りをデフォルト値で補う。
            JavaScript：現代のJavaScriptでもデフォルト引数値を指定できるが、ある引数を飛ばして後続の引数にのみ値を渡したい場合は、飛ばした引数に明示的にundefinedを渡す必要がある。

            2. 名前付き引数：
            Python：名前付き引数をサポートしており、値を直接割り当てることで順序に関係なく指定できる。例えば、python_fn(arg2="World", arg1="Hello")のように、引数の配置を柔軟にできる。
            JavaScript：同様の形では名前付き引数をサポートしていない。名前付き引数をまとめるためにオブジェクトを使用しない限り、定義された順序で引数を渡す必要がある。

            3. 複数の引数の扱い：
            Python：*argsと**kwargsにより可変長引数を容易に扱うことができ、位置引数とキーワード引数のパックおよびアンパックが可能である。
            JavaScript：ES6でJavaScriptは「残余引数」（...args）を導入しており、これはPythonの*argsに類似している。ただし、それ以前のバージョンでは引数を順番に渡す必要があり、引数を飛ばすことは煩雑であった。

            まとめると、両言語ともデフォルト引数値を利用できるが、Pythonの名前付き引数は引数の順序においてより高い柔軟性をもたらす。多数の引数を扱う場合、両言語とも解決策を備えているが、JavaScriptでは通常オブジェクトや残余引数を用いて引数をまとめるのに対し、Pythonには独自のパック/アンパックの仕組みがある。
            より詳細な比較やコード例が必要であれば、お知らせください。
        

        `![1000011823.png](https://prod-files-secure.s3.us-west-2.amazonaws.com/d36be01f-c315-4c3e-890b-9b2043984cc4/6230aac3-4699-4241-af43-7732756fe875/1000011823.png)`
        
        `arguments`
        
    - 命名規則
        
        変数/定数と同じ。
        
    
    [JSとPythonの比較](https://www.notion.so/JS-vs-Python-113496eb7c9080cebf20d72d94e26777?pvs=21)
    
    > 変数として関数のスコープ内で使える。しかし、スキップできない上に数が多くなると順番間違いによるバグに繋がる。
    >
    > [引数としてのオブジェクト](https://www.notion.so/Object-as-parameter-113496eb7c90800fb770d481c630e245?pvs=21)
    >
    > 仮引数: 関数定義時に指定する
    >
    > 実引数: 実行時に指定する
    >
    > - デフォルトパラメーター
    >
    >     実引数が `undefined`の時にデフォルトパラメーターが使われる。
    >
    >     実引数が `null`の場合はデフォルトパラメータによる設定が行われない。
    >
    >     ```jsx
    >     function myFunction(”input” = “defaultParameter”){
    >     	// Processing
    >     };
    >     ```
    
- **処理**
- **出力** `return myOutput;`（任意）
    
    output_identifierは関数内の`return`で定義する。
    
    - 省略
        
        `return`のを省略した場合、 `undefined`が返される。
        
    - 完全な省略
        
        `return`文をそもそも書かなかった場合、最後の処理まで実行した上で `undefined`が返される。
        
    - 複数の出力
        
        最初の `return;`で処理を終える。
        
    - 命名規則
        
        変数/定数と同じ。
        
    
    > `return`文が実行されると、関数の処理がその時点で終了する。if文の中で処理を強制的に終わらせたりする際にもL使われる。
    >
    > `return`によって出力が関数から返されても、必ずしも実行文で出力を受け取る必要はない。
    >
    > ```jsx
    > function add(a, b) {
    >     return a + b;
    > }
    >
    > add(5, 3);          // The value 8 is returned, but it's not used anywhere
    > result = add(5, 3)  // The value 8 is returned, and it's used as `result`
    > ```
    

## 関数の名前

> 名前のない関数は呼び出すことができない。すなわち、（1）**繰り返し使用すること**も、（2）**再帰関数として使用すること**もできない。

どちらの種類の関数も、オブジェクトのプロパティとして含めることができる。

### 名前付き

```jsx
functionName(input){
  // Processing
}
```

### 無名

```jsx
function(input){
  // Processing
}
```

- アロー記法
    1. 入力の数
        1. 0
        2. 1
        3. 2~
    2. 処理の行数
        1. 1
        2. 2~
    3. 出力の数
        1. 0
        2. 1~
    
    ```jsx
    
    ```
    
- 無名関数とアロー関数の違い
    
    
    |  | 無名（アロー） | 無名 |
    | --- | --- | --- |
    | `this` |   |  |
    | `arguments` | 使用不可 | 使用可 |
    | `new` |  |  |
    | `prototype` |  |  |

## 初期化（定義）

1. 関数宣言
2. 関数式
    1. `Function`コンストラクタ

### 関数宣言（名前付き関数）

> 重複しても、機能が書き換えられるだけでエラーにならない。ただ、`package.json` で `“type”: “module”;`としておけばエラーを吐かせるようにできる。
>
> 関数の処理内容を定義する前に実行できる。

```jsx
function myFunction(myInput){
	// Processing
	return myOutput;
}
```

### 関数式（無名関数に名前を付ける）

右辺は無名関数である。ただ、変数や定数のように定義することで呼び出せるようになる。

> 重複するとエラーになる。`const`で同じ関数を定義することになるから。
>
> 関数の処理内容を定義する前に実行しようとするとエラーになる。`const`で設定されていない識別子を呼び出したらエラーになるから。

```jsx
const myFunction = function(myInput){
	// Processing
	return myOutput;
}
```

- `Function`コンストラクタ
    
    変数や定数と同じようにメソッドを定義する。文字列から入力/処理を定義できる。
    
    -> メソッドを**動的に**定義できるが、セキュリティの観点からは推奨されない。
    
    `eval()`ではそもそも文字列をJSコードとして実行できる。これも単なる文字列からJSコードを実行できてしまうので絶対使わない。
    

```jsx
new Function(input1, input2, input3, ..., processing);
```

## 実行

```jsx
let myVariable = myFunction(input);
myFunction(input);
```

```jsx
let myVariable = myFunction(input);
```

# 応用

## 組み込み関数を学ぶ

メソッド（関数）を学ぶ際は、次の3点を把握する。

1. 入力
2. 処理
3. 出力

**巻き上げ：コードの実行よりも前に、関数・変数・クラスの宣言がそのスコープの先頭へ移動される、言語に組み込まれた挙動**

## コールバックとして使用できる組み込み関数

## コールバック関数（=オブジェクトとしての関数）

関数の引数として使用できる、(シンタクスの観点からはオブジェクトである)関数のこと。

関数(`()`がついたもの)を入れるとエラーになる。

コールバック関数は関数のスコープ内で`()`をつけて実行する。

## 制御構造

制御構造は、文が実行される順序を決定する。その軸となるのは、プログラム内で制御が移動する4つの方法である。

| パス | 構造 |
| --- | --- |
| `sequential.md` | 順次：文が上から下へ実行される |
| `conditional-branch.md` | 分岐：`if`、`else`、`switch` |
| `iteration.md` | 反復：`for`、`while`およびその派生形 |
| `break-continue/` | ループ制御：`break`と`continue` |
| `exception-handling.md` | 例外：`try`、`catch`、`finally`、`throw` |
| `call-of-function.md` | 関数の呼び出しと戻り |

## フローチャートの規律

とにかく、基本はフローチャート。**フローチャートをどのようにコードに落とし込むのか。**これを意識してどんな言語も勉強する。

本当に簡単、基本は全て順次。

全てのプロセスは一つの矢印を受け取って一つの矢印を生やす。

しかし！！

それに反するものこそが条件分岐。一つの矢印を受け取っての二つの矢印を生やすのが条件分岐ブロック。

ただし、ここまでは「上から下に」という

非同期でできるはず

- 順方向

    常に`Start`から`End`への方向にのみ進まなければならず、逆方向に進むことは決して許されない。

- ただし、実際にはこの規則に従わない例がいくつか存在する。

    `call-of-function.md`および`break-continue/`を参照。

    - goto文：`Strictly prohibited`

- `Start`ブロックと`End`ブロック
    1. プログラムは開始し、終了しなければならない。

    **停止したプログラム**：プログラムが決して**開始**しない。

    **無限ループに陥ったプログラム**：プログラムが決して**終了**しない。

    1. `Start`の前と`End`の後にプログラムがあってはならない。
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

## ラベル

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
