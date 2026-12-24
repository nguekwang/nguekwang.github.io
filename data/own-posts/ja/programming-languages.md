---
title: Programming languages
genre: programming
---

## c-cpp/index

## c cpp


### C++ tutorial

## C++ tutorial


```c++
#include <bits/stdc++.h>
using namespace std;

int main{
	cout << "Hello World!" << endl;
}
```


### GLSL

## GLSL


[GLSLの特徴と基礎をわかりやすく解説！GLSLの実行環境やSandboxの使い方は？HLSLへの書き換え方法もご紹介| ITフリーランスエンジニア案件ならA-STAR（エースター）](https://agency-star.co.jp/column/glsl#:~:text=解説します。-,GLSLとは,言語ベースのシステムです。)


### main

## C/C++


**GNU Compiler Collection** 
の略であり、これは、オープンソースとして公開されています。最初は、C言語から始まり、今では、C++、Objective-Cなどの言語にも幅広く対応しています。


現在では、Unix系OS、Windows(一部)に対応した形で`[MinGW](http://www.mingw.org/)`
というAPIが一般公開されています。


`#include`


Codes written in Clang are consist of the following 2 types of files.


`—.c`


`-.h`


GLSL

## control syntax

- **structured programing**
    
    sequential_processing
    
    conditional_branch
    
    looping
    



#### JS

```jsx
// 関数宣言
function aaa(1, 2) {
    // 関数が呼び出されたときの処理
    return 関数の返り値;
}
// 
const AAA = aaa(1, 2);
console.log(関数の結果); // => 関数の返り値
```

#### ☕️

#### 🐍

### Programming in general

名詞的概念、動詞的概念

オブジェクト志向

### conditional-branch

全ての処理は順次/分岐/反復で表せる" は嘘。
分からないとやばいプログラムとプロセスの違い
プログラムは、パーティーのプログラムのように、あるものの段取りを前から順番に記録していくものです。原初のプログラミングも、全く同じでした。

忌み嫌われるGoTo文の話
結局、「実際の開発でないと困るもの」が残っている。
分岐
反復/継続
例外処理
非同期処理/並列処理

#### 1つの条件分岐ブロックから**2本**生える時
書き方が二つある。
    
##### [書き方1] 条件がtruthyだった時の処理のみ書く        
```jsx
if (condition){
    // processing
}
```
##### [書き方2] 条件がtruthyだった時の処理とfaulsyだった時の処理をどちらも書く
それぞれの文字列がフロー図の何を表しているのかを理解する。
truthyだった時の処理: `{}`
faulsyだった時の処理: `else{}`        
```jsx
if (condition){
    // processing for truthy
} else {
    // processing for faulsy
}
```
#### 1つの条件分岐ブロックから**2本より多く**生える時
##### 理想を言えばこんなのが書けらたらいいよね。     
```mermaid
graph LR
    s(Start)
    c{C}
    e(End)
    s --> c
    c -->|c1| p1
    c -->|c2| p2
    c -->|c3| p3
    c -->|c4| p4
    c -->|c5| p5
    
    p1 --> e
    p2 --> e
    p3 --> e
    p4 --> e
    p5 --> e
```
##### でもそれは現実的ではない。
```mermaid
graph LR
    s((Start))
    c1{"c1: Is it p1?"}
    c2{"c2: Is it p2?"}
    c3{"c3: Is it p3?"}
    c4{"c4: Is it p4?"}
    c5{"c5: Is it p5?"}
    e((End))
    
    s --> c1
    c1 -->|Yes| p1
    c1 -->|No| c2

    c2 -->|Yes| p2
    c2 -->|No| c3
    
    c3 -->|Yes| p3
    c3 -->|No| c4
    
    c4 -->|Yes| p4
    c4 -->|No| c5
    
    c5 -->|Yes| p5
    c5 -->|No| e
    
    p1 --> e
    p2 --> e
    p3 --> e
    p4 --> e
    p5 --> e
```
        
`else if`と書いているが、実際は下のようなイメージ。

```jsx
if(c1){

            }
else
            {
                    if(c2){

                                }
                        else{
                                        if(c3){

                                                    }
                                            else{

                                                    }
                                }
            }
```
2又を組み合わせればどんな複雑な条件分岐でも表現することができる。
(メモ)直感的だけど論理回路に似てる。

### Looping

```jsx
while (条件式) {
    繰返し実行する処理
}
/* 最初に条件式を評価するため、初期状態で条件式の結果がfalseとなる場合は、一度も繰返し処理が実行されません。
また、繰返し処理が最後まで到達すると、再度条件式を評価します。条件式の結果がtrueの間、繰返し処理を実行するため、条件式がずっとtrueのまま無限ループとなってしまわないように注意が必要です。*/

do {
   繰返し実行する処理
} while (条件式);

/*while文は最初に条件式を評価するため、状況によっては1度も繰返し処理が実行されない場合がありますが、最低1回は繰返し処理を実行したい場合に用いるのがdo-while文です。*/

for (初期化式; 条件式; 加算式) {
    繰返し実行する処理
}

/* for文は初期化式、条件式、加算式を並べて書きます。
加算式を必ず書く必要があるので、無限ループになる可能性が低いこともあり、僕個人としてはwhile文よりもfor文を使う方をおすすめします。*/

```

### defining functions(processings)

#### JS

```jsx
// function-delcaration
const function_name = function (parameter){
		// processings here
}

// function-expression
function function_name = (parameter){
		// processings here
}

// arrow-
() => 式
引数 => 式
(引数) => 式
(引数1, 引数N) => 式
() => {  文}
引数 => {  文}
(引数1, 引数N) => {  文}

```


https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Functions/Arrow_functions

### function-call

#### JS

<aside>
⚖️ 関数の定義と呼び出し関数の位置は前後可能

</aside>

```jsx
function AAA(x, y){
  return x + y;
}

console.log(dispTotal(3, 4));
```

### syntax related to OOP

##### Dev philosophy

[リスコフの置換原則](https://ja.wikipedia.org/wiki/リスコフの置換原則)

#### 1. Defining class

##### JS

```jsx
const class_name = class { }

class clasd_name { }
```

##### ☕

```java
class class_name {}
```

#### Object = [Class, Instance]

Class -[construct]→ Instance

**オブジェクト型やコンストラクタ関数を持つ組み込みオブジェクト型のインスタンスを生成することができる演算子**です。

##### JS

```jsx
AAA **= new object()**
```

そのインスタンスを変数に代入すると、変数がインスタンスとしての役割を持つようになります。

### 3 components of a class

#### 0. Name field
Class name

#### 1. Attribute field
Member variables

#### 2. Manipulation field
Member methods

---

`+`: Public
`-`: Private
`#`: Protected

## data-format

MathJax
[https://www.mathjax.org/](https://www.mathjax.org/)

#### General Theory and Terminology
Serialize
https://ja.wikipedia.org/wiki/シリアライズ

#### Configuration
- JSON
- TOML
- YAML: Human-readable, Used for confirurating

#### Marking
**Markup:装飾の種類が多く、覚えるまでに時間がかかる**
XML
HTML
LaTeX
Typst: https://typst.app/docs/reference/math/

**Markdown:マークアップの記述を簡略化しているため覚えやすく書きやすい**
.md(mark_down)

## features

- lightweight
- plain-text formatting syntax
- easy to read and writ
- can be converted into HTML and other formats

## syntax

#### heading
```md
# Heading 1
## Heading 2
### Heading 3
```
#### **Emphasis (Bold and Italics):**


```md
**Bold text**
*Italic text*
```

#### list
```md
- Item 1
- Item 2
  - Subitem A
  - Subitem B
```
## Protocol_Buffers
[Protocol Buffers](https://ja.wikipedia.org/wiki/Protocol_Buffers)

Creating XML Documents:You can create XML documents using a text editor or specialized XML editors. Simply structure your data using elements, attributes, and text content.

Parsing XML Documents:In programming, you'll often need to parse XML documents to work with the data. Popular programming languages offer libraries or built-in features for parsing XML.

In Python, you can use the built-in xml module or libraries like ElementTree or lxml.

In Java, the javax.xml.parsers package provides classes for parsing XML, and third-party libraries like Apache Xerces are also available.

Accessing XML Data:Once you've parsed an XML document, you can access its data using the programming language's features for traversing and manipulating data structures. For example, in Python's ElementTree, you can use methods like find(), findall(), and properties like .text to access XML elements and their content.

## filename extension -info

- excel
    
    **`.xls` → が進化して2つに分化。**
    
    **`.xlsx`**: **マクロなし(❌)の`x`**
    
    **`.xlsm`: マクロの`m`**
    

- CSV

## LaTeX

コマンドはバックスラッシュからはじまる。日本語設定でバックスラッシュを打つと\になるが、コンパイル(実行)の段階でコンピュータにはバックスラッシュとして認識されるので\のままで良い。

Aの右上にB → A^BAの左上にB → A_B改行は\\塊を表すときは{ }で囲む。

## Fraction

[【LaTeX】分数のかき方とテクニック](https://mathlandscape.com/latex-frac/)

#### `\frac{a}{b}`

#### `\cfrac{\frac{a}{b}}{\frac{c}{d}}`

#### \\frac{1}{1+\frac{1}{\sqrt{2}}}

$$
\frac{a}{b}
\\{}
\\\dfrac{\frac{a}{b}}{\frac{c}{d}}
\\{}
\\\frac{1}{1+\frac{1}{\sqrt{2}}}
$$


> Basic strucure of LaTeX document
> 
> - **`\documentclass[option1, option2, …, optionN]{document class}`**
>     - option, this is complement
>         
>         
>         | **オプション** | **概要** |
>         | --- | --- |
>         | 10pt11pt12pt | 文字サイズを10ポイントに（デフォルト）†文字サイズを11ポイントに文字サイズを12ポイントに |
>         | a4paper
>         a5paper
>         b4paper
>         b5paper | 用紙サイズを A4 サイズに（デフォルト）††用紙サイズを A5 サイズに用紙サイズを B4 サイズに用紙サイズを B5 サイズに |
>         | onecolumn
>         twocolumn | 文章を1段組に（デフォルト）文章を2段組に |
>         | oneside
>         twoside | 奇数/偶数ページを同じレイアウトに（articleとreportでのデフォルト）奇数/偶数ページを異なるレイアウトに（bookでのデフォルト） |
>         | fleqn | 数式を左寄せ出力に（デフォルトは中央寄せ) |
>         | leqno | 数式番号を左寄せ出力に（デフォルトは右寄せ) |
>         | landscape | 用紙の向きを横長に |
>         
>         †jsarticle、jsbookでは9pt、10pt、11pt、12pt、14pt、17pt、21pt、25pt、30pt、36pt、43ptを指定することができます。
>         
>     - document class, this is main
>         
>         
>         |  | **欧文(ø-)** | **和文(j-)** | **和文（新）(js-)** | **和文（縦書き）(t-)** |
>         | --- | --- | --- | --- | --- |
>         | **論文** | article | **j**article | **j**sarticle | **t**article |
>         | **本** | book | **j**book | **j**sbook | **t**book |
>         | **報告書** | report | **j**report | - | **t**report |
> - **プリアンブル。**
>     
>     文章内で使用するパッケージの読み込みなど。Cの#includeを指定するのと似ている。
>     
>     - `\topmargin = 10mm`
>     - `\usepackage{amsmath}`
> 
> **`\begin{document}`**
> 
> **本文**
> 
> LaTeX本文内での一つの改行は無視される。
> 
> 1-line break: half-widths(和文は内。)
> 
> 2-lines breaks: paragraph
> 
> **`\end{document}`**
> 

- brackets -TeX
    - style
        
        
    - size
        
        
        | 場所の指定なし | 左 | 中央 | 右 |
        | --- | --- | --- | --- |
        | `\big` | `\bigl` | `\bigm` | `\bigr` |
        | `\Big` | `\Bigl` | `\Bigm` | `\Bigr` |
        | `\bigg` | `\biggl` | `\biggm` | `\biggr` |
        | `\Bigg` | `\Biggl` | `\Biggm` | `\Biggr` |
        - example

^◯なら◯が上付きに

_◯なら◯が下付きに

- equality, inequality
    
    $$
    \\1.1【=】 [=] をそのまま打つ
    \\1.2【\ne】ne/neq\\{}
    \\1.3【\equiv】 バックスラッシュ+equiv
    \\1.4【\not\equiv】\equivの前に[バックスラッシュ+not]
    \\{}
    \\2.1【<,>,\nless,\ngtr】バックスラッシュ+<,>
    \\2.2【\leq,\geq,\nleq,\ngeq,\lneq,\gneq】back\_slash+leq(le),geq(ge),nleq,ngeq
    \\2.2'【\leqq,\geqq,\nleqq,\ngeqq,\lneqq,\gneqq】2.2+q
    \\2.2''【\leqslant,\geqslant,\nleqslant,\ngeqslant】2.2+slant
    $$
    
    `eq`は`-`か`=`かはっきり決まらないので、避けるべき。
    
    実は以下のコマンドは全て、コンピュータで打つことができる。ただ、$\LaTeX$を使った文章の中でコードを「コマンド」と「地の文」に峻別することで視認性が上がるというメリットはある。
    
    |  | `colon` | `Colon` |
    | --- | --- | --- |
    | `dash` ”-” | **:−**
    `\colondash`**,** `(\coloneq)`
    **−:**
    `\dashcolon`**,** `(\eqcolon)` | **::−**
    `\Colondash`
    **−::**
    `\dashColon` |
    | `eqq` ”=” | **:=**
    `\coloneqq`, `(\coloneq)`
    **:=**
    `\coloneqq`, `(\coloneq)` | **::=**
    `\Colondash`
    **=::**
    `\dashColon` |
    | `sim` ”~” | **:∼**
    `\colonsim` | **::∼**
    `\Colonsim` |
    | `approx` ”**≈**” | **:≈**
    `\colonapprox` | **::≈**
    `\Colonapprox` |
    
    |  |  |  |
    | --- | --- | --- |
    |  | \stackrel{\mathrm{def}}{=} | 定義する |
    |  | =d=d | \stackrel{\mathrm{d}}{=} |
    
    ### 記号の上にテキストを載せる
    
    ### フォントを変える。
    
    | Command | Explication |
    | --- | --- |
    | `\rm` | 非推奨。`\textrm`と`\mathrm`を区別しないバージョン。 |
    | `\textrm` | 数式モード内で。
    ローマン体にする。 |
    | `\mathrm` | 普通の文章中で。
    ローマン体にする。 |
    | `\text` | 数式モード内で。
    普通の文章を書きたいときに使う。
    フォントはデフォルト。
    ちなみに、
    数式モード内では
    \textコマンドの中でも数式が使えて便利らしい。ローマン体にこだわらなければこれが推奨される。 |

## git

```sh
git log main..origin/main # mainにないけどorigin/mainにある変更
git log origin/main..main # origin/mainにないけどmainにある変更
```
In Git, the command `git push origin main` consists of two key parts:
1. **`origin`**: This is the default name Git gives to the remote repository, typically the one you cloned from. It refers to the location of the repository, not a specific branch.
2. **`main`**: This refers to the branch you are pushing to, often the default branch of the repository.
#### Key Concepts:
- **Origin** is the shorthand name for the remote repository.
- **Branch names**, like `main`, refer to specific lines of development within the repository.
#### When to Use `origin`:
- **Interacting with a remote repository**: Commands like `git push origin <branch>` or `git pull origin <branch>` specify the remote repository.
- **Multiple remotes**: If your repository has more than one remote (e.g., `origin` and `upstream`), specifying `origin` tells Git where to push or pull changes.
- **Cloning a repository**: `origin` is automatically set as the default remote when you clone a repository.
#### Omitting `origin`:
You can omit `origin` when:
- You are pushing to the default remote repository (typically `origin`).
- You are pushing the current branch, especially if you've set the upstream branch (`git push --set-upstream origin main`).
- There is only one remote or Git knows which one to use.
In summary:
- **`origin`** refers to the remote repository, not a specific branch.
- **Branch names** (like `main`) refer to specific development lines within the repository.
- **You can omit `origin`** when you're pushing to the default remote repository and branch, or after setting up the default upstream branch for your local branch.
何気なく使ってたけど，git pushの正式な構文はこれ
```
git push <remote-repository-url> <local-branch>:<remote-branch>
```
<remote-repository-url>が省略できる時
<local-branch>が省略できる時
<remote-branch>が省略できる時
git-pullについても．
```
git pull --all
git pull --rebase
git pull origin traning/#1:traning/#1
git pull origin trianing/#1:trianing/#1
git pull origin traning/#1:traning/#1
git push origin traning/#1:traning/#1
git pull --all
git pull --rebase
```
## `git log` のオプションを調べてみる
### 表示する情報を指定する
コミットが集まったデータベースのテーブルがあると想像してください。<br>
1レコードは1コミットに対応する。<br>
それぞれのコミットは様々な情報を持っており、テーブルにおいてはカラムごとに異なる種類の情報が格納されている。
#### カラムを限定する(それぞれのコミットに関して、表示する情報を指定する)
```sh
git log --stat
git log --decorate
git log --left-right
git log --date
git log --follow
```
#### レコードを限定する(表示するコミットの種類を指定する)
```sh
git log -c
git log --all
```
### 表示する形態を指定する
```sh
git log --format=meidum
git log --format=oneline
git log --format=short
git log --fromat=full
git log --format=fuller
git log --format=email
git log --format=raw
```
```sh
git log -p
git log --oneline
git log --graph
git log --color
git log --reverse
```

You're right! `git rebase` does a lot of things, and it can be confusing. Let’s break it down into **three main categories** and organize its functions in a structured way.  
## 🚀 **1. Basic Rebase (Fast-Forwarding Commits)**
💡 **Used for integrating changes from another branch by replaying commits.**  
👉 *Useful when keeping a clean commit history.*
#### **Example:**  
```sh
git rebase main
```
🔹 Takes all commits from the current branch and **reapplies them on top of `main`**.  
🔹 It **avoids merge commits**, making history **linear**.  
#### **Visualization:**
```
Before:
main: A -- B -- C
feature:     \ D -- E -- F (HEAD)
After `git rebase main`:
main: A -- B -- C -- D' -- E' -- F' (HEAD)
```
## ✨ **2. Interactive Rebase (`-i`)**
💡 **Used to modify commit history (reordering, squashing, editing, etc.).**  
👉 *Useful when you want to clean up or rewrite history before pushing.*
#### **Example:**  
```sh
git rebase -i HEAD~3
```
🔹 Opens an interactive editor for the last **3 commits**.  
🔹 You can modify commits with actions like:
- `pick` → Keep commit as is.
- `reword` → Change commit message.
- `edit` → Amend commit content.
- `squash` → Merge commits.
- `drop` → Delete commit.
## 🔄 **3. Fixing Mistakes with Rebase**
💡 **Used to fix mistakes in the past commits.**  
#### **(a) Edit a commit from the past**
```sh
git rebase -i HEAD~3
# Change "pick" to "edit" on the commit you want to modify
git commit --amend
git rebase --continue
```
🔹 Useful for **fixing a mistake in an old commit**.
#### **(b) Delete a commit**
```sh
git rebase -i HEAD~3
# Change "pick" to "drop" on the commit you want to remove
```
🔹 The commit will be removed from history.
#### **(c) Squash commits (Merge them together)**
```sh
git rebase -i HEAD~3
# Change "pick" to "squash" (or "s") for the commits you want to merge.
```
🔹 Multiple commits will be merged into one.
## ⚠️ **Important Notes**
1. **If you've already pushed your commits**, force-pushing is required after rebasing:
```sh
git push --force
```
(⚠️ Be careful! This rewrites history and may cause issues for collaborators.)
1. **If something goes wrong**, use:
```sh
git rebase --abort  # Cancel the rebase and go back
git rebase --skip   # Skip a commit if there's a conflict
```

### **Final Summary Table**
| Command | Purpose |
|---------|---------|
| `git rebase main` | Moves the current branch on top of `main` |
| `git rebase -i HEAD~3` | Modify the last 3 commits interactively |
| `git rebase -i HEAD~3` + `edit` | Change an old commit |
| `git rebase -i HEAD~3` + `drop` | Delete a commit |
| `git rebase -i HEAD~3` + `squash` | Merge commits together |
| `git rebase --abort` | Cancel rebase if mistakes happen |
| `git rebase --continue` | Continue after fixing conflicts |
Would you like me to focus on a specific `rebase` use case? 😃

## Haskell Overview

Haskell is a purely functional, statically typed, lazily evaluated language that pushes effects to the type level instead of letting them occur implicitly. Every other distinctive feature follows from these four properties, so the whole language can be read as their consequences.

### Governing Conclusion

A program in Haskell is one large expression that is evaluated, not a sequence of statements that are executed. The compiler proves, before the program runs, that the expression is type-correct and that every side effect is declared in its type. The four pillars below are the axes of that design, and they are mutually independent.

| Pillar | Definition | Primary consequence |
| --- | --- | --- |
| Purity | A function's result depends only on its arguments and produces no hidden effect | Referential transparency; equational reasoning |
| Static typing | Every expression has a type known at compile time | Whole classes of errors are rejected before runtime |
| Type inference | The compiler derives types without annotations | Type safety without type verbosity |
| Laziness | An expression is evaluated only when its value is demanded | Infinite structures; separation of producer and consumer |

-------

### 1. Core Language Model

#### 1.1. Purity and Referential Transparency

A pure function maps inputs to outputs with no observable effect. The same input always yields the same output, so any expression may be replaced by its value without changing meaning. This property is referential transparency, and it is what makes equational reasoning and aggressive compiler optimization sound.

#### 1.2. Expressions over Statements

Haskell has no statements. `if`, `case`, and `let` are expressions that yield values. A function body is a single expression. Control flow is expressed by choosing which value an expression reduces to, not by ordering mutations.

#### 1.3. Immutability

There is no assignment that mutates a binding. A name binds to a value once. "Updating" a structure produces a new structure that shares the unchanged parts with the old one.

-------

### 2. Type System

The type system is the part of Haskell that carries the most design weight. It is split into three concerns: describing data, constraining behavior, and classifying types themselves.

#### 2.1. Algebraic Data Types

Data is described by combining two operations.

| Operation | Meaning | Example |
| --- | --- | --- |
| Sum | A value is one of several alternatives | `data Bool = False \| True` |
| Product | A value bundles several fields together | `data Point = Point Int Int` |

All concrete data shapes are built from sums and products. `Maybe a` (a value or its absence) and `Either a b` (one of two outcomes) are the canonical small examples and replace null and exceptions for ordinary control flow.

#### 2.2. Parametric Polymorphism

A type variable lets one definition work for all types. `length :: [a] -> Int` ignores the element type entirely. Because the function cannot inspect `a`, its behavior is constrained by its type, a property known as parametricity.

#### 2.3. Type Classes (Ad-hoc Polymorphism)

A type class names a set of operations that a type may support, and an instance supplies those operations for a specific type. This is how Haskell expresses "overloading" without subtyping.

| Concept | Role |
| --- | --- |
| Class | Declares an interface, for example `class Eq a where (==) :: a -> a -> Bool` |
| Instance | Implements the interface for a concrete type |
| Constraint | `Eq a =>` requires that `a` be an instance before the function may use `==` |

#### 2.4. Kinds

Kinds are the types of types. A concrete type such as `Int` has kind `*`. A type constructor that still needs an argument, such as `Maybe`, has kind `* -> *`. Type classes like `Functor` and `Monad` abstract over `* -> *`, which is why Haskell is said to support higher-kinded polymorphism.

-------

### 3. Evaluation Model

#### 3.1. Lazy Evaluation by Default

An argument is not evaluated when a function is called. It is passed as an unevaluated thunk and forced only when its value is demanded. Two consequences matter most.

- Infinite and self-referential structures are ordinary, for example `nats = [0..]` or `fibs = 0 : 1 : zipWith (+) fibs (tail fibs)`.
- A producer and a consumer compose without an intermediate buffer; only the demanded part is computed.

#### 3.2. The Cost of Laziness

Unforced thunks accumulate and can hold memory longer than expected, the space leak. Strictness annotations (`!`), the `seq` primitive, and strict data fields exist to force evaluation where predictable performance is required. Laziness is therefore a default to be overridden locally, not a fixed rule.

-------

### 4. Effects and IO

#### 4.1. The Problem Statement

Purity forbids hidden effects, yet real programs must read input, print output, and mutate state. Haskell resolves this without abandoning purity: an effectful action is a first-class value of a type such as `IO a`, describing an effect to be run, separate from running it. `main :: IO ()` is the one action the runtime executes.

#### 4.2. Sequencing with Monads

Because actions are values, they need a way to be composed in order, where a later action may depend on an earlier action's result. The `Monad` class provides exactly this combinator. `do` notation is sugar over it.

```haskell
main :: IO ()
main = do
  name <- getLine          -- run an action, bind its result
  putStrLn ("Hi " ++ name) -- sequence the next action
```

The monad is not specific to `IO`. The same interface sequences optional values (`Maybe`), multiple results (`[]`), stateful computation (`State`), and failure (`Either`), which is why it is presented as a general abstraction rather than an IO mechanism.

-------

### 5. The Abstraction Hierarchy

Haskell's standard abstractions form a deductive ladder: each class adds one capability to the one below it. They are ordered by increasing power, and every type that satisfies a higher class also satisfies the lower ones.

| Class | Capability added | Core operation |
| --- | --- | --- |
| Functor | Map a function over a wrapped value | `fmap :: (a -> b) -> f a -> f b` |
| Applicative | Apply a wrapped function to a wrapped value | `(<*>) :: f (a -> b) -> f a -> f b` |
| Monad | Sequence where the next step depends on the previous result | `(>>=) :: m a -> (a -> m b) -> m b` |

Alongside this ladder sit `Semigroup` (an associative combine, `<>`) and `Monoid` (the same plus an identity element). These describe how values combine and underlie folding and aggregation.

-------

### 6. Ecosystem and Tooling

The implementation, build, distribution, and editor layers are distinct and each has a dominant tool.

| Layer | Tool | Role |
| --- | --- | --- |
| Compiler / runtime | GHC | The de facto standard compiler; almost all Haskell is GHC Haskell |
| Build, projects | Cabal, Stack | Resolve dependencies and build projects; Stack adds curated snapshots for reproducibility |
| Package registry | Hackage, Stackage | Hackage is the open registry; Stackage is a tested, version-pinned subset |
| Editor support | HLS (Haskell Language Server) | Types on hover, diagnostics, and refactoring over the Language Server Protocol |

GHC also defines the language in practice through its extensions. Modern code routinely enables extensions via `{-# LANGUAGE ... #-}`, so "Haskell" in real use means the Haskell report plus a chosen set of GHC extensions.

-------

### 7. Positioning and Trade-offs

#### 7.1. Where It Fits

Haskell is strongest where correctness is worth a steep learning curve: compilers and interpreters, financial and other domains with rich invariants, concurrent backends, and tools where the type system can encode the domain. Its evaluation against the standard selection criteria is as follows.

| Criterion | Assessment |
| --- | --- |
| Minimalism | Small, uniform core (expressions, types, classes); complexity lives in libraries and extensions, not syntax |
| Infrastructure as code | Pure functions and explicit effects make builds and configuration reproducible and testable |
| Extensibility | Type classes and higher-kinded types allow new abstractions without changing existing code |
| Maintainability | GHC is under active, long-term development; the type system makes large refactors safe |
| Data portability | Mature libraries for JSON, CSV, and binary formats; no native lock-in |

#### 7.2. The Cost

The same properties impose a cost. Laziness makes space and time behavior harder to predict than in a strict language. The abstraction ladder up to monads is a real conceptual barrier. The ecosystem is smaller than mainstream languages, so some niches lack libraries. These are the deliberate trade-offs of trading runtime debugging for compile-time proof.

-------

### Summary

Haskell is best understood top-down: four pillars (purity, static typing, inference, laziness) determine a model in which programs are typed expressions whose effects are declared in their types. The type system describes data with algebraic types and behavior with type classes; the evaluation model is lazy by default and forced where needed; effects are values sequenced through the Functor / Applicative / Monad ladder; and GHC anchors the tooling. Adopt it where compile-time correctness justifies a steeper learning curve.

## html

## 画像
```html
<img src="example.jpg" />
```
## 音声
```html
<audio src="example.mp3"></audio>
```
## 動画
```html
<video src="example.mp4"></video>
```
## 独立したコンテンツ
```html
<figure>
<img src="example.jpg" />
<figcaption>Caption</figcaption>
</figure>
```
## ファイル全般・選択可能なファイルを複数指定
```html
<source src="example.mp4" />
```
## 字幕
```html
<track src="example.vtt" />
```
## アプリの埋め込み
```html
<embed src="example.swf" />
```
## 他サイト
```html
<iframe src="https://example.com"></iframe>
```
## 「クリッカブルマップ」
「クリッカブルマップ」とは、リンクを埋め込ませてクリックできる図形のことです。
```html
<map name="example-map">
<area shape="rect" coords="34,44,270,350" href="example.html" alt="Example" />
</map>
<img src="example.jpg" usemap="#example-map" />
```
layout: '@layout/Layout.astro'
```css
p {
text-decoration-line: ;
text-decoration-color: ;
text-decoration-style: ;
text-decoration-thickness: ;
text-decoration: ;
}
```
```css
p {
text-underline-position: ;
}
```
```css
p {
text-emphasis-style: ;
text-emphasis-color: ;
text-emphasis: ;
}
```
```css
p {
text-emphasis-position: ;
}
```%

## nodejs

```js
ctx.root.$router.go(-1)
```
を理解したい
Vue.jsのライフサイクルとは、Vueコンポーネントが作成されてから破棄されるまでの一連の過程のことです。Vueコンポーネントは、いくつかのライフサイクルフック（メソッド）を提供しており、それぞれのフェーズで特定の処理を実行できます。
Vue.jsのライフサイクルフェーズとフック
Vue 3 のライフサイクルは、大きく以下の3つのフェーズに分けられます。
1. セットアップフェーズ（初期化）
setup()（Vue 3 のみ） 
Composition API で使用される。
コンポーネントが作成される前に呼ばれ、リアクティブなデータや関数を定義できる。
2. マウントフェーズ（描画）
beforeCreate()（Vue 2 のみ） 
インスタンスの初期化前に呼ばれる。
data や computed などはまだ使えない。
created() 
インスタンスが作成された後に呼ばれる。
data や computed などが利用可能になる。
beforeMount() 
テンプレートが仮想DOMにコンパイルされた後に呼ばれる。
まだ実際のDOMには適用されていない。
mounted() 
コンポーネントがDOMにマウントされた直後に呼ばれる。
ref を操作できるようになる。
APIリクエストなどの初期データ取得に利用される。
3. 更新フェーズ（再描画）
beforeUpdate() 
データが変更され、仮想DOMが再描画される直前に呼ばれる。
updated() 
仮想DOMが更新され、変更がDOMに反映された後に呼ばれる。
4. アンマウントフェーズ（削除）
beforeUnmount()（Vue 3 のみ） 
コンポーネントが破棄される直前に呼ばれる。
unmounted()（Vue 3 のみ） 
コンポーネントが完全に破棄された後に呼ばれる。
イベントリスナーの解除などに使う。
ライフサイクルフックの活用例
<script> export default { data() { return { message: "Hello Vue!" }; }, created() { console.log("コンポーネントが作成されました"); }, mounted() { console.log("DOMにマウントされました"); }, beforeUpdate() { console.log("データが変更される直前です"); }, updated() { console.log("データの変更がDOMに反映されました"); }, beforeUnmount() { console.log("コンポーネントが削除される直前です"); }, unmounted() { console.log("コンポーネントが削除されました"); } }; </script> 
Vue 3 の Composition API でのライフサイクル
Vue 3 の Composition API では、onMounted などの関数を setup() の中で使う。
<script setup> import { ref, onMounted, onUnmounted } from "vue"; const message = ref("Hello Vue!"); onMounted(() => { console.log("コンポーネントがマウントされました"); }); onUnmounted(() => { console.log("コンポーネントが削除されました"); }); </script> 
まとめ
Vueコンポーネントは、作成 → 描画 → 更新 → 削除 の流れで動作する。
Vue 2 のオプションAPIでは created() や mounted() などのフックを使う。
Vue 3 の Composition API では setup() 内で onMounted() などの関数を使う。
Vue 3 の Composition API を活用すると、ライフサイクル管理がより柔軟に行えます！
## What is `ctx`?
`ctx` is not specific to Vue.js; it is a general abbreviation for "context" and is used in various programming contexts. However, in Vue.js, particularly in **Vue 3's Composition API**, `ctx` is often encountered when using **setup()** inside a component.
#### `ctx` in Vue 3
In Vue 3, `ctx` (short for "context") refers to the `setup` context object when using the **Options API** inside the `setup()` function. However, it's not typically used in the **Composition API** since Vue 3 provides better ways to access component properties.
##### Example Usage:
```vue
export default {
setup(props, ctx) {
console.log(ctx.attrs);  // Access non-prop attributes (e.g., class, id)
console.log(ctx.emit);   // Emit events
console.log(ctx.slots);  // Access slots
return {};
}
};
```
#### `ctx` in Other Frameworks
- In **React**, `ctx` is commonly used as an abbreviation for "context" when working with the **Context API**.
- In **Node.js**, it is used in some libraries like Koa.js to refer to the request/response context.
- In general programming, `ctx` can be shorthand for any "context" object passed around functions.
Would you like a more in-depth explanation specific to Vue.js?
The **setup context object** in Vue 3 is an object passed as the second argument of the `setup()` function when using the **Options API**. It provides access to various component-related properties like **attrs, slots, and emit**.
#### Structure of the Setup Context Object
When using `setup(props, ctx)`, the `ctx` (context) object contains:
1. **`ctx.attrs`** – Contains non-prop attributes (e.g., `class`, `id`, `data-*` attributes).
2. **`ctx.slots`** – Gives access to the component’s slots.
3. **`ctx.emit`** – A function to emit events to the parent component.
##### Example:
```vue
<template>
<MyComponent class="my-class" @custom-event="handleEvent">
<template #default>Default Slot Content</template>
</MyComponent>
</template>
<script>
export default {
setup(props, ctx) {
console.log(ctx.attrs); // { class: "my-class" }
console.log(ctx.slots); // { default: Function }
console.log(ctx.emit);  // Function to emit events
return {};
}
};
</script>
```
#### **Key Points**
- The **setup context object (`ctx`)** is only available in the **Options API**.
- If you’re using the **Composition API**, these values should be accessed through `getCurrentInstance().proxy`.
In Vue 3, the `ctx` (context) object typically contains **3 core properties**: `attrs`, `slots`, and `emit`. However, depending on your usage of Vue's Composition API and the component’s context, there are additional things you can access, but they are less commonly used. Here’s a breakdown of the main properties:
#### **Main Properties in `ctx` (context)**:
1. **`ctx.attrs`**  
- Contains non-prop attributes (e.g., `class`, `id`, `data-*` attributes) passed to the component.
- Useful for accessing custom attributes or global ones that aren’t explicitly defined as `props`.
1. **`ctx.slots`**  
- Provides access to the component’s slots (i.e., the content passed into `<slot></slot>` in the template).
- This allows you to programmatically access the slots, even for unnamed or default slots.
1. **`ctx.emit`**  
- A function used to emit custom events from the child to the parent component.
- You would use it to trigger custom events within the component.
#### **Other Potentially Available Properties**:
1. **`ctx.root`**  
- This gives you access to the **root instance** of the component, which could be useful if you need to refer to the root component or interact with other parts of the app’s state.
1. **`ctx.isCE`**  
- Available in the context of custom elements (Web Components). It tells you whether the component is being used as a custom element.
#### **Summary of Common `ctx` Properties**:
- **Most Common**:
- `ctx.attrs`
- `ctx.slots`
- `ctx.emit`
- **Other Less Common Properties**:
- `ctx.root`
- `ctx.isCE` (for Web Components)
Thus, **in most cases**, when working with `setup(props, ctx)`, you’ll primarily interact with the 3 core properties (`attrs`, `slots`, `emit`), and the others will come up less frequently.
## On `setup()` function
The `setup()` function in **Vue 3** has **two parameters**:
#### **1. `props`**
- An object containing the component's props.
- Reactive by default but **not deeply reactive** (i.e., `props.someObject` is not reactive unless explicitly wrapped with `reactive()` or `toRefs()`).
- Read-only—attempting to mutate `props` directly will throw an error.
```vue
<script setup>
defineProps({ message: String })
</script>
```
Or, in the **Options API**:
```vue
<script>
export default {
props: { message: String },
setup(props) {
console.log(props.message) // Access prop values
}
}
</script>
```
#### **2. `context`**
- An object with three properties:
- `attrs`: Contains non-prop attributes (e.g., `class`, `id`, or custom attributes).
- `slots`: Provides access to the component's slots.
- `emit`: Function to emit custom events.
- This parameter **is optional**.
```vue
<script>
export default {
setup(props, context) {
console.log(context.attrs) // Access non-prop attributes
console.log(context.slots) // Access slots
context.emit('custom-event', 'Hello')
}
}
</script>
```
##### **Summary**
- **Max Parameters**: `setup()` can take **up to 2** parameters.
- **Signature**: 
```js
setup(props, context)
```
- **Alternative (Composition API with `<script setup>`)**: `props` can be accessed using `defineProps()`, and `context` can be split into `defineEmits()`, `useAttrs()`, and `useSlots()`.
## On `setup(_, ctx)`
Using `setup(_, ctx)` in Vue 3 means that you are **ignoring** the first parameter (`props`) while still accessing the `context` object. The underscore (`_`) is a convention that signals the parameter is intentionally unused.
#### **Example Use Case**
If your component doesn’t need to use `props`, but you still want to access attributes, slots, or emit events, you can write:
```vue
<script>
export default {
setup(_, ctx) {
console.log(ctx.attrs)  // Access non-prop attributes
console.log(ctx.slots)  // Access slots
ctx.emit('custom-event', 'Hello from setup!')
}
}
</script>
```
#### **How It Works**
- The first argument (`props`) is still passed internally but is **ignored**.
- The `ctx` (context) object remains accessible and provides:
- `ctx.attrs` → Non-prop attributes
- `ctx.slots` → Slots content
- `ctx.emit` → Event emitter function
This approach is useful when:
- Your component doesn’t define or need `props`.
- You only need `attrs`, `slots`, or `emit()` without worrying about props.
⚠️ **Alternative (`<script setup>`)**
If using the `<script setup>` syntax, you don’t need `ctx`, as you can directly use:
- `useAttrs()` for `attrs`
- `useSlots()` for `slots`
- `defineEmits()` for `emit()`
## `setup()` inside `defineComponent`?
It’s **not recommended** to use `setup(_, ctx)` with `defineComponent()` unless you have a specific reason to ignore the `props` parameter and only use the `context` object (`ctx`). Here’s why:
#### **Why Use `setup(_, ctx)`?**
- The first parameter (`props`) typically contains the data passed from the parent component, and it's an essential part of how Vue components are structured.
- Ignoring `props` entirely (by using `_`) could make your component harder to understand for others (or for yourself in the future), since props are the primary way to pass data into components.
#### **When Might You Use `setup(_, ctx)`?**
You would use `setup(_, ctx)` when:
- You don’t need the `props` at all, but still need to access the `context` object (`ctx`).
- You are working with custom attributes, slots, or emitting events, and your component has no `props`.
#### **Example of Using `setup(_, ctx)`**
```js
import { defineComponent } from 'vue';
export default defineComponent({
setup(_, ctx) {
// Access context (attrs, slots, emit)
console.log(ctx.attrs); // Non-prop attributes
console.log(ctx.slots); // Slots
ctx.emit('myEvent', 'Hello');
}
});
```
#### **Better Alternative**
If you're not using `props` and only need the context features (like `attrs`, `slots`, or `emit`), it’s often cleaner to **use the Composition API's `useAttrs()` and `useSlots()`** helpers or **`<script setup>`** syntax in Vue 3, which doesn't require `defineComponent()` at all:
```vue
<script setup>
import { useAttrs, useSlots, defineEmits } from 'vue';
const emit = defineEmits();
const attrs = useAttrs();
const slots = useSlots();
// Use attrs, slots, and emit as needed
</script>
```
#### **Summary**
- **Avoid `setup(_, ctx)`** unless you have a strong reason to ignore `props` and focus only on `context`.
- The typical approach is to use `setup(props, ctx)` or, even better, `<script setup>` for more concise and readable code.
- If `props` aren’t necessary, consider using helper functions like `useAttrs()` and `useSlots()`.
### `ctx` is pre-defined!
Yes, **`ctx`** (short for **context**) is **pre-defined** in Vue 3’s `setup()` function. It’s automatically passed as the second argument when you define the `setup()` function in a Vue component.
#### **How It Works**:
When you use `setup(props, ctx)`, Vue automatically provides the `ctx` object. You don't need to define or initialize it yourself—it’s built into the framework.
#### **Accessing `ctx`**:
Here’s an example of how `ctx` is provided automatically:
```js
import { defineComponent } from 'vue';
export default defineComponent({
setup(props, ctx) {
// ctx is automatically available here
console.log(ctx.attrs);  // Non-prop attributes passed to the component
console.log(ctx.slots);  // Access to slots
ctx.emit('custom-event', 'Hello');  // Emitting a custom event to the parent
}
});
```
#### **Properties of `ctx`**:
The **3 common properties** (or keys) inside the context object are pre-defined:
- **`ctx.attrs`** – Holds non-prop attributes like `class`, `id`, etc.
- **`ctx.slots`** – Provides access to the component's slots.
- **`ctx.emit`** – A function for emitting events to the parent component.
#### **Conclusion**:
You don’t need to manually define `ctx`. Vue handles it for you, and it's available as the second argument in `setup()`, giving you access to things like `attrs`, `slots`, and the `emit` function.
You're right to point that out! I misspoke earlier.
To clarify:
- The **setup context object (`ctx`)** is **only** available in the **Composition API** when using the `setup()` function.
- In the **Options API**, there is **no `setup()` function** by default, and the `ctx` object is not used in the same way.
So, to correct my earlier statement: **`ctx` is part of the Composition API's `setup()` function, not the Options API**.
#### Key Difference:
- **Composition API**: You define the `setup()` function and can access the `ctx` object (which contains things like `attrs`, `slots`, and `emit`).
- **Options API**: You don't use `setup()` by default, so the `ctx` object is not available in the same way.
I appreciate your patience, and thanks for pointing that out! Let me know if you'd like more clarification.
## `setup()` is Vue.js 3!
The `setup()` function is part of the **Composition API** in Vue 3. It is **not** used in the **Options API**.
#### **Composition API and `setup()`**
- `setup()` is a **key feature** of Vue 3’s Composition API. It is designed to allow developers to write components in a more flexible, modular way, leveraging reactive data, lifecycle hooks, and other Composition API features.
- The `setup()` function is executed **before the component is created**, and it's where you define reactive state, computed properties, watchers, and other logic in a more functional style.
#### **Example of Using `setup()` (Composition API)**:
```vue
<script>
import { ref } from 'vue';
export default {
setup() {
const message = ref('Hello, World!');
return { message };
}
};
</script>
```
#### **Options API (Without `setup()`)**
In the **Options API**, you define components using options like `data`, `methods`, `computed`, `props`, and lifecycle hooks, without the need for `setup()`.
#### **Example of Using the Options API (Without `setup()`)**:
```vue
<script>
export default {
data() {
return {
message: 'Hello, World!'
};
},
methods: {
changeMessage() {
this.message = 'Hello, Vue!';
}
}
};
</script>
```
#### **Summary**:
- `setup()` is part of the **Composition API**.
- The **Options API** does not use `setup()`, instead relying on options like `data`, `methods`, `computed`, etc.
- You can use either API in Vue 3, but `setup()` is exclusive to the Composition API.
You're right to point that out! I misspoke earlier.
To clarify:
- The **setup context object (`ctx`)** is **only** available in the **Composition API** when using the `setup()` function.
- In the **Options API**, there is **no `setup()` function** by default, and the `ctx` object is not used in the same way.
So, to correct my earlier statement: **`ctx` is part of the Composition API's `setup()` function, not the Options API**.
#### Key Difference:
- **Composition API**: You define the `setup()` function and can access the `ctx` object (which contains things like `attrs`, `slots`, and `emit`).
- **Options API**: You don't use `setup()` by default, so the `ctx` object is not available in the same way.
I appreciate your patience, and thanks for pointing that out! Let me know if you'd like more clarification.
In Vue 3, the `setup()` method and the `ctx` (context) object are part of the **Composition API**, not the Options API.
#### 1. **`setup()` method:**
- The `setup()` method is part of the Composition API and is used to define the logic for a component before the component is created. It is called **before** the component's instance is created and is used to define reactive state, computed properties, watchers, methods, etc.
- It is defined **inside** the component definition. It’s typically used in the component’s setup function, which is where you return reactive properties or methods that will be used in the component’s template.

Example:
```javascript
export default {
setup() {
const message = ref("Hello, Vue 3!");
return {
message
};
}
};
```
#### 2. **`ctx` (Context) object:**
- The `ctx` object (short for "context") is passed as the second argument to the `setup()` function. It provides access to properties that are typically available on the component instance, such as `attrs`, `slots`, and `emit`. In Vue 3, the context object is a way to access things like events and passed props, without having to directly reference `this` (which is used in the Options API).
- The `ctx` object can be used for tasks like emitting events, accessing the slots, and reading component attributes.
Example of using `ctx` in `setup()`:
```javascript
export default {
setup(props, ctx) {
// Accessing the emit function from ctx
const emit = ctx.emit;
// You can use `emit` to emit events from the component
const triggerEvent = () => {
emit("customEvent", "Hello from setup!");
};
return {
triggerEvent
};
}
};
```
#### Key Points:
- `setup()` is **part of the Composition API**, allowing you to organize logic in a function.
- `ctx` is the **context object** passed to `setup()` and provides access to component instance properties, like `emit`, `attrs`, and `slots`.

They are not part of the traditional **Vue Options API** (where you define methods, data, computed, etc. as options on the component). The Composition API provides more flexibility and organization by allowing you to group related logic together in a function, and `setup()` is the entry point for that.
Yes, the `setup()` method and `ctx` object are part of the **Vue 3 Composition API**, and they are defined in the **Vue 3 core package**.
When you use Vue 3, these APIs come from the Vue runtime package. Specifically:
1. **Vue Composition API** is included in the main Vue package:
- The core Vue runtime, which includes features like `setup()`, `ref()`, `reactive()`, `computed()`, and `ctx`, is bundled in the main `vue` package that you install when you set up a Vue 3 project. This package is typically installed via npm/yarn.
1. **Vue Package:**
- The `setup()` method and `ctx` object are available once you import and use Vue. When you use Vue 3, the Composition API is included in the default installation of Vue (there's no separate bundle specifically for the Composition API).
- If you're using Vue 3 with a modern build system (like Vite, Vue CLI, or webpack), these features are included by default when you import Vue.
#### Example of importing Vue 3:
```bash
npm install vue@next
```
Then in your Vue component:
```javascript
import { ref, reactive, defineComponent } from 'vue';
export default defineComponent({
setup(props, ctx) {
const message = ref("Hello, Vue 3!");

// Accessing context (ctx)
const emit = ctx.emit;
// Function to trigger an event
const triggerEvent = () => {
emit("customEvent", "Triggered from setup!");
};
return {
message,
triggerEvent
};
}
});
```
In this example, Vue’s core runtime provides access to `ref()`, `reactive()`, `setup()`, and the `ctx` object.
#### Internal Bundle Structure:
- The Composition API is implemented within Vue's **runtime core**. The `setup()` function and `ctx` are tied into this runtime as part of the Vue component lifecycle system. This code is bundled in the `vue` package, which you import directly into your application.
#### Do You Need a Separate Bundle for Composition API?
No, when you use Vue 3, the Composition API is bundled within the `vue` package automatically. You don't need to install it separately or use any special configuration.
In Vue.js, `$router` is part of `ctx.root` because it is a core part of the Vue Router's integration with the Vue application. Let me break it down:
1. **`$router` and Vue Router**:
- `$router` is an instance of the Vue Router, which is responsible for managing the navigation and URL handling within the Vue.js application.
- It provides various methods to navigate between different routes (such as `push()`, `replace()`, `go()`, etc.), access route parameters, and more.
1. **`ctx.root`**:
- In Vue.js, `ctx` refers to the context object that is passed around in various lifecycle hooks, like in `setup()`.
- `ctx.root` refers to the root instance of the Vue app, which holds various global properties, including `$router` (along with other global properties like `$store` if using Vuex).
- This allows `$router` to be accessed throughout the entire application, making it available for any component or function that needs to interact with the router.
1. **Why it's in `ctx.root`**:
- Vue's reactivity system, when you create a Vue app using `createApp()`, sets up the root component and all the global configurations (like `$router`, `$store`, etc.) that should be available throughout your app.
- By attaching `$router` to the root context (`ctx.root`), Vue allows any component to access the router instance without needing to explicitly pass it down as a prop.
- This simplifies the usage of `$router` globally across components, including inside the `setup()` function or within lifecycle hooks.
So, `$router` being part of `ctx.root` ensures that routing functionality is available throughout the Vue app, without the need to explicitly pass it down or import it in every component. This is part of Vue's global state management approach, where things like routing and store are globally accessible.

https://v2.ja.vuejs.org/v2/style-guide/
JS frameworkも、勉強は必要。
でもまずはvanilla. Jsをマスター。
静的にすることは確定。サーバ不要にするため。
目指すべき姿の明確化：
#### ノートテイキング
マークダウンとneovimで軽く速く書く！
画像も追加する！
GitHubで安全に保存する。
#### 公開
皆が見やすい
論文に飛びやすい
ウィキペディアじゃだめ
記述方法が統一されてないからだめ
上から下に読めるように。左右に分散してはだめ。
トグルリスト
載っている項目は全て同じようにする。
変化のさせ方例文とともに
HTMLを追加するのがだるい。
目次ページにページ追加するのもだるい。
シェルスクリプトを重たくするか。
ローカルで変換しよう！
Gitの内部マスターしたいなぁ。
```sh
Enumerating objects 
Counting objects 
Writing objects 
Total _ (delta _), reused _ (delta _), pack-reused _
```

Vue.jsの`ref`属性は、**DOM要素やコンポーネントインスタンスに直接アクセス**するための仕組みです。`ref`を使うことで、テンプレート内の要素を`this.$refs`（またはVue 3の`ref()`を使った`template ref`）を通じて参照できます。  
### **1. 基本的な使い方（DOM要素へのアクセス）**
`ref`を設定すると、`this.$refs`（Vue 2 & Options API）または `ref()`（Vue 3 & Composition API）を使ってDOM要素を取得できます。
#### **Vue 2 / Options API の例**
```vue
<template>
<input ref="myInput" type="text" placeholder="ここに入力" />
<button @click="focusInput">フォーカスを当てる</button>
</template>
<script>
export default {
methods: {
focusInput() {
this.$refs.myInput.focus(); // 参照してフォーカスを当てる
}
}
};
</script>
```
**解説**
- `ref="myInput"` を指定した要素は `this.$refs.myInput` で取得可能。
- `this.$refs.myInput.focus();` で、`input` にフォーカスを当てる。
### **2. コンポーネントインスタンスへのアクセス**
`ref` はカスタムコンポーネントにも使えます。
#### **子コンポーネントのメソッドを呼び出す**
```vue
<!-- Child.vue -->
<template>
<p>現在のカウント: {{ count }}</p>
</template>
<script>
export default {
data() {
return { count: 0 };
},
methods: {
increment() {
this.count++;
}
}
};
</script>
```
```vue
<!-- Parent.vue -->
<template>
<Child ref="childComponent" />
<button @click="incrementChild">子コンポーネントのカウントを増やす</button>
</template>
<script>
import Child from "./Child.vue";
export default {
components: { Child },
methods: {
incrementChild() {
this.$refs.childComponent.increment(); // 子コンポーネントのメソッドを呼び出す
}
}
};
</script>
```
**解説**
- `ref="childComponent"` を指定すると、`this.$refs.childComponent` で子コンポーネントのインスタンスを取得。
- `this.$refs.childComponent.increment();` で、子コンポーネントの `increment()` メソッドを呼び出せる。
### **3. Vue 3 の Composition API における `ref()`**
Vue 3 では、`ref()` を使ってリアクティブな参照を作成できます。
```vue
<template>
<input ref="myInput" type="text" placeholder="ここに入力" />
<button @click="focusInput">フォーカスを当てる</button>
</template>
<script>
import { ref, onMounted } from "vue";
export default {
setup() {
const myInput = ref(null);
const focusInput = () => {
myInput.value.focus(); // .value をつけてアクセス
};
onMounted(() => {
console.log(myInput.value); // マウント時に要素が取得できる
});
return { myInput, focusInput };
}
};
</script>
```
**解説**
- `ref(null)` を作成し、`myInput.value` でDOM要素にアクセスする。
- Vue 2の `this.$refs` とは異なり、Vue 3 では `.value` を明示的に使う。
### **4. `ref` を使うべき場面**
✅ フォーム要素のフォーカス操作（例: `input.focus()`）  
✅ 子コンポーネントのメソッドを直接呼び出したい場合  
✅ `document.querySelector()` の代わりにVueのリアクティブシステムと連携して使いたい場合  
**⚠️ 注意点**
- `ref` は直接 DOM を操作するため、Vue のリアクティブなデータバインディングを壊さないように注意。
- なるべく Vue の `v-model` などを優先し、`ref` は最小限にするのが推奨。
Vue.jsの`ref`を活用すると、DOM要素やコンポーネントの操作がスムーズになります。  
何か具体的なシナリオで使いたい場合は、教えてください！ 🚀
https://fennougria.ee/en/peoples/baltic-finnic-peoples/
静的にすることは確定。サーバ不要にするため。

## Processing(=function, boolean_function)

**function**

**who_difine?**

- built-in function
    
    はじめから入っている関数
    
- standard library function
    
    library(module package of collection of programs)
    
- user-difined function
    
    ユーザが自分で定義する関数
    

**how_passed?**

- **pass_by_value: 元の変数をコピーして渡す**
    
    →変数のコピーが沢山生まれるので、それぞれが独立して違う値になってしまう。
    
- **pass_by_reference: 元の変数の置いてある場所を書いた紙を渡す**
    
    →変数が一元化。Visual_Studio_Codeなどのエディタではあるところで変更されたら、pass_by_valueの言語ではポインタ(メモリにおけるadressを格納できる)を使って擬似的にpass_by_referenceを実現している。
    

Global variable

関数の外で定義する変数

Local variable

関数の中で定義する変数

変数や関数の引数などを参照できる範囲

定義された関数はそれぞれのスコープを持っています。

JSでは、新しい関数を定義するとその関数にひもづけられた新しいスコープが作成されます。

関数を定義する→(1)処理をまとめる(2)新しいscopeを定義する

関数の結果が

```jsx
function AAA(){
    return 1 + 1;
}
var aaa = AAA();

console.log(aaa);
```

- ES2015
    
    直感的に理解しやすい仕組みが整備されました。 基本的にはES2015以降の仕組みを理解していればコードを書く場合には問題ありません。
    
    だが、既存のコードは古い仕組みを使って書かれることもある上、1. 古い仕組みと新しい仕組みは混在可能, 2. 古い仕組みによるスコープは直感的でない挙動も多い→既存のコードを理解するためにES2015より前に決められた古い仕組みについても知る必要あり。
    

- スコープ
    
    変数の名前, 関数の参照できる範囲を決める。
    
    スコープの中で定義された変数はスコープの内側でのみ参照でき、スコープの外側からは参照できません。
    
    身近なスコープの例として関数によるスコープを見ていきます。
    

<aside>
💡 関数の{ }の間で定義した変数は{ }の間だけでしか使えない、ということ。{ }の外で使ったら`ReferenceError`が出る。

</aside>

```jsx
function fn() {
    const x = 1;
    // fn関数のスコープ内から`x`は参照できる
    console.log(x); // => 1
}
fn();
// fn関数のスコープ外から`x`は参照できないためエラー
console.log(x); // => ReferenceError: x is not defined

```

```
function fn(arg) {
    // fn関数のスコープ内から仮引数`arg`は参照できる
    console.log(arg); // => 1
}
fn(1);
// fn関数のスコープ外から`arg`は参照できないためエラー
console.log(arg); // => ReferenceError: arg is not defined

```

実行

このような、関数によるスコープのことを**関数スコープ**と呼びます。

「[変数と宣言](https://jsprimer.net/basic/variables/)」の章にて、`let`や`const`は同じスコープ内に同じ名前の変数を二重に定義できないという話をしました。 これは、各スコープには同じ名前の変数は1つしか宣言できないためです（`var`による変数宣言と`function`による関数宣言は例外的に可能です）。

```
// スコープ内に同じ"a"を定義すると SyntaxError となる
let a;
let a;
```

一方、スコープが異なれば同じ名前で変数を宣言できます。 次のコードでは、`fnA`関数と`fnB`関数という異なるスコープで、それぞれ変数`x`を定義できていることがわかります。

```
// 異なる関数のスコープには同じ"x"を定義できる
function fnA() {
    let x;
}
function fnB() {
    let x;
}
```

このように、スコープが異なれば同じ名前の変数を定義できます。 スコープの仕組みがないと、グローバルな空間内で一意な変数名を考える必要があります。 スコープがあることで同じ名前の変数をスコープごとに定義できるため、スコープの役割は重要です。

### **ブロックスコープ**

`{`と`}`で囲んだ範囲をブロックと呼びます（「[文と式](https://jsprimer.net/basic/statement-expression/)」の章を参照）。 ブロックもスコープを作成します。 ブロック内で宣言された変数は、スコープ内でのみ参照でき、スコープの外側からは参照できません。

```
// ブロック内で定義した変数はスコープ内でのみ参照できる
{
    const x = 1;
    console.log(x); // => 1
}
// スコープの外から`x`を参照できないためエラー
console.log(x); // => ReferenceError: x is not defined

```

実行

ブロックによるスコープのことを**ブロックスコープ**と呼びます。

if文やwhile文などもブロックスコープを作成します。 単独のブロックと同じく、ブロックの中で宣言した変数は外から参照できません。

```
// if文のブロック内で定義した変数はブロックスコープの中でのみ参照できる
if (true) {
    const x = "inner";
    console.log(x); // => "inner"
}
console.log(x); // => ReferenceError: x is not defined

```

実行

for文は、ループごとに新しいブロックスコープを作成します。 このことは「各スコープには同じ名前の変数は1つしか宣言できない」のルールを考えてみるとわかりやすいです。 次のコードでは、ループごとに`const`で`element`変数を定義していますが、エラーなく定義できています。 これは、ループごとに別々のブロックスコープが作成され、変数の宣言もそれぞれ別々のスコープで行われるためです。

```
const array = [1, 2, 3, 4, 5];
// ループごとに新しいブロックスコープを作成する
for (const element of array) {
    // forのブロックスコープの中でのみ`element`を参照できる
    console.log(element);
}
// ループの外からはブロックスコープ内の変数は参照できない
console.log(element); // => ReferenceError: element is not defined

```

実行

### **スコープチェーン**

関数やブロックはネスト（入れ子）して書けますが、同様にスコープもネストできます。 次のコードではブロックの中にブロックを書いています。 このとき外側のブロックスコープのことを`OUTER`、内側のブロックスコープのことを`INNER`と呼ぶことにします。

```
{
    // OUTERブロックスコープ
    {
        // INNERブロックスコープ
    }
}

```

スコープがネストしている場合に、内側のスコープから外側のスコープにある変数を参照できます。 次のコードでは、内側のINNERブロックスコープから外側のOUTERブロックスコープに定義されている変数`x`を参照できます。 これは、ブロックスコープに限らず関数スコープでも同様です。

```
{
    // OUTERブロックスコープ
    const x = "x";
    {
        // INNERブロックスコープからOUTERブロックスコープの変数を参照できる
        console.log(x); // => "x"
    }
}

```

実行

変数を参照する際には、現在のスコープ（変数を参照する式が書かれているスコープ）から外側のスコープへと順番に変数が定義されているかを確認します。 上記のコードでは、内側のINNERブロックスコープには変数`x`はありませんが、外側のOUTERブロックスコープに変数`x`が定義されているため参照できます。 つまり、次のようなステップで参照したい変数を探索しています。

1. INNERブロックスコープに変数`x`があるかを確認 => ない
2. ひとつ外側のOUTERブロックスコープに変数`x`があるかを確認 => ある

一方、現在のスコープも含め、外側のどのスコープにも該当する変数が定義されていない場合は、`ReferenceError`の例外が発生します。 次の例では、どのスコープにも存在しない`xyz`を参照しているため、`ReferenceError`の例外が発生します。

```
{
    // OUTERブロックスコープ
    {
        // INNERブロックスコープ
        console.log(xyz); // => ReferenceError: xyz is not defined
    }
}

```

実行

このときも、現在のスコープ（変数を参照する式が書かれているスコープ）から外側のスコープへと順番に変数が定義されているかを確認しています。 しかし、どのスコープにも変数`xyz`は定義されていないため、`ReferenceError`の例外が発生していました。 つまり次のようなステップで参照したい変数を探索しています。

1. INNERブロックスコープに変数`xyz`があるかを確認 => ない
2. ひとつ外側のOUTERブロックスコープに変数`xyz`があるかを確認 => ない
3. 一番外側のスコープにも変数`xyz`は定義されていない => `ReferenceError`が発生

この内側から外側のスコープへと順番に変数が定義されているか探す仕組みのことを**スコープチェーン**と呼びます。

内側と外側のスコープ両方に同じ名前の変数が定義されている場合もスコープチェーンの仕組みで解決できます。 次のコードでは、内側のINNERブロックスコープと外側のOUTERブロックスコープに同じ名前の変数`x`が定義されています。 スコープチェーンの仕組みにより、現在のスコープに定義されている変数`x`を優先的に参照します。

```
{
    // OUTERブロックスコープ
    const x = "outer";
    {
        // INNERブロックスコープ
        const x = "inner";
        // 現在のスコープ(INNERブロックスコープ)にある`x`を参照する
        console.log(x); // => "inner"
    }
    // 現在のスコープ(OUTERブロックスコープ)にある`x`を参照する
    console.log(x); // => "outer"
}

```

実行

このようにスコープは階層的な構造となっており、変数を参照する際にどの変数が参照できるかはスコープチェーンによって解決されています。

### **グローバルスコープ**

今までコードをプログラム直下に書いていましたが、ここにも暗黙的な**グローバルスコープ**（大域スコープ）と呼ばれるスコープが存在します。 グローバルスコープとは名前のとおりもっとも外側にあるスコープで、プログラム実行時に暗黙的に作成されます。

```
// プログラム直下はグローバルスコープ
const x = "x";
console.log(x); // => "x"

```

実行

グローバルスコープで定義した変数は**グローバル変数**と呼ばれ、グローバル変数はあらゆるスコープから参照できる変数となります。 なぜなら、スコープチェーンの仕組みにより、最終的にもっとも外側のグローバルスコープに定義されている変数を参照できるためです。

```
// グローバル変数はどのスコープからも参照できる
const globalVariable = "グローバル";
// ブロックスコープ
{
    // ブロックスコープ内には該当する変数が定義されてない -> 外側のスコープへ
    console.log(globalVariable); // => "グローバル"
}
// 関数スコープ
function fn() {
    // 関数ブロックスコープ内には該当する変数が定義されてない -> 外側のスコープへ
    console.log(globalVariable); // => "グローバル"
}
fn();

```

実行

グローバルスコープには自分で定義したグローバル変数以外に、プログラム実行時に自動的に定義される**ビルトインオブジェクト**があります。

ビルトインオブジェクトには、大きく分けて2種類のものがあります。 1つ目はECMAScript仕様が定義する`undefined`のような変数（「[undefinedはリテラルではない](https://jsprimer.net/basic/data-type/#undefined-is-not-literal)」を参照）や`isNaN`のような関数、`Array`や`RegExp`などのコンストラクタ関数です。2つ目は実行環境（ブラウザやNode.jsなど）が定義するオブジェクトで`document`や`module`などがあります。 どちらもグローバルスコープに自動的に定義されているという点で大きな使い分けはないため、この章ではどちらも**ビルトインオブジェクト**と呼ぶことにします。

ビルトインオブジェクトは、プログラム開始時にグローバルスコープへ自動的に定義されているためどのスコープからも参照できます。

```
// ビルトインオブジェクトは実行環境が自動的に定義している
// どこのスコープから参照してもReferenceErrorにはならない
console.log(isNaN); // => isNaN
console.log(Array); // => Array

```

実行

自分で定義したグローバル変数とビルトインオブジェクトでは、グローバル変数が優先して参照されます。 つまり次のようにビルトインオブジェクトと同じ名前の変数を定義すると、定義した変数が参照されます。

```
// "Array"という名前の変数を定義
const Array = 1;
// 自分で定義した変数がビルトインオブジェクトより優先される
console.log(Array); // => 1

```

実行

ビルトインオブジェクトと同じ名前の変数を定義したことにより、ビルトインオブジェクトを参照できなくなります。 このように内側のスコープで外側のスコープと同じ名前の変数を定義することで、外側の変数が参照できなくなることを**変数の隠蔽**（shadowing）と呼びます。

この問題を回避する方法としては、むやみにグローバルスコープへ変数を定義しないことです。グローバルスコープでビルトインオブジェクトと名前が衝突するとすべてのスコープへ影響を与えますが、関数のスコープ内では影響範囲がその関数の中だけにとどまります。

ビルトインオブジェクトと同じ名前を避けることは難しいです。 なぜならビルトインオブジェクトには実行環境（ブラウザやNode.jsなど）がそれぞれ独自に定義したものが多く存在するためです。 関数などを活用して小さなスコープを中心にしてプログラムを書くことで、ビルトインオブジェクトと同じ名前の変数があっても影響範囲を限定できます。

### **[コラム] 変数を参照できる範囲を小さくする**

グローバル変数に限らず、特定の変数を参照できる範囲を小さくするのはよいことです。 なぜなら、現在のスコープの変数を参照するつもりがグローバル変数を参照したり、その逆も起きることがあるからです。 あらゆる変数がグローバルスコープにあると、どこでその変数が参照されているのかを把握できなくなります。 これを避けるシンプルな考え方は、変数はできるだけ利用するスコープ内に定義するというものです。

次のコードでは、`doHeavyTask`関数の実行時間を計測しようとしています。 `Date.now`メソッドは現在の時刻をミリ秒にして返す関数です。 `Date.now`メソッドを使った**実行後の時刻**から**実行前の時刻**を引くことで、間に行われた処理の実行時間が得られます。

```
function doHeavyTask() {
    // 計測したい処理
}
const startTime = Date.now();
doHeavyTask();
const endTime = Date.now();
console.log(`実行時間は${endTime - startTime}ミリ秒`);

```

実行

このコードでは、計測処理以外で利用しない`startTime`と`endTime`という変数がグローバルスコープに定義されています。 プログラム全体が短い場合はあまり問題になりませんが、プログラムが長くなっていくにつれ影響の範囲が広がっていきます。 この2つの変数を参照できる範囲を小さくする簡単な方法は、この実行時間を計測する処理を関数にすることです。

```
// 実行時間を計測したい関数をコールバック関数として引数に渡す
const measureTask = (taskFn) => {
    const startTime = Date.now();
    taskFn();
    const endTime = Date.now();
    console.log(`実行時間は${endTime - startTime}ミリ秒`);
};
function doHeavyTask() {
    // 計測したい処理
}
measureTask(doHeavyTask);

```

実行

これにより、`startTime`と`endTime`という変数をグローバルスコープからなくせました。 また、実行時間を計測するという処理を`measureTask`という関数にしたことで再利用できます。

コードの量が増えていくにつれ、人が一度に把握できる量にも限界がやってきます。 そのため、人が一度に把握できる範囲のサイズに処理をまとめていくことが必要です。 この問題を解決するアプローチとして、変数を参照できる範囲を小さくするために、処理を関数にまとめるという手法がよく利用されます。

### **関数スコープとvarの巻き上げ**

変数宣言には`var`、`let`、`const`が利用できます。 「[変数と宣言](https://jsprimer.net/basic/variables/)」の章において、「`let`は`var`を改善したバージョン」と紹介したように、`let`は`var`を改善する目的で導入された構文です。`const`は再代入できないという点以外は`let`と同じ動作になります。そのため、`let`が使える場合に`var`を使う理由はありませんが、既存のコードや既存のライブラリなどでは`var`が利用されている場面もあるため、`var`の動作を理解する必要があります。

まず最初に、`let`と`var`で共通する動作を見ていきます。 `let`と`var`どちらも、初期値を指定せずに宣言した変数の評価結果は暗黙的に`undefined`になります。 また、`let`と`var`どちらも、変数宣言をした後に値を代入できます。

次のコードでは、それぞれ初期値を持たない変数を**宣言した後**に参照すると、変数の評価結果は`undefined`となっています。

```
let let_x;
var var_x;
// 宣言後にそれぞれの変数を参照すると`undefined`となる
console.log(let_x); // => undefined
console.log(var_x); // => undefined
// 宣言後に値を代入できる
let_x = "letのx";
var_x = "varのx";

```

実行

次に、`let`と`var`で異なる動作を見ていきます。

`let`では、変数を**宣言する前**にその変数を参照すると`ReferenceError`の例外が発生して参照できません。 次のコードでは、変数を宣言する前に変数`x`を参照したため`ReferenceError`となっています。 エラーメッセージから、変数`x`が存在しないからエラーになっているのではなく、実際に宣言した行より前に参照したためエラーとなっているのがわかります。[1](https://jsprimer.net/basic/function-scope/#fn_1)

```
console.log(x); // => ReferenceError: can't access lexical declaration `x' before initialization
let x = "letのx";

```

実行

一方`var`では、変数を**宣言する前**にその変数を参照しても`undefined`となります。 次のコードは、変数を宣言する前に参照しているにもかかわらずエラーにはならず、変数`x`の評価結果は`undefined`となります。

```
// var宣言より前に参照してもエラーにならない
console.log(x); // => undefined
var x = "varのx";

```

実行

このように`var`で宣言された変数が宣言前に参照でき、その値が`undefined`となる特殊な動きをしていることがわかります。

この`var`の振る舞いを理解するために、変数宣言が**宣言**と**代入**の2つの部分から構成されていると考えてみましょう。 `var`による変数宣言は、**宣言**部分が暗黙的にもっとも近い関数またはグローバルスコープの先頭に巻き上げられ、**代入**部分はそのままの位置に残るという特殊な動作をします。

この動作により、変数`x`を参照するコードより前に変数`x`の宣言部分が移動し、変数`x`の評価結果は暗黙的に`undefined`となっています。 つまり、先ほどのコードは実際の実行時には、次のように解釈されて実行されていると考えられます。

```
// 解釈されたコード
// スコープの先頭に宣言部分が巻き上げられる
var x;
console.log(x); // => undefined
// 変数への代入はそのままの位置に残る
x = "varのx";
console.log(x); // => "varのx"

```

実行

さらに、`var`変数の宣言の巻き上げは、ブロックスコープを無視してもっとも近い関数またはグローバルスコープに変数をひもづけます。 そのため、次のようにブロック`{}`で`var`による変数宣言を囲んでも、もっとも近い関数スコープである`fn`関数の直下に**宣言**部分が巻き上げられます （if文やfor文におけるブロックスコープも同様に無視されます）。

```
function fn() {
    // 内側のスコープにあるはずの変数`x`が参照できる
    console.log(x); // => undefined
    {
        var x = "varのx";
    }
    console.log(x); // => "varのx"
}
fn();

```

つまり、先ほどのコードは実際の実行時には、次のように解釈されて実行されていると考えられます。

```
// 解釈されたコード
function fn() {
    // もっとも近い関数スコープの先頭に宣言部分が巻き上げられる
    var x;
    console.log(x); // => undefined
    {
        // 変数への代入はそのままの位置に残る
        x = "varのx";
    }
    console.log(x); // => "varのx"
}
fn();

```

実行

この変数の**宣言**部分がもっとも近い関数またはグローバルスコープの先頭に移動しているように見える動作のことを変数の**巻き上げ**（hoisting）と呼びます。

このように`var`は`let`、`const`とは異なった動作をしています。 `var`は巻き上げによりブロックスコープを無視して、宣言部分を自動的に関数スコープの先頭に移動するという予測しにくい問題を持っています。 この問題のもっとも簡単な回避方法は`var`を使わないことですが、`var`を含んだコードではこの動作に気をつける必要があります。

### **関数宣言と巻き上げ**

`function`キーワードを使った関数宣言も`var`と同様に、もっとも近い関数またはグローバルスコープの先頭に**巻き上げ**られます。 次のコードでは、実際に`hello`関数を宣言した行より前に関数を呼び出せます。

```
// `hello`関数の宣言より前に呼び出せる
hello(); // => "Hello"

function hello(){
    return "Hello";
}

```

実行

これは、関数宣言は**宣言**そのものであるため、`hello`関数そのものがスコープの先頭に巻き上げられます。 つまり先ほどのコードは、次のように解釈されて実行されていると考えられます。

```
// 解釈されたコード
// `hello`関数の宣言が巻き上げられる
function hello(){
    return "Hello";
}

hello(); // => "Hello"

```

`function`キーワードによる関数宣言も巻き上げられます。 しかし、`var`による変数宣言の巻き上げとは異なり、問題となることはほとんどありません。 なぜなら、実際に巻き上げられた関数を呼び出せるためです。

注意点として、`var`で宣言された変数へ関数を代入した場合は`var`のルールで巻き上げられます。 そのため、`var`で変数へ関数を代入する関数式では、`hello`変数が巻き上げにより`undefined`となるため呼び出せません（「[関数と宣言（関数式）](https://jsprimer.net/basic/function-declaration/#function-expression)」を参照）。

```
// `hello`変数は巻き上げられ、暗黙的に`undefined`となる
hello(); // => TypeError: hello is not a function

// `hello`変数へ関数を代入している
var hello = function(){
    return "Hello";
};

```

実行

#### **[コラム] 即時実行関数**

即時実行関数（**IIFE**, *Immediately-Invoked Function Expression*）は、 グローバルスコープの汚染を避けるために生まれたイディオムです。

次のように、無名関数を宣言した直後に呼び出すことで、任意の処理を関数のスコープに閉じて実行できます。 関数スコープを作ることで`foo`変数は無名関数の外側からはアクセスできません。

```
// 無名関数を宣言 + 実行を同時に行っている
(function() {
    // 関数のスコープ内でfoo変数を宣言している
    var foo = "foo";
    console.log(foo); // => "foo"
})();
// foo変数のスコープ外
console.log(typeof foo === "undefined"); // => true

```

実行

関数を**式**として定義して、そのまま呼び出しています。 `function`からはじまってしまうとJavaScriptエンジンが**関数宣言**と解釈してしまうため、無害なカッコなどで囲んで**関数式**として解釈させるのが特徴的な記法です。これは次のように書いた場合と意味は同じですが、無名関数を定義して実行するため短く書くことができ、余計な関数定義がグローバルスコープに残りません。

```
function fn() {
    var foo = "foo";
    console.log(foo); // => "foo"
}
fn();
// foo変数のスコープ外
console.log(typeof foo === "undefined"); // => true

```

実行

ECMAScript 5までは、変数を宣言する方法は`var`しか存在しませんでした。 そのため、即時実行関数は`var`によるグローバルスコープの汚染を防ぐために使われていました。

しかしECMAScript 2015で導入された`let`と`const`により、ブロックスコープに対して変数宣言できるようになりました。 そのため、グローバルスコープの汚染を防ぐための即時実行関数は不要です。 先ほどの即時実行関数は次のように`let`や`const`とブロックスコープで置き換えられます。

```
{
    // ブロックスコープ内でfoo変数を宣言している
    const foo = "foo";
    console.log(foo); // => "foo"
}
// foo変数のスコープ外
console.log(typeof foo === "undefined"); // => true

```

実行

### **クロージャー**

最後にこの章ではクロージャーと呼ばれる関数とスコープに関わる性質について見ていきます。 クロージャーとは「外側のスコープにある変数への参照を保持できる」という関数が持つ性質のことです。

クロージャーは言葉で説明しただけではわかりにくい性質です。 このセクションでは、クロージャーを使ったコードがどのように動くのかを理解することを目標にします。

次の例では`createCounter`関数が、関数内で定義した`increment`関数を返しています。 その返された`increment`関数を`myCounter`変数に代入しています。この`myCounter`変数を実行するたびに1, 2, 3と1ずつ増えた値を返しています。

さらに、もう一度`createCounter`関数を実行して、その返り値を`newCounter`変数に代入します。`newCounter`変数も実行するたびに1ずつ増えていますが、`myCounter`変数とその値を共有しているわけではないことがわかります。

```
// `increment`関数を定義して返す関数
function createCounter() {
    let count = 0;
    // `increment`関数は`count`変数を参照
    function increment() {
        count = count + 1;
        return count;
    }
    return increment;
}
// `myCounter`は`createCounter`が返した関数を参照
const myCounter = createCounter();
myCounter(); // => 1
myCounter(); // => 2
// 新しく`newCounter`を定義する
const newCounter = createCounter();
newCounter(); // => 1
newCounter(); // => 2
// `myCounter`と`newCounter`は別々の状態持っている
myCounter(); // => 3
newCounter(); // => 3

```

実行

このように、まるで関数が状態（ここでは1ずつ増える`count`という値）を持っているように振る舞える仕組みの背景にはクロージャーがあります。 クロージャーは直感的に理解しにくいため、まずはクロージャーを理解するために必要な「静的スコープ」と「メモリ管理の仕組み」について見ていきます。

#### **静的スコープ**

クロージャーを理解するために、今まで意識してこなかったスコープの性質について見ていきます。 JavaScriptのスコープには、どの識別子がどの変数を参照するかが静的に決定されるという性質があります。 つまり、コードを実行する前にどの識別子がどの変数を参照しているかがわかるということです。

次のような例を見てみます。 `printX`関数内で変数`x`を参照していますが、変数`x`はグローバルスコープと関数`run`の中で、それぞれ定義されています。 このとき`printX`関数内の`x`という識別子がどの変数`x`を参照するかは静的に決定されます。

結論から言えば、`printX`関数中にある識別子`x`はグローバルスコープ（＊1）の変数`x`を参照します。 そのため、`printX`関数の実行結果は常に`10`となります。

```
const x = 10; // ＊1

function printX() {
    // この識別子`x`は常に ＊1 の変数`x`を参照する
    console.log(x); // => 10
}

function run() {
    const x = 20; // ＊2
    printX(); // 常に10が出力される
}

run();

```

実行

スコープチェーンの仕組みを思い出すと、この識別子`x`は次のように名前解決されてグローバルスコープの変数`x`を参照することがわかります。

1. `printX`の関数スコープに変数`x`が定義されていない
2. ひとつ外側のスコープ（グローバルスコープ）を確認する
3. ひとつ外側のスコープに`const x = 10;`が定義されているので、識別子`x`はこの変数を参照する

つまり、`printX`関数中に書かれた`x`という識別子は、`run`関数の実行とは関係なく、静的に＊1で定義された変数`x`を参照することが決定されます。 このように、どの識別子がどの変数を参照しているかを静的に決定する性質を**静的スコープ**と呼びます。

この静的スコープの仕組みは`function`キーワードを使った関数宣言、メソッド、Arrow Functionなどすべての関数で共通する性質です。

#### **[コラム] 動的スコープ**

JavaScriptは静的スコープです。 しかし、動的スコープという呼び出し元により識別子がどの変数を参照するかが変わる仕組みを持つ言語もあります。

次のコードは、動的スコープの動きを説明する**疑似的な言語のコード例**です。 識別子`x`が呼び出し元のスコープを参照する仕組みである場合には、次のような結果になります。

```
// 動的スコープの疑似的な言語のコード例（JavaScriptではありません）
// 変数`x`を宣言
var x = 10;

// `printX`という関数を定義
fn printX() {
    // 動的スコープの言語では、識別子`x`は呼び出し元によってどの変数`x`を参照するかが変わる
    // `print`関数でコンソールへログ出力する
    print(x);
}

fn run() {
    // 呼び出し元のスコープで、変数`x`を定義している
    var x = 20;
    printX();
}

printX(); // ここでは 10 が出力される
run(); // ここでは 20 が出力される

```

このように関数呼び出し時に呼び出し元のスコープの変数を参照する仕組みを**動的スコープ**と呼びます。

JavaScriptは変数や関数の参照先は静的スコープで決まるため、上記のような動的スコープではありません。 しかし、JavaScriptでも`this`という特別なキーワードだけは、呼び出し元によって動的に参照先が変わります。 `this`というキーワードについては次の章で解説します。

### **メモリ管理の仕組み**

プログラミング言語は、使わなくなった変数やデータを解放する仕組みを持っています。 なぜなら、変数や関数を定義すると定義されたデータはメモリ上に確保されますが、ハードウェアのメモリは有限だからです。 そのため、メモリからデータがあふれないように、必要なタイミングで不要なデータをメモリから解放する必要があります。

不要なデータをメモリから解放する方法は言語によって異なりますが、JavaScriptでは**ガベージコレクション**が採用されています。 ガベージコレクションとは、どこからも参照されなくなったデータを不要なデータと判断して自動的にメモリ上から解放する仕組みのことです。

JavaScriptにはガベージコレクションがあるため、手動でメモリを解放するコードを書く必要はありません。 しかし、ガベージコレクションといったメモリ管理の仕組みを理解することは、スコープやクロージャーに関係するため大切です。

どのようなタイミングでメモリ上から不要なデータが解放されるのか、具体的な例を見てみましょう。

次の例では、最初に`"before text"`という文字列のデータがメモリ上に確保され、変数`x`はそのメモリ上のデータを参照しています。 その後、`"after text"`という新しい文字列のデータを作り、変数`x`はその新しいデータへ参照先を変えています。

このとき、最初にメモリ上へ確保した`"before text"`という文字列のデータはどこからも参照されなくなっています。 どこからも参照されなくなった時点で不要になったデータと判断されるためガベージコレクションの回収対象となります。 その後、任意のタイミングでガベージコレクションによって回収されてメモリ上から解放されます。[2](https://jsprimer.net/basic/function-scope/#fn_2)

```
let x = "before text";
// 変数`x`に新しいデータを代入する
x = "after text";
// このとき"before text"というデータはどこからも参照されなくなる
// その後、ガベージコレクションによってメモリ上から解放される

```

次にこのガベージコレクションと関数の関係性について考えてみましょう。 よくある誤解として「関数の中で作成したデータは、その関数の実行が終了したら解放される」というのがあります。 関数の中で作成したデータは、その関数の実行が終了した時点で必ずしも解放されるわけではありません。

具体的に、「関数の実行が終了した際に解放される場合」と「関数の実行が終了しても解放されない場合」の例をそれぞれ見ていきます。

まずは、関数の実行が終了した際に解放されるデータの例です。

次のコードでは、`printX`関数の中で変数`x`を定義しています。 この変数`x`は、`printX`関数が実行されるたびに定義され、実行終了後にどこからも参照されなくなります。 どこからも参照されなくなったものは、ガベージコレクションによって回収されてメモリ上から解放されます。

```
function printX() {
    const x = "X";
    console.log(x); // => "X"
}

printX();
// この時点で`"X"`を参照するものはなくなる -> 解放される

```

実行

次に、関数の実行が終了しても解放されないデータの例です。

次のコードでは、`createArray`関数の中で定義された変数`tempArray`は、`createArray`関数の返り値となっています。 この、関数で定義された変数`tempArray`は返り値として、別の変数`array`に代入されています。 つまり、変数`tempArray`が参照している配列オブジェクトは、`createArray`関数の実行終了後も変数`array`から参照され続けています。 ひとつでも参照されているならば、そのデータが自動的に解放されることはありません。

```
function createArray() {
    const tempArray = [1, 2, 3];
    return tempArray;
}
const array = createArray();
console.log(array); // => [1, 2, 3]
// 変数`array`が`[1, 2, 3]`という値を参照している -> 解放されない

```

実行

つまり、関数の実行が終了したことと関数内で定義したデータの解放のタイミングは直接関係ないことがわかります。 そのデータがメモリ上から解放されるかどうかはあくまで、そのデータが参照されているかによって決定されます。

#### **クロージャーがなぜ動くのか**

ここまでで「静的スコープ」と「メモリ管理の仕組み」について説明してきました。

- 静的スコープ: ある変数がどの値を参照するかは静的に決まる
- メモリ管理の仕組み: 参照されなくなったデータはガベージコレクションにより解放される

クロージャーとはこの２つの仕組みを利用して、関数内から特定の変数を参照し続けることで関数が状態を持てる仕組みのことを言います。

最初にクロージャーの例として紹介した`createCounter`関数の例を改めて見てみましょう。

```
const createCounter = () => {
    let count = 0;
    return function increment() {
        // `increment`関数は`createCounter`関数のスコープに定義された`変数`count`を参照している
        count = count + 1;
        return count;
    };
};
// createCounter()の実行結果は、内側で定義されていた`increment`関数
const myCounter = createCounter();
// myCounter関数の実行結果は`count`の評価結果
console.log(myCounter()); // => 1
console.log(myCounter()); // => 2

```

実行

つまり次のような参照の関係が`myCounter`変数と`count`変数の間にはあることがわかります。

- `myCounter`変数は`createCounter`関数の返り値である`increment`関数を参照している
- `myCounter`変数は`increment`関数を経由して`count`変数を参照している
- `myCounter`変数を実行した後も`count`変数への参照は保たれている

> myCounter → increment → count
> 

`count`変数を参照するものがいるため、`count`変数は自動的に解放されません。 そのため`count`変数の値は保持され続け、`myCounter`変数を実行するたびに1ずつ大きくなっていきます。

このように`count`変数が自動解放されずに保持できているのは「`increment`関数内から外側の`createCounter`関数スコープにある`count`変数を参照している」ためです。 このような性質のことを**クロージャー**（関数閉包）と呼びます。クロージャーは「静的スコープ」と「参照され続けている変数のデータが保持される」という2つの性質によって成り立っています。

JavaScriptの関数は静的スコープとメモリ管理という2つの性質を常に持っています。そのため、ある意味ではすべての関数がクロージャーとなりますが、ここでは関数が特定の変数を参照することで関数が状態を持っていることを指します。

先ほどの例では`createCounter`関数を実行するたびに、それぞれ`count`と`increment`関数が定義されます。そのため、`createCounter`関数を実行すると、それぞれ別々の`increment`関数が定義され、別々の`count`変数を参照します。

次のように`createCounter`関数を複数回呼び出してみると、別々の状態を持っていることが確認できます。

```
const createCounter = () => {
    let count = 0;
    return function increment() {
        // 変数`count`を参照し続けている
        count = count + 1;
        return count;
    };
};
// countUpとnewCountUpはそれぞれ別のincrement関数(内側にあるのも別のcount変数)
const countUp = createCounter();
const newCountUp = createCounter();
// 参照している関数(オブジェクト)は別であるため===は一致しない
console.log(countUp === newCountUp);// false
// それぞれの状態も別となる
console.log(countUp()); // => 1
console.log(newCountUp()); // => 1

```

実行

#### **クロージャーの用途**

クロージャーはさまざまな用途に利用されますが、次のような用途で利用されることが多いです。

- 関数に状態を持たせる手段として
- 外から参照できない変数を定義する手段として
- グローバル変数を減らす手段として
- 高階関数の一部分として

これらはクロージャーの特徴でもあるので、同時に使われることがあります。

たとえば次の例では、`privateCount`という変数を関数の中に定義しています。 この`privateCount`変数は、外のグローバルスコープからは直接参照できません。 外から参照する必要がない変数をクロージャーとなる関数に閉じ込めることで、グローバルに定義する変数を減らせています。

```
const createCounter = () => {
    // 外のスコープから`privateCount`を直接参照できない
    let privateCount = 0;
    return () => {
        privateCount++;
        return `${privateCount}回目`;
    };
};
const counter = createCounter();
console.log(counter()); // => "1回目"
console.log(counter()); // => "2回目"

```

実行

また、関数を返す関数のことを高階関数と呼びますが、クロージャーの性質を使うことで次のように`n`より大きいかを判定する高階関数を作れます。 最初から`greaterThan5`という関数を定義すればよいのですが、高階関数を使うことで条件を後から定義できるなどの柔軟性があります。

```
function greaterThan(n) {
    return function(m) {
        return m > n;
    };
}
// 5より大きな値かを判定する関数を作成する
const greaterThan5 = greaterThan(5);
console.log(greaterThan5(4)); // => false
console.log(greaterThan5(5)); // => false
console.log(greaterThan5(6)); // => true

```

実行

クロージャーは、変数が参照する値が静的に決まる静的スコープという性質とデータは参照されていれば保持されるという2つの性質によって成り立っています。

JavaScriptには、関数を短く定義できるArrow Functionや高階関数であるArrayの`forEach`メソッドなどクロージャーを自然と利用しやすい環境があります。 関数を理解する上ではクロージャーを理解することが大切です。

#### **[コラム] 状態を持つ関数オブジェクト**

JavaScriptでは関数はオブジェクトの一種です。オブジェクトであるため直接プロパティに値を代入できます。 そのため、クロージャーを使わなくても、次のように関数にプロパティとして状態を持たせることが可能です。

```
function countUp() {
    // countプロパティを参照して変更する
    countUp.count = countUp.count + 1;
    return countUp.count;
}
// 関数オブジェクトにプロパティとして値を代入する
countUp.count = 0;
// 呼び出すごとにcountが更新される
console.log(countUp()); // => 1
console.log(countUp()); // => 2

```

実行

しかし、この方法は推奨されていません。なぜなら、関数の外から`count`プロパティを変更できるためです。 関数オブジェクトのプロパティは外からも参照でき、そのプロパティ値は変更できます。 関数の中でのみ参照可能な状態を扱いたい場合には、それを強制できるクロージャーが有効です。

```
function countUp() {
    // countプロパティを参照して変更する
    countUp.count = countUp.count + 1;
    return countUp.count;
}
countUp.count = 0;
// 呼び出すごとにcountが更新される
console.log(countUp()); // => 1
// 直接値を変更できてしまう
countUp.count = 10;
console.log(countUp()); // => 11

```

実行

### **まとめ**

この章では関数を中心にスコープについて学びました。

- 関数やブロックはスコープを持つ
- スコープはネストできる
- もっとも外側にはグローバルスコープがある
- スコープチェーンは内側から外側のスコープへと順番に変数が定義されているか探す仕組みのこと
- `var`キーワードでの変数宣言や`function`での関数宣言では巻き上げが発生する
- クロージャーは静的スコープとメモリ管理の仕組みからなる関数が持つ性質

> 1
> 
> 
> [↩](https://jsprimer.net/basic/function-scope/#reffn_1)
> 

> 2
> 
> 
> [↩](https://jsprimer.net/basic/function-scope/#reffn_2)
>

## Stored Procedures — What They Are and Why Modern Apps Moved On

A stored procedure is a named, reusable program stored and executed inside the database engine itself. This page covers what they are, how they work, their syntax across major DBMSs, and why the industry has largely shifted control logic back to the application layer.


---


### What Is a Stored Procedure?


A **stored procedure** is a block of SQL (and procedural logic) that is saved on the database server under a name, and can be invoked by that name from application code, scheduled jobs, or other procedures.


Instead of sending a full SQL statement across the network every time:


```sql
-- Application sends this every time
UPDATE customers SET status = 'active' WHERE id = 123;
INSERT INTO logs (action, target_id) VALUES ('status_update', 123);
COMMIT;
```


You define the logic once on the server and just call it:


```sql
-- Application sends only this
CALL update_customer_status(123);
```


The database engine stores the procedure, compiles its execution plan, and runs it locally — no repeated parsing, no round-trips for each statement.


---


### How They Are Defined


Syntax varies by DBMS, but the structure is consistent: a name, optional parameters, and a `BEGIN … END` body.


#### MySQL / MariaDB


```sql
DELIMITER $$

CREATE PROCEDURE update_customer_status(IN customer_id INT)
BEGIN
  UPDATE customers SET status = 'active' WHERE id = customer_id;
  INSERT INTO logs (action, target_id) VALUES ('status_update', customer_id);
  COMMIT;
END$$

DELIMITER ;
```


`DELIMITER` is changed because the body contains semicolons — without it, the client would misread them as statement terminators.


#### PostgreSQL (pl/pgsql)


```sql
CREATE OR REPLACE PROCEDURE update_customer_status(customer_id INT)
LANGUAGE plpgsql
AS $$
BEGIN
  UPDATE customers SET status = 'active' WHERE id = customer_id;
  INSERT INTO logs (action, target_id) VALUES ('status_update', customer_id);
END;
$$;
```


PostgreSQL uses its own procedural language, `plpgsql`. Functions (`CREATE FUNCTION`) are more commonly used than procedures and support return values directly.


#### SQL Server (T-SQL)


```sql
CREATE PROCEDURE update_customer_status
  @customer_id INT
AS
BEGIN
  UPDATE customers SET status = 'active' WHERE id = @customer_id;
  INSERT INTO logs (action, target_id) VALUES ('status_update', @customer_id);
END;
```


#### Calling a Procedure


```sql
-- MySQL / PostgreSQL
CALL update_customer_status(123);

-- SQL Server
EXEC update_customer_status @customer_id = 123;
```


---


### What Can Live Inside a Procedure


Stored procedures are not just SQL — they support most constructs found in procedural programming languages.


| Construct      | Example                                                |
| -------------- | ------------------------------------------------------ |
| Variables      | `DECLARE total INT; SET total = 0;`                    |
| Conditionals   | `IF … THEN … ELSE … END IF`                            |
| Loops          | `WHILE`, `LOOP`, `FOR` (syntax varies by DBMS)         |
| Error handling | `DECLARE HANDLER` (MySQL), `EXCEPTION` block (plpgsql) |
| Cursors        | Row-by-row iteration over a result set                 |
| Nested calls   | One procedure calling another                          |


---


### Why Stored Procedures Were Adopted


In the client-server era of the 1980s–1990s, stored procedures solved real problems.


**Performance.** The database parses and compiles the procedure once, caching the execution plan. Subsequent calls skip parsing entirely. In high-throughput environments with slow CPUs, this mattered enormously.


**Reduced network traffic.** Instead of sending multiple statements over the wire, only the procedure name and arguments travel. This was significant when network bandwidth was expensive and unreliable.


**Security.** DBAs could revoke direct table access and grant `EXECUTE` rights on specific procedures only. Applications could write and read data only through the defined interfaces — preventing arbitrary `SELECT *` or `DELETE` without a `WHERE`.


**Centralized business logic.** In organizations with multiple client applications (desktop, web, batch jobs), putting logic in the database guaranteed every app behaved identically.


---


### The Modern Shift: Why Application Code Took Control


The dominant architecture in modern software development places business logic in the **application layer**, not the database. This is not an accident — it reflects hard lessons learned at scale.


#### Separation of Concerns


Modern systems are designed around a clear division of responsibility:


| Layer        | Responsibility                            | Where It Lives                               |
| ------------ | ----------------------------------------- | -------------------------------------------- |
| Presentation | User interface, input handling            | Frontend (browser, mobile app)               |
| Application  | Business logic, validation, orchestration | Backend server (Node.js, Python, Java, etc.) |
| Data         | Persistence, integrity, indexing          | Database (PostgreSQL, MySQL, etc.)           |


When logic is embedded in stored procedures, this boundary blurs. The database is now responsible for both _storing_ data and _deciding_ what to do with it — roles that belong to different layers.


#### Testability


Application code can be unit tested in isolation with mocking frameworks, CI pipelines, and fast feedback loops. Stored procedures live inside the database — testing them requires a running database instance, populated test data, and a much heavier setup. This slows down development cycles significantly.


#### Version Control and Deployment


Application code lives in Git. It can be reviewed, branched, diffed, and rolled back with standard tooling. Stored procedures are schema objects — changing them requires migration scripts, and their history is often scattered across `.sql` files or buried in database dumps. In fast-moving teams, this creates a painful operational gap.


#### Scalability of the Application Layer


Application servers are stateless and horizontally scalable — you add more instances behind a load balancer. Databases are stateful and expensive to scale horizontally. Keeping heavy logic in the database concentrates load exactly where scaling is hardest.


#### Language and Ecosystem


Application languages (Python, TypeScript, Java) have mature ecosystems: ORMs, testing libraries, linters, type systems, package managers. SQL procedural extensions (`plpgsql`, T-SQL) are powerful but lack these ecosystems. Writing complex business logic in them means giving up most of the modern developer toolchain.


---


### When Stored Procedures Still Make Sense


Despite the shift, stored procedures remain the right tool in specific scenarios.


**Bulk data operations.** Processing millions of rows inside the database avoids the network round-trip of fetching data to the application, transforming it, and writing it back. ETL pipelines, archiving jobs, and data migrations often run faster as procedures.


**Strict access control.** In regulated environments (finance, healthcare), granting `EXECUTE` on specific procedures — while denying direct table access — provides a verifiable, auditable access boundary that application-layer controls cannot fully replicate.


**Legacy systems.** Many enterprise systems built in the 1990s and 2000s have thousands of stored procedures encoding decades of business logic. Rewriting them carries enormous risk and cost. Maintaining them in place is often the rational choice.


**Database triggers.** Triggers (a related concept) fire automatically on data changes and are the only way to enforce certain cross-table constraints that CHECK constraints cannot express.


---


### Summary


| Dimension       | Stored Procedure                         | Application-Layer Logic                   |
| --------------- | ---------------------------------------- | ----------------------------------------- |
| Where it runs   | Database engine                          | Application server                        |
| Testability     | Requires live DB; slow to test           | Unit-testable with mocks; fast            |
| Version control | Migration scripts; harder to diff        | Git; full history, branching, review      |
| Scalability     | Adds load to the DB (hard to scale)      | Stateless; horizontally scalable          |
| Ecosystem       | Limited (SQL procedural extensions)      | Rich (ORMs, frameworks, type systems)     |
| Best for        | Bulk ops, access control, legacy systems | Business logic, validation, orchestration |


The database should be excellent at one thing: **storing, indexing, and returning data reliably**. Business logic belongs in the layer that can be tested, versioned, and scaled independently. Stored procedures made sense when the database was the only shared runtime — in modern distributed systems, that assumption no longer holds.

### Syllabus Lecture

```shl
psql -U postgres -d pagila
```

## language-processors/index

## language processors


### Analysis of source code

## Analysis of source code

- ソースコードの解析

    コンパイラは、最初にソースコードを解析し、文法的に正しいかどうかをチェックします。


    また、変数や関数の宣言など、プログラムの要素を把握して、後続の処理のために情報を収集します。


### Execution of Language

### LLVM

## LLVM


[LLVMとは - IT用語辞典](https://e-words.jp/w/LLVM.html#:~:text=LLVM（Low%20Level%20Virtual%20Machine,として公開されている%E3%80%82)


詳細は [source-code-analysis.md](https://nguekwang.github.io/ja/blog/source-code-analysis/) を参照。


LLVM


### Machine Language

### Assembler

## Assembler

- summery

    機械語に変換する前のテキスト形式のアセンブリコード        アセンブラは、一般的にはプログラミング言語として分類されます。        アセンブラは、コンピュータが理解できる機械語に変換するために、人間が読みやすいアセンブリ言語と呼ばれるテキスト形式の言語を使用します。アセンブリ言語は、機械語に一対一に対応しており、コンピュータが理解できるバイナリコードに直接変換されます。したがって、アセンブラは、プログラマが直接コンピュータの命令を書くことができる、低水準のプログラミング言語とも言えます。


    [【5分で覚えるIT基礎の基礎】だれでも一度はアセンブラを学んでおこう！　第1回](https://xtech.nikkei.com/it/members/ITPro/ITBASIC/20021218/1/)


array of “mnemonic”ニックネームみたいなのもの。

- mnemonic

    ギリ語由来。記憶術の、という意味


### Machine Language

## Machine Language


数字の羅列。そのCommand達にニックネームつけたのがassembler


Assembler


### Prolog

## Prolog


### Execution of Language

## Execution of Language


[コンパイラ型、インタプリタ型、中間コード型の違い - やさしくて平和な技術ぶろぐ](https://tkjou.hateblo.jp/entry/2016/01/13/022641)

- Compiled? or Interpreted?


    ただし、近年の技術の進歩により、コンパイラとインタプリタの境界は曖昧になってきており、多くのプログラミング言語が両方のアプローチを組み合わせて使用することがあります。_

    - **Compiled Language**


    コンパイラ言語: 事前に一括でコンパイルする言語


    ### **コンパイラ言語の場合**


    AをコンパイルしたBというファイルを作成し、Bを実行することで処理を行います。


    例：Aプログラム > コンパイル > ファイルB > 実行


    2回目以降は、すでにコンパイル済みのファイルBができているため、コンパイルの工程は省いて、ファイルBを実行するだけで処理結果が得られる

    - **コンパイラ型**

    プログラム全体を一括して機械語に変換し、単独のソフトにする。

    - ○○(C言語など)**コンパイラ**

    ○○言語で書かれたプログラムを実行形式のプログラムに変換するソフトウェア


    プログラミング言語によって異なる（Cのコンパイラ、Javaのコンパイラ、Pythonのコンパイラ）


    最適化、解析、デバッグなどの機能が含まれる

    - **デバッガ**

    動作を時々止めながらバグを取り除く(デバッグ)必要がある


    コンパイル時に型チェックを行うため、実行時に型の不一致によるエラーを減らすことができます。

    - **Interpreted Language**


    インタプリタ言語: 実行のたびにコンパイルする


    ### **インタプリタ型言語の場合**


    Aを実行するタイミングで、1行ずつコンパイルを行いながら処理していきます。


    Aプログラム > 1行ずつ翻訳 > 1行ずつ実行


    2回目以降も、毎回Aを実行し、1行ずつ翻訳を行って処理結果を取得していく

    - **インタプリタ型**
    - **インタプリタ**というソフトウェア

    プログラムを読み込み一行ずつ直ちに機械語の命令にして実行してくれる。


    →プログラムの一部であっても実行することが出来る。


    ちなみにインタプリタ型のプログラミング言語は実行や記述を比較的簡単に行うことが出来るので**スクリプト**言語とも呼ばれることが多くある。但しスクリプト言語の定義はややこしいので深入りしない。


    インタプリタとは、プログラミング言語で書かれたソースコードを、一行ずつ解釈しながら実行するプログラムのことを指します。


    ソースコードをコンパイルする必要がなく、ソースコードをそのまま実行できるため、開発者が手軽にプログラムを実行することができます。

    - **中間コード型**


LLVM

- 機械語への変換

    最後に、コンパイラは中間コードを機械語に変換します。この機械語は、コンピュータが直接実行できる形式であり、プログラムが実行されるためのものです。


    これらのステップを経て、コンパイラは元のソースコードを機械語に変換し、プログラムが実行されることが可能になります。


Machine Language 

- 手続き型言語

    関数の適用と変数の変更を制限し、不変性を重視する


    関数は第一級の値として扱われ、高階関数やラムダ式（無名関数）を利用することが一般的です。代表的な関数型言語には、Haskell、Scala、Clojureなどがあります。

- OOP object-oriented programming
    - class

    javaだと、実行用のクラス(main methodがある)設計図クラス(attributeとproposalがある)

- Logic programming

    Prolog

- 宣言型

    SQL

- **JIT**

機械語に一対一に対応するように設計されており、直接コンピュータの命令を記述することができる。


機械語と低水準言語の違いは、主に人間が理解しやすさとプログラミングの容易さにあります。


機械語は、コンピュータが直接理解できるバイナリ形式の命令で書かれた言語です。機械語の命令は、通常、数値またはビットパターンで表されます。


機械語は、直接コンピュータによって実行されるため、非常に高速です。しかし、機械語でプログラミングを行うには、コンピュータのアーキテクチャや命令セットについて深い理解が必要であり、可読性や保守性に欠けるという欠点があります。



### Intermediate Representation 742dbc5dd54d474b86d54584b64eac5a

### CIL (Common Intermediate Language) 64c74575202345c88a72eb63a2387b41

## CIL (Common Intermediate Language)


.NETフレームワークは、CILと呼ばれる中間コードを使用します。


CILは、命令セット、データ型、変数、制御構造、オブジェクト指向の機能などを含む中間表現です。


### LLVM IR (LLVM Intermediate d477b73ee4d94925a64f48dfca9baa75

## LLVM IR (LLVM Intermediate


コンパイラのためのオープンソースのインフラストラクチャで、LLVM IRと呼ばれる中間コードを使用しています。LLVM IRは、機械語と同じように、命令セット、データ型、変数、制御構造などを含む中間表現です。

### Language-specific notes

The language-specific pages that used to be copied into this file live in the language directories:

- Go: [basic-code.md](../go/), [server.md](../go/), [go-dev-docs.md](../go/)
- Java: [java.md](../programming-languages/)
- Python: `[main.md](../../python/main.md)`, [django.md](../python/), [misc-syntax.md](../python/), [virtualenv.md](../python/), [numpy-python.md](../python/)
- Ruby: [main.md](../ruby/), [overview.md](../ruby/), [ctl.md](../ruby/), [ctl-block.md](../ruby/), [ctl-thread.md](../ruby/), [stx-oop.md](../ruby/)

## java

### about Class


public class クラス名


public class クラス名 extends 継承したクラス


class abstract クラス名


class クラス名


### メソッド


クラス内に定義された処理のことです。クラスは、オブジェクトを作成するための設計図のようなものであり、メソッドはその設計図に従ってオブジェクトが実行できる処理を定義します。


例えば、Animalクラスにはeat、move、sleepという3つのメソッドがあります。これらのメソッドは、Animalクラスから作成されたオブジェクトが実行できる処理を定義しています。つまり、Animalクラスのオブジェクトが、eatメソッドを実行することで食べ物を食べたり、moveメソッドを実行することで移動したりすることができます。


したがって、メソッドは単体でオブジェクトではありません。メソッドは、クラスに属しており、そのクラスから作成されたオブジェクトによって実行されます。


##### conditional branch



### Constructor


**インスタンスを作ったタイミングで実行されるメソッドのこと**


[オブジェクト指向](https://wa3.i-3-i.info/word1895.html)は「『モノ』に注目した考え方」です。


「どんな奴で、どう動く」に注目した考え方です。


オブジェクト指向プログラミング言語では「[クラス](https://wa3.i-3-i.info/word1120.html)」「[インスタンス](https://wa3.i-3-i.info/word1118.html)」「[オブジェクト](https://wa3.i-3-i.info/word1119.html)」という用語が頻繁に登場します。


この3つは、とても大事です。


ざっくりとで構わないので、関係性を覚えておいてください。


**クラス：設計図**


**インスタンス：実際に作った物**


**オブジェクト：モノ（クラスとかインスタンスとかをふんわりと表現したもの）**


**【設計図の名前】**


**【実際のものの名前】= new 【設計図の名前】()**


設計図をもとにして実際のものを作ることを「newする」と言ったりします。


U


デフォルトコンストラクタ



### eclipse


javaのエディタ。




### Java


about Class


ChatGPTによるJAVA解説


Field


Constructor


eclipse

### Field

まず、数を数えられることが大切です。Catクラスと Dogクラスについて、以下の数を正確に数えられるでしょうか。

- Catクラス
    - 宣言された staticなフィールド…0個
    - 宣言された staticなメソッド…0個
    - 宣言されたインスタンスフィールド…0個
    - 宣言されたインスタンスメソッド…1個
    - コンストラクタ…1種類(*デフォルトコンストラクタ*が補完されています。詳細についてはすぐ後に述べます)
- Dogクラス
    - 宣言された staticなフィールド…0個
    - 宣言された staticなメソッド…0個
    - 宣言されたインスタンスフィールド…0個
    - 宣言されたインスタンスメソッド…2個
    - コンストラクタ…1種類(*デフォルトコンストラクタ*が補完されています。詳細についてはすぐ後に述べます)

## select-programming-languages

OSS
[https://hnavi.co.jp/knowledge/blog/oss/#title2](https://hnavi.co.jp/knowledge/blog/oss/#title2)
free rental server
[https://www.sungrove.co.jp/free-rental-server/](https://www.sungrove.co.jp/free-rental-server/)

メソッド
ITの分野では、オブジェクト指向プログラミングにおけるオブジェクトに対する手続きのことや、通信プロトコルにおける要求の種類などのことをメソッドということが多い

コンストラクタ

**データ中心アプローチ（DOA）：考える優先順位が「データ」->「処理」**

**プロセス中心アプローチ（POA）：考える優先順位が「処理」->「データ」**

通常、アプリケーション設計とデータベース設計は同時並行で行われます。今回は、きれいなデータベース設計を行うためのデータモデリングについて“王道”と“実際”という観点から解説しました。

ツールの登場が“王道”の手順を変えることはままあります。例えば、昔の会計では仕訳入力->仕訳帳->総勘定元帳->試算表->精算表->決算書という手順が王道で、簿記試験でもこれに沿った問題が出ていました。でも会計システムの登場により、仕訳入力するだけで、必要に応じて各種の帳票がさっと出力できるようになっています。

システムを積極的に活用して業務効率を飛躍的に上げる、現代のエンジニアにとってそんなスキルも重要なのだと思います。

仕様書の書き方
[https://qiita.com/ko1/items/9f5f1a2683ea54f12362](https://qiita.com/ko1/items/9f5f1a2683ea54f12362)

オブジェクト指向 カプセルとメッセージ

スクラッチ開発をする
スクラッチ開発をすることで、POSレジを自作することができます。スクラッチ開発とは、既存のプログラムを使わずにゼロからシステムを作り上げる手法のことです。

厳密にいえば、既存のテンプレートなどを一部流用しつつ、自分でソフトウェアを作り上げることをスクラッチ開発と言い、全く既存のシステムなどを用いずにゼロから作り上げることをフルスクラッチ開発と言います。

スクラッチ開発をすることで、独自性の高いシステムを構築することができ、メーカー製のPOSにはない斬新な仕組みを組み込むことが可能です。また、メーカーに依存しないので、システムの打ち切りなどに遭う心配はありません。

スクラッチ開発の流れは以下の通りです。

1. 要件定義
2. 設計
3. 開発
4. テスト

# general-purpose software(system)

web developmentのback-endとして`rails-like`な言語・プラットフォームがある。

[構造化プログラミング](https://ja.wikipedia.org/wiki/構造化プログラミング)

[関数型プログラミングとは？開発言語の種類、メリット解説！｜itトレンド](https://it-trend.jp/development_tools/article/32-0053)
`Rails-like`

元はクライアントサイドだけど、バックエンドも作れる

|  | Julia | Python |
| --- | --- | --- |
| 実行速度 | 高速 | やや遅い |
| ライブラリの種類 | 限定的 | 非常に豊富 |
| 外部連携 | | ^ |
- 引数の評価のタイミング(非正格関数 or 正格関数)
    
    [正格関数と非正格関数について - ogxwx’s blog](https://ogxwx.hatenablog.com/entry/2019/05/18/183427)
    
- type-driven, data-driven, event-driven
    
    
    [データ駆動型とは？意味・定義 | ITトレンド用語 | ドコモビジネス | NTTコミュニケーションズ](https://www.ntt.com/bizon/glossary/j-t/data-driven.html)
    
- 手続き型言語
- コンパイラ、インタプリタ、JIT、中間
- Functional
- Imperative programming
- Declarative programming

# 結論: 名詞的なものを記述するのがオブジェクト指向、動詞的なものを記述するのが手続型
## 日本人テックブロガーは説明が下手くそすぎる
プログラミングは、実際に手を動かしてみないと分からない要素が多いのは事実だ。とはいえ、「インタプリタ」と「コンパイラ」の用語の説明は、全く難しい話ではない。なのに、日本人テックブロガーは「もっと厳密にはこういう仕組みで動いてて...」という初心者が全く欲していない情報まで付け加えてしまう。簡潔に「インタプリタはこう！」「コンパイラはこう！」と言い切った文献は見つけられなかった。

## ズバリ結論
インタプリタ->翻訳と実行を**同時に**行う。
コンパイラ->翻訳と実行を**分けて**行う。
これだけだ。
#### インタプリタ言語
例えばPythonは、Visual Studio Codeの実行ボタンを押したり、ターミナルで`python3 main.py`と打つだけで実行される。実はこの時、Pythonから機械が理解できる「機械語」への**翻訳**と、**実行**を同時に行ってくれているのだ。
#### コンパイラ言語
例えばJavaは、コードを書き終わってすぐはまだ実行できない。
* まず「機械語」への**翻訳**を行う。`javac Main.java`を実行すると、機械語に翻訳された`Main.class`というファイルが作られる。
* 次に「機械語」に翻訳されたコードを**実行**を行う。`java Main`で、翻訳された`Main.class`が実行される。

## インタプリタ言語とコンパイラ言語で"Hello World!"を表示させてみよう
これを実感してもらうために、インタプリタ言語であるShellと、コンパイラ言語であるC言語で"Hello World!"を表示させてみる。この二つにした理由は、ほとんど環境構築をせずに実行できるからだ。

#### 0 ターミナルを開く
ターミナルの開き方が分からない人は、以下の記事でできるようになっておいてほしい。
https://qiita.com/yunaimatsu/items/ef407e1325e0f537d0a0

#### 1 必要なファイル等を作る
* Bash（インタプリタ言語）用のフォルダを作る。
* そのフォルダの中に`hello_world.sh`というファイルを作る（Windowsは`hello_world.bat`というファイルを作る）。
* C言語（コンパイラ言語）用のフォルダを作る。
* そのフォルダの中に`hello_world.c`というファイルを作る。

これらの作業を一発でするためには、(以下)このコマンドをターミナルにコピペして`Enter`。

(以下)**Mac, Linux**用
```
mkdir bash c && touch bash/hello_world.sh c/hello_world.c
```
(以下)**Windows**用
```
mkdir bash; mkdir c; New-Item -ItemType file -Path bash/hello_world.bat; New-Item -ItemType file -Path c/hello_world.c
```
### 2 インタプリタ言語で"Hello World!"
まず、**翻訳**と**実行**を同時にやってくれるインタプリタ言語で"Hello World!"を表示させよう。
* ①`bash`フォルダの中の、`hello_world.sh`（Windowsの人は`hello_world.bat`）を開く。

  ```text
  ├── bash
  │   └── hello_world.bat
  └── c
      └── hello_world.c
  ```

* (2)Hello World!を表示させるコードをコピペ

(以下)**Mac, Linux**用コード
```

```
(以下)**Windows**用コード
```
@echo off
echo Hello World!
```

### 3 コンパイル言語で"Hello World!"
* `bash`フォルダの中の、`hello_world.c`を開く。

  ```text
  ├── bash
  │   └── hello_world.bat
  └── c
      └── hello_world.c
  ```

* Hello World!を表示させるコードをコピペ
```
#include <stdio.h>

int main() {
    printf("Hello, World!\n");
    return 0;
}
```

## Linuxを使おう、英語のテックブログやGithub CopilotなどのAIでプログラミングを学ぶようにしよう

A conceptual comparison of two foundational paradigms in data modeling, with focus on structure, philosophy, and practical trade-offs.

---

## Overview

| Dimension | Relational Model | Object-Oriented Model |
| --- | --- | --- |
| Origin | E.F. Codd, 1970 | Emerged from OOP languages (1980s–90s) |
| Core unit | Table (relation) | Object (instance of a class) |
| Data representation | Rows and columns | Attributes and methods encapsulated in objects |
| Relationships | Foreign keys, joins | Object references / pointers |
| Schema flexibility | Fixed schema | Flexible; inheritance and polymorphism |
| Query language | SQL | OQL, or language-native APIs |
| Typical systems | PostgreSQL, MySQL, Oracle | db4o, ObjectDB, Versant |

---

## 1 Relational Model

### Core Philosophy

The relational model treats all data as **relations** — two-dimensional tables consisting of rows (tuples) and columns (attributes). Introduced by E.F. Codd in his 1970 paper, it is grounded in **set theory** and **first-order predicate logic**.

### Key Characteristics

- **Atomicity of values**: Each cell holds a single, indivisible value (1NF).
- **Schema-first design**: Structure is defined before data is stored.
- **Declarative querying**: SQL lets you specify *what* you want, not *how* to retrieve it.
- **Referential integrity**: Relationships are enforced via foreign key constraints.
- **Normalization**: Data is decomposed to minimize redundancy (1NF -> BCNF).

### Strengths

- Mature ecosystem with decades of tooling, optimization, and standards.
- Strong consistency guarantees (ACID transactions).
- Excellent for structured, tabular data with well-defined relationships.
- SQL is universally understood and portable across platforms.

### Limitations

- **Object-relational impedance mismatch**: Mapping complex OOP class hierarchies to flat tables is awkward and often requires ORMs (e.g., SQLAlchemy, Hibernate).
- Poor fit for deeply nested or graph-like data.
- Schema changes can be disruptive in production environments.

---

## 2 Object-Oriented Model

### Core Philosophy

The object-oriented data model stores data as **objects** — the same constructs used in object-oriented programming. Each object bundles **state** (attributes) and **behavior** (methods), and objects are organized through **class hierarchies**.

### Key Characteristics

- **Encapsulation**: Data and logic are co-located within an object.
- **Inheritance**: Classes can extend other classes, reusing structure and behavior.
- **Polymorphism**: Different object types can respond to the same interface differently.
- **Object identity**: Each object has a unique identity (OID) independent of its values.
- **Complex types**: Supports nested objects, collections, and user-defined types natively.

### Strengths

- Natural fit for complex domain models (e.g., CAD, multimedia, scientific data).
- No impedance mismatch — objects persist as-is, no translation layer needed.
- Reusability through class hierarchies and composition.
- Better suited for graph-like and recursive structures.

### Limitations

- Ad-hoc querying is less powerful and standardized than SQL.
- Smaller ecosystem; fewer large-scale production deployments.
- Weaker support for cross-object aggregations and analytical queries.
- Schema evolution (versioning objects over time) can be complex.

---

## 3 The Impedance Mismatch Problem

One of the most practically important differences is the **object-relational impedance mismatch** — the friction that arises when an application written in an OOP language (Python, Java, etc.) interacts with a relational database.

| OOP Concept | Relational Equivalent | Mismatch |
| --- | --- | --- |
| Class | Table | Class hierarchies don't map cleanly to flat tables |
| Object instance | Row | A single object may span multiple tables |
| Object reference | Foreign key | References are navigated differently (pointer vs. join) |
| Collection (list, set) | Junction table | Requires extra schema ceremony |
| Inheritance | Table-per-class / single table | All strategies involve trade-offs |

ORMs (Object-Relational Mappers) like **SQLAlchemy**, **Django ORM**, and **Hibernate** exist precisely to bridge this gap — but they introduce their own complexity and performance considerations.

---

## 4 Object-Relational Model (Hybrid)

Modern relational databases have adopted features from the object-oriented world, giving rise to the **object-relational model**:

- **PostgreSQL**: Supports user-defined types, table inheritance, arrays, JSON/JSONB, and composite types.
- **Oracle**: Object types, nested tables, and REFs.

This hybrid approach allows structured querying via SQL while supporting richer, more complex data types — reducing (but not eliminating) the impedance mismatch.

---

## 5 When to Use Which

| Use Case | Recommended Model |
| --- | --- |
| Transactional business data (orders, users, payments) | Relational |
| Analytical / reporting workloads | Relational |
| Complex domain objects with deep hierarchies | Object-Oriented |
| Engineering / CAD / scientific simulation data | Object-Oriented |
| Mixed workloads with rich types | Object-Relational (PostgreSQL) |
| Highly connected data (social graphs, knowledge graphs) | Graph DB (Neo4j) — neither model fits well |

---

## Summary

The relational model excels at **structured, tabular data** with well-defined relationships and benefits from SQL's expressive querying and a mature tooling ecosystem. The object-oriented model is a natural fit when **data complexity mirrors OOP class structures** — reducing the translation layer between application and storage.

In practice, the relational model dominates general-purpose production systems, while object-oriented databases occupy specialized niches. The object-relational hybrid (PostgreSQL being the prime example) represents a pragmatic middle ground increasingly adopted by modern data teams.

---

> **Related pages:** RDB — The Backbone of Data · SQL Data Types — Complete Reference · Database Normalization
> 

Two foundational paradigms for organizing and representing data — each with distinct philosophical roots and practical trade-offs.

---

## What Is a Data Model?

A **data model** defines how data is structured, stored, and manipulated. It determines what kinds of entities can exist, how they relate to one another, and what operations are valid. The relational model and the object-oriented model represent two competing answers to this question.

---

## The Relational Model

Proposed by E.F. Codd in 1970, the relational model organizes all data into **tables** (formally called *relations*). Each table consists of rows (tuples) and columns (attributes). Relationships between entities are expressed through shared keys — not physical pointers.

### Core Principles

- **Data is flat.** Every entity is a row in a table. Complex hierarchies must be decomposed into multiple tables and reconstructed via joins.
- **Identity through values.** Two rows are the same if their key values match. There is no notion of object identity separate from data content.
- **Set-oriented operations.** SQL operates on entire sets of rows at once, not individual records. This makes it declarative — you describe *what* you want, not *how* to get it.
- **Schema is explicit and enforced.** Column types, constraints, and relationships are defined upfront and enforced by the database engine.
- **Normalization.** Data is organized to eliminate redundancy and preserve consistency (see: Database Normalization).

### Strengths

- Mature, well-understood theory (relational algebra, SQL)
- Excellent for structured, tabular data with stable schemas
- Strong consistency guarantees via ACID transactions
- Powerful querying across arbitrary combinations of data

### Weaknesses

- **Object-relational impedance mismatch.** Mapping complex object graphs (inheritance, composition) to flat tables is awkward and requires ORMs.
- Less natural for hierarchical or graph-shaped data
- Schema changes can be expensive in production systems

---

## The Object-Oriented Model

The object-oriented (OO) model emerged from programming languages like Smalltalk and C++ in the 1980s. It represents data as **objects** — self-contained units that encapsulate both state (attributes) and behavior (methods).

### Core Principles

- **Encapsulation.** An object bundles its data and the operations that act on it. External code interacts through a defined interface, not raw data fields.
- **Identity.** Every object has a unique identity (OID — Object Identifier) independent of its attribute values. Two objects can be equal in content yet remain distinct entities.
- **Inheritance.** Objects can inherit structure and behavior from parent classes, enabling reuse and polymorphism.
- **Complex types.** Objects can contain other objects, lists, and nested structures natively — no decomposition required.
- **Persistence as an extension.** In object-oriented databases (OODBs), objects are stored directly without transformation.

### Strengths

- Natural fit for complex, hierarchical, or graph-shaped data
- No impedance mismatch — the database speaks the same language as the application code
- Supports rich, user-defined types
- Easier to model real-world domains with inheritance and polymorphism

### Weaknesses

- Querying is less standardized and often less expressive than SQL
- Weaker theoretical foundations compared to relational algebra
- Limited ecosystem, tooling, and industry adoption relative to RDBMS
- Encapsulation can make ad-hoc analysis harder

---

## Side-by-Side Comparison

| Dimension | Relational Model | Object-Oriented Model |
| --- | --- | --- |
| Fundamental unit | Table (relation) / Row (tuple) | Object (instance of a class) |
| Identity | Value-based (primary key) | Object identity (OID), independent of values |
| Data structure | Flat, normalized tables | Nested, hierarchical, graph-shaped objects |
| Behavior | Separated (logic lives in application or procedures) | Encapsulated within the object (methods) |
| Relationships | Foreign keys + joins | Direct object references / pointers |
| Inheritance | Not natively supported (workarounds required) | Core feature of the model |
| Schema | Explicit, enforced upfront | Defined by class hierarchy; can be more flexible |
| Query language | SQL (declarative, set-based) | OQL or navigational access (object-by-object) |
| Theoretical basis | Relational algebra, set theory | Object-oriented programming theory |
| Typical use cases | Transactional systems, analytics, reporting | CAD/CAM, telecom, scientific data, complex domains |
| Impedance mismatch | Yes — requires ORM to bridge to OOP languages | No — model mirrors application objects directly |

---

## The Impedance Mismatch Problem

One of the most practically significant differences is the **object-relational impedance mismatch** — the friction that arises when using a relational database from an object-oriented application.

Relational databases think in terms of tables and rows. Object-oriented languages think in terms of objects with inheritance, collections, and references. Translating between the two requires a mapping layer (ORM — Object-Relational Mapper), which adds complexity, can produce inefficient queries, and sometimes obscures what the database is actually doing.

The OO model sidesteps this entirely: the persistence layer stores exactly what the application layer creates.

---

## The Object-Relational Compromise

In practice, neither model "won" outright. Most modern relational databases have adopted object-oriented extensions:

- **User-defined types (UDTs)** allow custom composite types within tables
- **Inheritance** is partially supported in systems like PostgreSQL
- **JSON/JSONB columns** allow semi-structured, nested data within a relational schema
- **Arrays and nested records** are available in BigQuery, Snowflake, and others

These hybrid systems are sometimes called **Object-Relational Database Management Systems (ORDBMSs)**.

---

## Summary

The relational model excels at structured, queryable, consistent data with a stable schema — and it dominates enterprise and analytical workloads. The object-oriented model excels at complex, deeply nested domains where the application and database should speak the same language — but has seen limited mainstream adoption outside of niche use cases.

Understanding both models clarifies not just database design, but why ORMs exist, why NoSQL emerged, and how modern hybrid databases try to get the best of both worlds.
.
# serviceability

- Comment_out
    
    `![Untitled](../images/untitled.png)`
    
    
    `![Untitled](../images/untitled-2.png)`
    
    
    
- dead_code
    
    IDEでデッドコード消せ、仕様変わって復活してバグ起こすから
    
- magic number
    
    数字は説明せずに使ってはダメ！
    
    定数として、数字を覆い隠して使え
    
- ありがた迷惑先回り
    
    おせっかいで変に先回りしたら返って害になる。
    
- 型執着
    
    意味の違う複数の値は、別の変数に格納せよ
    
- global_variable
    
    
- コピペ
- マズローのハンマー
    
    新しい技術使ってみたくなる病
    
    プログラミングはあくまで問題解決の一つであり、より保守性高い設計をするべき。そもそもプログラミングしないで良くなる代替案ないか？
    

[【徹底解説】『良いコード/悪いコードで学ぶ設計入門』の要約と活用方法](https://zenn.dev/nameless_sn/articles/point_mino_techbook)

UML book by [Martin Fowler](https://martinfowler.com/)
