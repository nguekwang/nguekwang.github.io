---
title: プログラミング言語
---

## c-cpp/index

## c cpp


### C++チュートリアル

## C++チュートリアル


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


Clangで書かれたコードは、次の2種類のファイルから成る。


`—.c`


`-.h`


GLSL

## 制御構文

- **構造化プログラミング**
    
    順次処理
    
    条件分岐
    
    反復処理
    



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

### プログラミング一般

名詞的概念、動詞的概念

オブジェクト志向

### 条件分岐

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

### 反復処理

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

### 関数（処理）の定義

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

### 関数呼び出し

#### JS

> ⚖️ 関数の定義と呼び出し関数の位置は前後可能

```jsx
function AAA(x, y){
  return x + y;
}

console.log(dispTotal(3, 4));
```

### OOPに関する構文

##### 開発思想

[リスコフの置換原則](https://ja.wikipedia.org/wiki/リスコフの置換原則)

#### 1. クラスの定義

##### JS

```jsx
const class_name = class { }

class clasd_name { }
```

##### ☕

```java
class class_name {}
```

#### オブジェクト = [クラス, インスタンス]

クラス -[構築]→ インスタンス

**オブジェクト型やコンストラクタ関数を持つ組み込みオブジェクト型のインスタンスを生成することができる演算子**です。

##### JS

```jsx
AAA **= new object()**
```

そのインスタンスを変数に代入すると、変数がインスタンスとしての役割を持つようになります。

### クラスの3つの構成要素

#### 0. 名前欄
クラス名

#### 1. 属性欄
メンバ変数

#### 2. 操作欄
メンバメソッド

---

`+`：パブリック
`-`：プライベート
`#`：プロテクテッド

## データ形式

MathJax
[https://www.mathjax.org/](https://www.mathjax.org/)

#### 一般理論と用語
シリアライズ
https://ja.wikipedia.org/wiki/シリアライズ

#### 設定
- JSON
- TOML
- YAML：人間が読みやすい。設定に用いられる

#### マーキング
**Markup:装飾の種類が多く、覚えるまでに時間がかかる**
XML
HTML
LaTeX
Typst: https://typst.app/docs/reference/math/

**Markdown:マークアップの記述を簡略化しているため覚えやすく書きやすい**
.md(mark_down)

## 特徴

- 軽量
- プレーンテキストの書式構文
- 読み書きしやすい
- HTMLなどの形式に変換できる

## 構文

#### 見出し
```md
# Heading 1
## Heading 2
### Heading 3
```
#### **強調（太字と斜体）：**


```md
**Bold text**
*Italic text*
```

#### リスト
```md
- Item 1
- Item 2
  - Subitem A
  - Subitem B
```
## Protocol_Buffers
[Protocol Buffers](https://ja.wikipedia.org/wiki/Protocol_Buffers)

XML文書の作成：XML文書は、テキストエディタまたは専用のXMLエディタを用いて作成できる。要素、属性、テキスト内容を用いてデータを構造化するだけでよい。

XML文書の解析：プログラミングでは、データを扱うためにXML文書を解析する必要がしばしば生じる。主要なプログラミング言語は、XMLを解析するためのライブラリや組み込み機能を備えている。

Pythonでは、組み込みのxmlモジュールや、ElementTree、lxmlなどのライブラリを利用できる。

Javaでは、javax.xml.parsersパッケージがXMLを解析するためのクラスを提供しており、Apache Xercesなどのサードパーティ製ライブラリも利用できる。

XMLデータへのアクセス：XML文書を解析した後は、データ構造を走査・操作するためのプログラミング言語の機能を用いてデータにアクセスできる。例えば、PythonのElementTreeでは、find()やfindall()などのメソッド、.textなどのプロパティを用いて、XML要素とその内容にアクセスできる。

## ファイル拡張子 -情報

- excel
    
    **`.xls` → が進化して2つに分化。**
    
    **`.xlsx`**: **マクロなし(❌)の`x`**
    
    **`.xlsm`: マクロの`m`**
    

- CSV

## LaTeX

コマンドはバックスラッシュからはじまる。日本語設定でバックスラッシュを打つと\になるが、コンパイル(実行)の段階でコンピュータにはバックスラッシュとして認識されるので\のままで良い。

Aの右上にB → A^BAの左上にB → A_B改行は\\塊を表すときは{ }で囲む。

## 分数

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


> LaTeX文書の基本構造
> 
> - **`\documentclass[option1, option2, …, optionN]{document class}`**
>     - option：補助的な指定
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
>     - document class：主要な指定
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
> 1行の改行：半角スペース(和文は内。)
> 
> 2行の改行：段落
> 
> **`\end{document}`**
> 

- 括弧 -TeX
    - スタイル
        
        
    - サイズ
        
        
        | 場所の指定なし | 左 | 中央 | 右 |
        | --- | --- | --- | --- |
        | `\big` | `\bigl` | `\bigm` | `\bigr` |
        | `\Big` | `\Bigl` | `\Bigm` | `\Bigr` |
        | `\bigg` | `\biggl` | `\biggm` | `\biggr` |
        | `\Bigg` | `\Biggl` | `\Biggm` | `\Biggr` |
        - 例

^◯なら◯が上付きに

_◯なら◯が下付きに

- 等号、不等号
    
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
    
    | コマンド | 説明 |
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
Gitにおいて、`git push origin main`というコマンドは2つの主要な部分から成る。
1. **`origin`**：Gitがリモートリポジトリに与える既定の名前であり、通常はクローン元のリポジトリを指す。特定のブランチではなく、リポジトリの場所を指す。
2. **`main`**：プッシュ先のブランチを指し、多くの場合はリポジトリの既定ブランチである。
#### 主要な概念：
- **Origin**はリモートリポジトリの略称である。
- `main`などの**ブランチ名**は、リポジトリ内の特定の開発系列を指す。
#### `origin`を使う場合：
- **リモートリポジトリとやり取りする場合**：`git push origin <branch>`や`git pull origin <branch>`などのコマンドでは、リモートリポジトリを指定する。
- **複数のリモートがある場合**：リポジトリに複数のリモート（例：`origin`と`upstream`）がある場合、`origin`を指定することで、変更をどこへプッシュし、どこからプルするかをGitに伝える。
- **リポジトリをクローンする場合**：リポジトリをクローンすると、`origin`が既定のリモートとして自動的に設定される。
#### `origin`の省略：
次の場合には`origin`を省略できる。
- 既定のリモートリポジトリ（通常は`origin`）にプッシュする場合。
- 現在のブランチをプッシュする場合。特に、上流ブランチを設定済みの場合（`git push --set-upstream origin main`）。
- リモートが1つしかない場合、またはどのリモートを使うべきかをGitが把握している場合。
まとめると、次のとおりである。
- **`origin`**は特定のブランチではなく、リモートリポジトリを指す。
- **ブランチ名**（`main`など）は、リポジトリ内の特定の開発系列を指す。
- 既定のリモートリポジトリとブランチにプッシュする場合、またはローカルブランチに既定の上流ブランチを設定した後は、**`origin`を省略できる**。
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
コミットが集まったデータベースのテーブルがあると想像してください。\
1レコードは1コミットに対応する。\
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

そのとおりである。`git rebase`は多くのことを行うため、混乱を招きやすい。ここでは**3つの主要な分類**に分けて、その機能を体系的に整理する。  
## 🚀 **1. 基本的なリベース（コミットの早送り）**
💡 **コミットを再適用することで、別のブランチの変更を統合するために用いる。**  
👉 *コミット履歴をきれいに保ちたい場合に有用である。*
#### **例：**  
```sh
git rebase main
```
🔹 現在のブランチのすべてのコミットを取り出し、**`main`の先頭に再適用する**。  
🔹 **マージコミットを生じさせない**ため、履歴が**直線的**になる。  
#### **図解：**
```
Before:
main: A -- B -- C
feature:     \ D -- E -- F (HEAD)
After `git rebase main`:
main: A -- B -- C -- D' -- E' -- F' (HEAD)
```
## ✨ **2. 対話的リベース（`-i`）**
💡 **コミット履歴の修正（並べ替え、統合、編集など）に用いる。**  
👉 *プッシュ前に履歴を整理または書き換えたい場合に有用である。*
#### **例：**  
```sh
git rebase -i HEAD~3
```
🔹 直近の**3つのコミット**を対象に対話型エディタを開く。  
🔹 次のような操作でコミットを修正できる。
- `pick` → コミットをそのまま残す。
- `reword` → コミットメッセージを変更する。
- `edit` → コミットの内容を修正する。
- `squash` → コミットを統合する。
- `drop` → コミットを削除する。
## 🔄 **3. リベースによる誤りの修正**
💡 **過去のコミットにおける誤りの修正に用いる。**  
#### **(a) 過去のコミットを編集する**
```sh
git rebase -i HEAD~3
# Change "pick" to "edit" on the commit you want to modify
git commit --amend
git rebase --continue
```
🔹 **古いコミットの誤りを修正する**のに有用である。
#### **(b) コミットを削除する**
```sh
git rebase -i HEAD~3
# Change "pick" to "drop" on the commit you want to remove
```
🔹 当該コミットが履歴から削除される。
#### **(c) コミットをsquashする（統合する）**
```sh
git rebase -i HEAD~3
# Change "pick" to "squash" (or "s") for the commits you want to merge.
```
🔹 複数のコミットが1つに統合される。
## ⚠️ **重要な注意点**
1. **コミットを既にプッシュしている場合**は、リベース後に強制プッシュが必要となる。
```sh
git push --force
```
（⚠️ 注意。この操作は履歴を書き換えるため、共同作業者に問題を引き起こすおそれがある。）
1. **問題が生じた場合**は、次を用いる。
```sh
git rebase --abort  # Cancel the rebase and go back
git rebase --skip   # Skip a commit if there's a conflict
```

### **最終まとめ表**
| コマンド | 目的 |
|---------|---------|
| `git rebase main` | 現在のブランチを`main`の先頭に移動する |
| `git rebase -i HEAD~3` | 直近3つのコミットを対話的に修正する |
| `git rebase -i HEAD~3` + `edit` | 古いコミットを変更する |
| `git rebase -i HEAD~3` + `drop` | コミットを削除する |
| `git rebase -i HEAD~3` + `squash` | コミットを統合する |
| `git rebase --abort` | 誤りが生じた場合にリベースを中止する |
| `git rebase --continue` | コンフリクトの解消後に続行する |
特定の`rebase`の用途に絞った説明が必要か。😃

## Haskellの概要

Haskellは、純粋関数型で、静的型付けを採用し、遅延評価を行う言語であり、作用を暗黙的に生じさせるのではなく、型のレベルへと押し上げる。その他の特徴的な機能はすべてこれら4つの性質から導かれるため、言語全体をこれらの帰結として読み解くことができる。

### 中心的な結論

Haskellのプログラムは、実行される文の列ではなく、評価される1つの大きな式である。コンパイラは、プログラムの実行前に、その式が型として正しいこと、およびすべての副作用がその型において宣言されていることを証明する。以下の4つの柱はこの設計の軸であり、互いに独立している。

| 柱 | 定義 | 主な帰結 |
| --- | --- | --- |
| 純粋性 | 関数の結果は引数のみに依存し、隠れた作用を生じない | 参照透過性、等式推論 |
| 静的型付け | すべての式がコンパイル時に既知の型を持つ | ある種のエラーがまとめて実行前に排除される |
| 型推論 | コンパイラが注釈なしで型を導出する | 型の冗長な記述を伴わない型安全性 |
| 遅延性 | 式はその値が要求されたときにのみ評価される | 無限構造、生産者と消費者の分離 |

-------

### 1. 言語の中核モデル

#### 1.1. 純粋性と参照透過性

純粋関数は、観測可能な作用を一切伴わずに入力を出力へ写像する。同じ入力は常に同じ出力をもたらすため、いかなる式も意味を変えることなくその値に置き換えることができる。この性質が参照透過性であり、等式推論と積極的なコンパイラ最適化を健全なものにしている。

#### 1.2. 文ではなく式

Haskellには文が存在しない。`if`、`case`、`let`は値を生み出す式である。関数本体は単一の式である。制御フローは、変更操作を順序付けることによってではなく、式がどの値に簡約されるかを選択することによって表現される。

#### 1.3. 不変性

束縛を変更する代入は存在しない。名前は値に一度だけ束縛される。構造を「更新」すると、変更されていない部分を古い構造と共有する新しい構造が生成される。

-------

### 2. 型システム

型システムは、Haskellにおいて設計上最も重要な役割を担う部分である。型システムは、データの記述、振る舞いの制約、型そのものの分類という3つの関心事に分かれる。

#### 2.1. 代数的データ型

データは2つの演算を組み合わせることで記述される。

| 演算 | 意味 | 例 |
| --- | --- | --- |
| 直和 | 値は複数の選択肢のうちの1つである | `data Bool = False \| True` |
| 直積 | 値は複数のフィールドをまとめたものである | `data Point = Point Int Int` |

具体的なデータの形はすべて直和と直積から構築される。`Maybe a`（値またはその不在）と`Either a b`（2つの結果のうちの1つ）は典型的な小さな例であり、通常の制御フローにおいてnullと例外の代わりとなる。

#### 2.2. パラメータ多相

型変数により、1つの定義をすべての型に対して機能させることができる。`length :: [a] -> Int`は要素の型を完全に無視する。この関数は`a`を検査できないため、その振る舞いは型によって制約される。この性質はパラメトリシティとして知られている。

#### 2.3. 型クラス（アドホック多相）

型クラスは、ある型がサポートしうる演算の集合に名前を付けたものであり、インスタンスは特定の型に対してそれらの演算を提供する。これが、Haskellが部分型付けを用いずに「オーバーロード」を表現する方法である。

| 概念 | 役割 |
| --- | --- |
| クラス | インターフェースを宣言する。例：`class Eq a where (==) :: a -> a -> Bool` |
| インスタンス | 具体的な型に対してインターフェースを実装する |
| 制約 | `Eq a =>`は、関数が`==`を使用する前提として、`a`がインスタンスであることを要求する |

#### 2.4. カインド

カインドは型の型である。`Int`のような具体的な型はカインド`*`を持つ。`Maybe`のように引数をまだ必要とする型構築子は、カインド`* -> *`を持つ。`Functor`や`Monad`などの型クラスは`* -> *`を抽象化しており、これがHaskellは高カインド多相をサポートするといわれる理由である。

-------

### 3. 評価モデル

#### 3.1. 既定としての遅延評価

引数は関数が呼び出された時点では評価されない。引数は未評価のサンクとして渡され、その値が要求されたときにのみ強制評価される。最も重要な帰結は2つある。

- 無限構造や自己参照的な構造をごく普通に扱える。例えば`nats = [0..]`や`fibs = 0 : 1 : zipWith (+) fibs (tail fibs)`である。
- 生産者と消費者が中間バッファなしで合成され、要求された部分のみが計算される。

#### 3.2. 遅延性の代償

強制評価されていないサンクは蓄積し、想定より長くメモリを保持することがある。これがスペースリークである。正格性注釈（`!`）、`seq`プリミティブ、正格なデータフィールドは、予測可能な性能が求められる箇所で評価を強制するために存在する。したがって、遅延性は固定された規則ではなく、局所的に上書きされるべき既定である。

-------

### 4. 作用とIO

#### 4.1. 問題の所在

純粋性は隠れた作用を禁じるが、実際のプログラムは入力を読み取り、出力を表示し、状態を変更しなければならない。Haskellは純粋性を放棄することなくこの問題を解決する。すなわち、作用を伴うアクションは`IO a`のような型を持つ第一級の値であり、実行されるべき作用を、その実行とは切り離して記述する。`main :: IO ()`は、ランタイムが実行する唯一のアクションである。

#### 4.2. モナドによる逐次化

アクションは値であるため、後のアクションが前のアクションの結果に依存しうる形で、それらを順に合成する手段が必要となる。`Monad`クラスはまさにこのコンビネータを提供する。`do`記法はその糖衣構文である。

```haskell
main :: IO ()
main = do
  name <- getLine          -- run an action, bind its result
  putStrLn ("Hi " ++ name) -- sequence the next action
```

モナドは`IO`に固有のものではない。同じインターフェースによって、省略可能な値（`Maybe`）、複数の結果（`[]`）、状態を伴う計算（`State`）、失敗（`Either`）を逐次化できる。そのため、モナドはIOの仕組みとしてではなく、一般的な抽象として提示される。

-------

### 5. 抽象の階層

Haskellの標準的な抽象は演繹的な階梯を成しており、各クラスはその下位のクラスに1つの能力を付け加える。これらは能力の強さの順に並んでおり、上位のクラスを満たす型はすべて下位のクラスも満たす。

| クラス | 追加される能力 | 中核となる演算 |
| --- | --- | --- |
| Functor | 包まれた値に関数を写像する | `fmap :: (a -> b) -> f a -> f b` |
| Applicative | 包まれた関数を包まれた値に適用する | `(<*>) :: f (a -> b) -> f a -> f b` |
| Monad | 次の段階が前の結果に依存する逐次化 | `(>>=) :: m a -> (a -> m b) -> m b` |

この階梯と並んで、`Semigroup`（結合的な結合演算`<>`）と`Monoid`（それに単位元を加えたもの）がある。これらは値がどのように結合するかを記述し、畳み込みと集約の基盤となる。

-------

### 6. エコシステムとツール

実装、ビルド、配布、エディタの各層はそれぞれ独立しており、各層に主要なツールが存在する。

| 層 | ツール | 役割 |
| --- | --- | --- |
| コンパイラ / ランタイム | GHC | 事実上の標準コンパイラ。ほぼすべてのHaskellはGHC Haskellである |
| ビルド、プロジェクト | Cabal, Stack | 依存関係を解決し、プロジェクトをビルドする。Stackは再現性のために精選されたスナップショットを追加する |
| パッケージレジストリ | Hackage, Stackage | Hackageは公開レジストリであり、Stackageはテスト済みでバージョンが固定された部分集合である |
| エディタ支援 | HLS (Haskell Language Server) | Language Server Protocolを介したホバー時の型表示、診断、リファクタリング |

GHCは、その拡張機能を通じて実質的に言語そのものも定義している。現代のコードは日常的に`{-# LANGUAGE ... #-}`によって拡張を有効にしているため、実際の使用における「Haskell」とは、Haskell Reportに選択されたGHC拡張の集合を加えたものを意味する。

-------

### 7. 位置付けとトレードオフ

#### 7.1. 適した領域

Haskellが最も力を発揮するのは、急な学習曲線に見合うだけ正しさが重要となる領域である。すなわち、コンパイラやインタプリタ、金融をはじめとする豊富な不変条件を持つ領域、並行処理を行うバックエンド、型システムによってドメインを符号化できるツールなどである。標準的な選定基準に照らした評価は次のとおりである。

| 基準 | 評価 |
| --- | --- |
| ミニマリズム | 小さく均一な中核（式、型、クラス）。複雑さは構文ではなくライブラリと拡張にある |
| コードとしてのインフラストラクチャ | 純粋関数と明示的な作用により、ビルドと設定が再現可能かつテスト可能になる |
| 拡張性 | 型クラスと高カインド型により、既存のコードを変更せずに新たな抽象を導入できる |
| 保守性 | GHCは活発かつ長期的に開発されている。型システムにより大規模なリファクタリングも安全に行える |
| データの可搬性 | JSON、CSV、バイナリ形式のための成熟したライブラリがある。固有の囲い込みはない |

#### 7.2. 代償

同じ性質が代償も課す。遅延性により、空間的・時間的な振る舞いは正格な言語よりも予測しにくくなる。モナドに至る抽象の階梯は、現実的な概念上の障壁である。エコシステムは主流の言語よりも小さく、一部の分野ではライブラリが不足している。これらは、実行時のデバッグをコンパイル時の証明と引き換えにすることに伴う、意図的なトレードオフである。

-------

### まとめ

Haskellはトップダウンで理解するのが最もよい。4つの柱（純粋性、静的型付け、型推論、遅延性）が、プログラムを、その作用が型において宣言された型付きの式とするモデルを規定する。型システムは代数的データ型によってデータを、型クラスによって振る舞いを記述する。評価モデルは既定で遅延的であり、必要な箇所で評価が強制される。作用は、Functor / Applicative / Monadの階梯を通じて逐次化される値である。そして、GHCがツール群の要となっている。コンパイル時の正しさがより急な学習曲線に見合う場合に採用するとよい。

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
`<script> export default { data() { return { message: "Hello Vue!" }; }, created() { console.log("コンポーネントが作成されました"); }, mounted() { console.log("DOMにマウントされました"); }, beforeUpdate() { console.log("データが変更される直前です"); }, updated() { console.log("データの変更がDOMに反映されました"); }, beforeUnmount() { console.log("コンポーネントが削除される直前です"); }, unmounted() { console.log("コンポーネントが削除されました"); } }; </script> `
Vue 3 の Composition API でのライフサイクル
Vue 3 の Composition API では、onMounted などの関数を setup() の中で使う。
`<script setup> import { ref, onMounted, onUnmounted } from "vue"; const message = ref("Hello Vue!"); onMounted(() => { console.log("コンポーネントがマウントされました"); }); onUnmounted(() => { console.log("コンポーネントが削除されました"); }); </script> `
まとめ
Vueコンポーネントは、作成 → 描画 → 更新 → 削除 の流れで動作する。
Vue 2 のオプションAPIでは created() や mounted() などのフックを使う。
Vue 3 の Composition API では setup() 内で onMounted() などの関数を使う。
Vue 3 の Composition API を活用すると、ライフサイクル管理がより柔軟に行えます！
## `ctx`とは何か
`ctx`はVue.jsに固有のものではなく、「context」の一般的な略語であり、さまざまなプログラミングの文脈で用いられる。ただし、Vue.js、特に**Vue 3のComposition API**では、コンポーネント内で**setup()**を使う際に`ctx`によく出会う。
#### Vue 3における`ctx`
Vue 3において、`ctx`（「context」の略）は、`setup()`関数内で**Options API**を使用する際の`setup`コンテキストオブジェクトを指す。ただし、Vue 3にはコンポーネントのプロパティにアクセスするためのより良い方法があるため、**Composition API**では通常使用されない。
##### 使用例：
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
#### 他のフレームワークにおける`ctx`
- **React**では、**Context API**を扱う際に、`ctx`が「context」の略語として一般的に用いられる。
- **Node.js**では、Koa.jsなどの一部のライブラリにおいて、リクエスト/レスポンスのコンテキストを指すために用いられる。
- 一般的なプログラミングでは、`ctx`は関数間で受け渡されるあらゆる「コンテキスト」オブジェクトの略記となりうる。
Vue.jsに特化した、より詳しい説明が必要か。
Vue 3における**setupコンテキストオブジェクト**は、**Options API**を使用する際に`setup()`関数の第2引数として渡されるオブジェクトである。これにより、**attrs、slots、emit**などのコンポーネント関連のさまざまなプロパティにアクセスできる。
#### setupコンテキストオブジェクトの構造
`setup(props, ctx)`を使用する場合、`ctx`（コンテキスト）オブジェクトには次のものが含まれる。
1. **`ctx.attrs`** – プロップ以外の属性（例：`class`、`id`、`data-*`属性）を含む。
2. **`ctx.slots`** – コンポーネントのスロットへのアクセスを提供する。
3. **`ctx.emit`** – 親コンポーネントにイベントを発行するための関数。
##### 例：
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
#### **要点**
- **setupコンテキストオブジェクト（`ctx`）**は、**Options API**でのみ利用できる。
- **Composition API**を使用している場合、これらの値には`getCurrentInstance().proxy`を通じてアクセスすべきである。
Vue 3では、`ctx`（コンテキスト）オブジェクトは通常、`attrs`、`slots`、`emit`という**3つの中核的なプロパティ**を含む。ただし、VueのComposition APIの使い方やコンポーネントの文脈によっては、ほかにもアクセスできるものがあるが、それらはあまり使われない。主なプロパティの内訳は次のとおりである。
#### **`ctx`（コンテキスト）の主なプロパティ**：
1. **`ctx.attrs`**  
- コンポーネントに渡された、プロップ以外の属性（例：`class`、`id`、`data-*`属性）を含む。
- `props`として明示的に定義されていないカスタム属性やグローバル属性にアクセスする際に有用である。
1. **`ctx.slots`**  
- コンポーネントのスロット（すなわち、テンプレート内の`<slot></slot>`に渡される内容）へのアクセスを提供する。
- これにより、名前のないスロットや既定のスロットであっても、プログラムからスロットにアクセスできる。
1. **`ctx.emit`**  
- 子コンポーネントから親コンポーネントへカスタムイベントを発行するために用いる関数。
- コンポーネント内でカスタムイベントを発生させるために用いる。
#### **その他に利用できる可能性のあるプロパティ**：
1. **`ctx.root`**  
- コンポーネントの**ルートインスタンス**へのアクセスを提供する。ルートコンポーネントを参照したり、アプリの状態の他の部分とやり取りしたりする必要がある場合に有用でありうる。
1. **`ctx.isCE`**  
- カスタム要素（Web Components）の文脈で利用できる。コンポーネントがカスタム要素として使用されているかどうかを示す。
#### **よく使われる`ctx`プロパティのまとめ**：
- **最もよく使われるもの**：
- `ctx.attrs`
- `ctx.slots`
- `ctx.emit`
- **あまり使われないその他のプロパティ**：
- `ctx.root`
- `ctx.isCE`（Web Components用）
したがって、**ほとんどの場合**、`setup(props, ctx)`を扱う際には主に3つの中核的なプロパティ（`attrs`、`slots`、`emit`）を用い、それ以外のものに出会う頻度は低い。
## `setup()`関数について
**Vue 3**の`setup()`関数は**2つの引数**を持つ。
#### **1. `props`**
- コンポーネントのプロップを含むオブジェクト。
- 既定でリアクティブだが、**深くリアクティブではない**（すなわち、`props.someObject`は、`reactive()`または`toRefs()`で明示的に包まない限りリアクティブではない）。
- 読み取り専用であり、`props`を直接変更しようとするとエラーが発生する。
```vue
<script setup>
defineProps({ message: String })
</script>
```
あるいは、**Options API**では次のとおりである。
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
- 3つのプロパティを持つオブジェクト。
- `attrs`：プロップ以外の属性（例：`class`、`id`、カスタム属性）を含む。
- `slots`：コンポーネントのスロットへのアクセスを提供する。
- `emit`：カスタムイベントを発行するための関数。
- この引数は**省略可能**である。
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
##### **まとめ**
- **最大引数数**：`setup()`は**最大2つ**の引数を取ることができる。
- **シグネチャ**： 
```js
setup(props, context)
```
- **代替手段（`<script setup>`を用いたComposition API）**：`props`には`defineProps()`を用いてアクセスでき、`context`は`defineEmits()`、`useAttrs()`、`useSlots()`に分割できる。
## `setup(_, ctx)`について
Vue 3で`setup(_, ctx)`を用いることは、`context`オブジェクトにはアクセスしつつ、第1引数（`props`）を**無視する**ことを意味する。アンダースコア（`_`）は、その引数を意図的に使用しないことを示す慣例である。
#### **使用例**
コンポーネントで`props`を使う必要はないが、属性やスロットにアクセスしたり、イベントを発行したりしたい場合は、次のように書ける。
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
#### **仕組み**
- 第1引数（`props`）は内部的には渡されるが、**無視される**。
- `ctx`（コンテキスト）オブジェクトには引き続きアクセスでき、次のものを提供する。
- `ctx.attrs` → プロップ以外の属性
- `ctx.slots` → スロットの内容
- `ctx.emit` → イベント発行関数
この方法は次の場合に有用である。
- コンポーネントが`props`を定義しておらず、必要ともしない場合。
- プロップを気にせず、`attrs`、`slots`、`emit()`のみが必要な場合。
⚠️ **代替手段（`<script setup>`）**
`<script setup>`構文を用いる場合は、次のものを直接使用できるため、`ctx`は不要である。
- `attrs`には`useAttrs()`
- `slots`には`useSlots()`
- `emit()`には`defineEmits()`
## `defineComponent`内での`setup()`の使用
`props`引数を無視して`context`オブジェクト（`ctx`）のみを使う特別な理由がない限り、`defineComponent()`とともに`setup(_, ctx)`を使うことは**推奨されない**。その理由は次のとおりである。
#### **なぜ`setup(_, ctx)`を使うのか**
- 第1引数（`props`）は通常、親コンポーネントから渡されたデータを含んでおり、Vueコンポーネントの構造において不可欠な部分である。
- プロップはコンポーネントにデータを渡す主要な手段であるため、（`_`を用いて）`props`を完全に無視すると、他者（あるいは将来の自分）にとってコンポーネントが理解しにくくなるおそれがある。
#### **どのような場合に`setup(_, ctx)`を使うか**
`setup(_, ctx)`は次の場合に使う。
- `props`はまったく必要ないが、`context`オブジェクト（`ctx`）にはアクセスする必要がある場合。
- カスタム属性やスロットを扱う、またはイベントを発行する場合で、かつコンポーネントに`props`がない場合。
#### **`setup(_, ctx)`の使用例**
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
#### **より良い代替手段**
`props`を使わず、コンテキストの機能（`attrs`、`slots`、`emit`など）のみが必要な場合は、**Composition APIの`useAttrs()`や`useSlots()`**といったヘルパーを使うか、Vue 3の**`<script setup>`**構文を使うほうが、多くの場合すっきりする。後者は`defineComponent()`をまったく必要としない。
```vue
<script setup>
import { useAttrs, useSlots, defineEmits } from 'vue';
const emit = defineEmits();
const attrs = useAttrs();
const slots = useSlots();
// Use attrs, slots, and emit as needed
</script>
```
#### **まとめ**
- `props`を無視して`context`のみに注目する強い理由がない限り、**`setup(_, ctx)`は避ける**。
- 典型的な方法は`setup(props, ctx)`を使うことであり、より簡潔で読みやすいコードにするには`<script setup>`を使うのがさらに良い。
- `props`が不要な場合は、`useAttrs()`や`useSlots()`などのヘルパー関数の使用を検討する。
### `ctx`はあらかじめ定義されている
そのとおり、**`ctx`**（**context**の略）はVue 3の`setup()`関数において**あらかじめ定義されている**。Vueコンポーネントで`setup()`関数を定義すると、第2引数として自動的に渡される。
#### **仕組み**：
`setup(props, ctx)`を用いると、Vueが`ctx`オブジェクトを自動的に提供する。これはフレームワークに組み込まれているため、自分で定義したり初期化したりする必要はない。
#### **`ctx`へのアクセス**：
`ctx`が自動的に提供される例を次に示す。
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
#### **`ctx`のプロパティ**：
コンテキストオブジェクト内の**3つの一般的なプロパティ**（またはキー）はあらかじめ定義されている。
- **`ctx.attrs`** – `class`、`id`などのプロップ以外の属性を保持する。
- **`ctx.slots`** – コンポーネントのスロットへのアクセスを提供する。
- **`ctx.emit`** – 親コンポーネントにイベントを発行するための関数。
#### **結論**：
`ctx`を手動で定義する必要はない。Vueがこれを処理し、`setup()`の第2引数として利用可能にするため、`attrs`、`slots`、`emit`関数などにアクセスできる。
ご指摘のとおりである。先ほどの説明は誤りであった。
整理すると、次のとおりである。
- **setupコンテキストオブジェクト（`ctx`）**は、`setup()`関数を使用する際に、**Composition API**で**のみ**利用できる。
- **Options API**には既定で**`setup()`関数が存在せず**、`ctx`オブジェクトも同じようには使われない。
したがって、先の記述を訂正する。**`ctx`はOptions APIではなく、Composition APIの`setup()`関数の一部である**。
#### 主な違い：
- **Composition API**：`setup()`関数を定義し、`ctx`オブジェクト（`attrs`、`slots`、`emit`などを含む）にアクセスできる。
- **Options API**：既定では`setup()`を使わないため、`ctx`オブジェクトは同じようには利用できない。
辛抱強くお付き合いいただき、またご指摘いただいたことに感謝する。さらに説明が必要であれば知らせてほしい。
## `setup()`はVue.js 3の機能である
`setup()`関数はVue 3の**Composition API**の一部である。**Options API**では使用**されない**。
#### **Composition APIと`setup()`**
- `setup()`はVue 3のComposition APIの**主要な機能**である。リアクティブなデータ、ライフサイクルフック、その他のComposition APIの機能を活用し、開発者がより柔軟かつモジュール化された方法でコンポーネントを書けるように設計されている。
- `setup()`関数は**コンポーネントが作成される前に**実行され、リアクティブな状態、算出プロパティ、ウォッチャ、その他のロジックをより関数的なスタイルで定義する場所である。
#### **`setup()`の使用例（Composition API）**：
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
#### **Options API（`setup()`なし）**
**Options API**では、`setup()`を必要とせず、`data`、`methods`、`computed`、`props`などのオプションやライフサイクルフックを用いてコンポーネントを定義する。
#### **Options APIの使用例（`setup()`なし）**：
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
#### **まとめ**：
- `setup()`は**Composition API**の一部である。
- **Options API**は`setup()`を使わず、代わりに`data`、`methods`、`computed`などのオプションに依拠する。
- Vue 3ではどちらのAPIも使用できるが、`setup()`はComposition API専用である。
ご指摘のとおりである。先ほどの説明は誤りであった。
整理すると、次のとおりである。
- **setupコンテキストオブジェクト（`ctx`）**は、`setup()`関数を使用する際に、**Composition API**で**のみ**利用できる。
- **Options API**には既定で**`setup()`関数が存在せず**、`ctx`オブジェクトも同じようには使われない。
したがって、先の記述を訂正する。**`ctx`はOptions APIではなく、Composition APIの`setup()`関数の一部である**。
#### 主な違い：
- **Composition API**：`setup()`関数を定義し、`ctx`オブジェクト（`attrs`、`slots`、`emit`などを含む）にアクセスできる。
- **Options API**：既定では`setup()`を使わないため、`ctx`オブジェクトは同じようには利用できない。
辛抱強くお付き合いいただき、またご指摘いただいたことに感謝する。さらに説明が必要であれば知らせてほしい。
Vue 3において、`setup()`メソッドと`ctx`（コンテキスト）オブジェクトは、Options APIではなく**Composition API**の一部である。
#### 1. **`setup()`メソッド：**
- `setup()`メソッドはComposition APIの一部であり、コンポーネントが作成される前にそのロジックを定義するために用いられる。コンポーネントのインスタンスが作成される**前に**呼び出され、リアクティブな状態、算出プロパティ、ウォッチャ、メソッドなどを定義するために用いられる。
- コンポーネント定義の**内部**で定義される。通常はコンポーネントのsetup関数で用いられ、そこでコンポーネントのテンプレートで使われるリアクティブなプロパティやメソッドを返す。

例：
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
#### 2. **`ctx`（コンテキスト）オブジェクト：**
- `ctx`オブジェクト（「context」の略）は、`setup()`関数の第2引数として渡される。これにより、`attrs`、`slots`、`emit`など、通常コンポーネントインスタンス上で利用できるプロパティにアクセスできる。Vue 3において、コンテキストオブジェクトは、（Options APIで用いられる）`this`を直接参照することなく、イベントや渡されたプロップなどにアクセスするための手段である。
- `ctx`オブジェクトは、イベントの発行、スロットへのアクセス、コンポーネント属性の読み取りなどの作業に使用できる。
`setup()`内での`ctx`の使用例：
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
#### 要点：
- `setup()`は**Composition APIの一部**であり、ロジックを関数内に整理することができる。
- `ctx`は`setup()`に渡される**コンテキストオブジェクト**であり、`emit`、`attrs`、`slots`などのコンポーネントインスタンスのプロパティへのアクセスを提供する。

これらは従来の**Vue Options API**（メソッド、データ、算出プロパティなどをコンポーネントのオプションとして定義するもの）には含まれない。Composition APIは、関連するロジックを1つの関数にまとめられるようにすることで、より高い柔軟性と整理された構成を提供し、`setup()`はその入口である。
そのとおり、`setup()`メソッドと`ctx`オブジェクトは**Vue 3 Composition API**の一部であり、**Vue 3のコアパッケージ**で定義されている。
Vue 3を使用する場合、これらのAPIはVueのランタイムパッケージから提供される。具体的には次のとおりである。
1. **Vue Composition API**はメインのVueパッケージに含まれている。
- `setup()`、`ref()`、`reactive()`、`computed()`、`ctx`などの機能を含むVueのコアランタイムは、Vue 3プロジェクトのセットアップ時にインストールするメインの`vue`パッケージに同梱されている。このパッケージは通常、npm/yarnを通じてインストールされる。
1. **Vueパッケージ：**
- `setup()`メソッドと`ctx`オブジェクトは、Vueをインポートして使用すれば利用できる。Vue 3を使用する場合、Composition APIはVueの標準インストールに含まれている（Composition API専用の別バンドルは存在しない）。
- 現代的なビルドシステム（Vite、Vue CLI、webpackなど）とともにVue 3を使用している場合、これらの機能はVueをインポートした時点で既定で含まれる。
#### Vue 3のインポート例：
```bash
npm install vue@next
```
次に、Vueコンポーネント内で次のように書く。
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
この例では、Vueのコアランタイムが`ref()`、`reactive()`、`setup()`、`ctx`オブジェクトへのアクセスを提供している。
#### 内部のバンドル構造：
- Composition APIはVueの**ランタイムコア**内に実装されている。`setup()`関数と`ctx`は、Vueコンポーネントのライフサイクルシステムの一部としてこのランタイムに組み込まれている。このコードは`vue`パッケージに同梱されており、アプリケーションに直接インポートして使う。
#### Composition API用の別バンドルは必要か
必要ない。Vue 3を使用する場合、Composition APIは自動的に`vue`パッケージに同梱されている。別途インストールしたり、特別な設定を行ったりする必要はない。
Vue.jsにおいて`$router`が`ctx.root`の一部であるのは、それがVue RouterとVueアプリケーションとの統合の中核的な部分だからである。以下に詳しく説明する。
1. **`$router`とVue Router**：
- `$router`はVue Routerのインスタンスであり、Vue.jsアプリケーション内のナビゲーションとURLの処理を管理する役割を担う。
- 異なるルート間を移動するためのさまざまなメソッド（`push()`、`replace()`、`go()`など）や、ルートパラメータへのアクセスなどを提供する。
1. **`ctx.root`**：
- Vue.jsにおいて、`ctx`は、`setup()`のようなさまざまなライフサイクルフックで受け渡されるコンテキストオブジェクトを指す。
- `ctx.root`はVueアプリのルートインスタンスを指し、`$router`を含むさまざまなグローバルプロパティ（Vuexを使用している場合は`$store`などのその他のグローバルプロパティも）を保持する。
- これにより、アプリケーション全体から`$router`にアクセスでき、ルーターとやり取りする必要のあるあらゆるコンポーネントや関数で利用可能となる。
1. **なぜ`ctx.root`にあるのか**：
- `createApp()`を用いてVueアプリを作成すると、Vueのリアクティブシステムは、ルートコンポーネントと、アプリ全体で利用可能であるべきすべてのグローバル設定（`$router`、`$store`など）をセットアップする。
- `$router`をルートコンテキスト（`ctx.root`）に結び付けることで、Vueは、プロップとして明示的に受け渡すことなく、あらゆるコンポーネントがルーターインスタンスにアクセスできるようにしている。
- これにより、`setup()`関数内やライフサイクルフック内を含め、コンポーネント全体で`$router`をグローバルに使うことが簡単になる。
このように、`$router`が`ctx.root`の一部であることにより、すべてのコンポーネントで明示的に受け渡したりインポートしたりすることなく、Vueアプリ全体でルーティング機能を利用できる。これは、ルーティングやストアなどにグローバルにアクセスできるという、Vueのグローバルな状態管理の方針の一部である。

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

## 処理（=関数、ブール関数）

**関数**

**誰が定義するか**

- 組み込み関数
    
    はじめから入っている関数
    
- 標準ライブラリ関数
    
    ライブラリ（プログラムの集合であるモジュールのパッケージ）
    
- ユーザー定義関数
    
    ユーザが自分で定義する関数
    

**どのように渡されるか**

- **pass_by_value: 元の変数をコピーして渡す**
    
    →変数のコピーが沢山生まれるので、それぞれが独立して違う値になってしまう。
    
- **pass_by_reference: 元の変数の置いてある場所を書いた紙を渡す**
    
    →変数が一元化。Visual_Studio_Codeなどのエディタではあるところで変更されたら、pass_by_valueの言語ではポインタ(メモリにおけるadressを格納できる)を使って擬似的にpass_by_referenceを実現している。
    

グローバル変数

関数の外で定義する変数

ローカル変数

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
    

> 💡 関数の{ }の間で定義した変数は{ }の間だけでしか使えない、ということ。{ }の外で使ったら`ReferenceError`が出る。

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
3. 一番外側のスコープにも変数`xyz`は定義されていない => `ReferenceError`が発生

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

次のコードでは、`doHeavyTask`関数の実行時間を計測しようとしています。 `Date.now`メソッドは現在の時刻をミリ秒にして返す関数です。 `Date.now`メソッドを使った**実行後の時刻**から**実行前の時刻**を引くことで、間に行われた処理の実行時間が得られます。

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

まず最初に、`let`と`var`で共通する動作を見ていきます。 `let`と`var`どちらも、初期値を指定せずに宣言した変数の評価結果は暗黙的に`undefined`になります。 また、`let`と`var`どちらも、変数宣言をした後に値を代入できます。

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

この`var`の振る舞いを理解するために、変数宣言が**宣言**と**代入**の2つの部分から構成されていると考えてみましょう。 `var`による変数宣言は、**宣言**部分が暗黙的にもっとも近い関数またはグローバルスコープの先頭に巻き上げられ、**代入**部分はそのままの位置に残るという特殊な動作をします。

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

このように`var`は`let`、`const`とは異なった動作をしています。 `var`は巻き上げによりブロックスコープを無視して、宣言部分を自動的に関数スコープの先頭に移動するという予測しにくい問題を持っています。 この問題のもっとも簡単な回避方法は`var`を使わないことですが、`var`を含んだコードではこの動作に気をつける必要があります。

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

注意点として、`var`で宣言された変数へ関数を代入した場合は`var`のルールで巻き上げられます。 そのため、`var`で変数へ関数を代入する関数式では、`hello`変数が巻き上げにより`undefined`となるため呼び出せません（「[関数と宣言（関数式）](https://jsprimer.net/basic/function-declaration/#function-expression)」を参照）。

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

即時実行関数（**IIFE**, *Immediately-Invoked Function Expression*）は、 グローバルスコープの汚染を避けるために生まれたイディオムです。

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

関数を**式**として定義して、そのまま呼び出しています。 `function`からはじまってしまうとJavaScriptエンジンが**関数宣言**と解釈してしまうため、無害なカッコなどで囲んで**関数式**として解釈させるのが特徴的な記法です。これは次のように書いた場合と意味は同じですが、無名関数を定義して実行するため短く書くことができ、余計な関数定義がグローバルスコープに残りません。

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

次のような例を見てみます。 `printX`関数内で変数`x`を参照していますが、変数`x`はグローバルスコープと関数`run`の中で、それぞれ定義されています。 このとき`printX`関数内の`x`という識別子がどの変数`x`を参照するかは静的に決定されます。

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

JavaScriptは変数や関数の参照先は静的スコープで決まるため、上記のような動的スコープではありません。 しかし、JavaScriptでも`this`という特別なキーワードだけは、呼び出し元によって動的に参照先が変わります。 `this`というキーワードについては次の章で解説します。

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

> myCounter → increment → count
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

## ストアドプロシージャ――その概要と、現代のアプリケーションが離れていった理由

ストアドプロシージャとは、データベースエンジン自体の内部に格納され実行される、名前付きの再利用可能なプログラムである。本ページでは、ストアドプロシージャとは何か、どのように動作するか、主要なDBMSにおける構文、そして業界が制御ロジックをアプリケーション層へと大きく戻した理由を扱う。


---


### ストアドプロシージャとは何か


**ストアドプロシージャ**とは、名前を付けてデータベースサーバ上に保存されたSQL（および手続き的ロジック）のブロックであり、アプリケーションコード、スケジュールされたジョブ、他のプロシージャからその名前で呼び出すことができる。


毎回SQL文全体をネットワーク越しに送信するのではなく、


```sql
-- Application sends this every time
UPDATE customers SET status = 'active' WHERE id = 123;
INSERT INTO logs (action, target_id) VALUES ('status_update', 123);
COMMIT;
```


ロジックをサーバ上で一度だけ定義し、それを呼び出すだけにする。


```sql
-- Application sends only this
CALL update_customer_status(123);
```


データベースエンジンはプロシージャを格納し、その実行計画をコンパイルして、ローカルで実行する。構文解析が繰り返されることも、文ごとに往復通信が発生することもない。


---


### 定義の方法


構文はDBMSによって異なるが、構造は共通している。すなわち、名前、省略可能な引数、`BEGIN … END`の本体である。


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


本体にセミコロンが含まれるため、`DELIMITER`を変更している。変更しなければ、クライアントがセミコロンを文の終端と誤って解釈してしまう。


#### PostgreSQL（pl/pgsql）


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


PostgreSQLは独自の手続き型言語である`plpgsql`を用いる。プロシージャよりも関数（`CREATE FUNCTION`）のほうが一般的に使われており、関数は戻り値を直接サポートする。


#### SQL Server（T-SQL）


```sql
CREATE PROCEDURE update_customer_status
  @customer_id INT
AS
BEGIN
  UPDATE customers SET status = 'active' WHERE id = @customer_id;
  INSERT INTO logs (action, target_id) VALUES ('status_update', @customer_id);
END;
```


#### プロシージャの呼び出し


```sql
-- MySQL / PostgreSQL
CALL update_customer_status(123);

-- SQL Server
EXEC update_customer_status @customer_id = 123;
```


---


### プロシージャ内に記述できるもの


ストアドプロシージャは単なるSQLではなく、手続き型プログラミング言語に見られる構成要素の大半をサポートしている。


| 構成要素 | 例 |
| -------------- | ------------------------------------------------------ |
| 変数 | `DECLARE total INT; SET total = 0;` |
| 条件分岐 | `IF … THEN … ELSE … END IF` |
| ループ | `WHILE`、`LOOP`、`FOR`（構文はDBMSによって異なる） |
| エラー処理 | `DECLARE HANDLER`（MySQL）、`EXCEPTION`ブロック（plpgsql） |
| カーソル | 結果セットに対する行単位の反復 |
| 入れ子の呼び出し | あるプロシージャから別のプロシージャを呼び出す |


---


### ストアドプロシージャが採用された理由


1980年代から1990年代のクライアントサーバ時代において、ストアドプロシージャは現実の問題を解決していた。


**性能。**データベースはプロシージャを一度だけ構文解析・コンパイルし、実行計画をキャッシュする。以降の呼び出しでは構文解析が完全に省略される。CPUが低速で高いスループットが求められる環境では、これは極めて重要であった。


**ネットワーク通信量の削減。**複数の文を送信する代わりに、プロシージャ名と引数だけが送られる。ネットワーク帯域が高価で信頼性に乏しかった時代には、これは大きな意味を持っていた。


**セキュリティ。**DBAは、テーブルへの直接アクセス権を取り消し、特定のプロシージャに対する`EXECUTE`権限のみを付与することができた。アプリケーションは定義されたインターフェースを通じてのみデータを読み書きできるため、任意の`SELECT *`や`WHERE`のない`DELETE`を防ぐことができた。


**ビジネスロジックの一元化。**複数のクライアントアプリケーション（デスクトップ、Web、バッチジョブ）を持つ組織では、ロジックをデータベースに置くことで、すべてのアプリケーションが同一の振る舞いをすることが保証された。


---


### 現代の転換：アプリケーションコードが主導権を握った理由


現代のソフトウェア開発において主流のアーキテクチャは、ビジネスロジックをデータベースではなく**アプリケーション層**に置く。これは偶然ではなく、大規模な運用で得られた苦い教訓を反映したものである。


#### 関心の分離


現代のシステムは、責務の明確な分担を軸に設計されている。


| 層 | 責務 | 配置場所 |
| ------------ | ----------------------------------------- | -------------------------------------------- |
| プレゼンテーション | ユーザーインターフェース、入力処理 | フロントエンド（ブラウザ、モバイルアプリ） |
| アプリケーション | ビジネスロジック、検証、オーケストレーション | バックエンドサーバ（Node.js、Python、Javaなど） |
| データ | 永続化、整合性、インデックス作成 | データベース（PostgreSQL、MySQLなど） |


ロジックがストアドプロシージャに埋め込まれると、この境界が曖昧になる。データベースは、データの「_格納_」と、それをどう扱うかの「_決定_」の両方を担うことになるが、これらは本来異なる層に属する役割である。


#### テスト容易性


アプリケーションコードは、モックフレームワーク、CIパイプライン、迅速なフィードバックループを用いて、単独で単体テストを行うことができる。ストアドプロシージャはデータベース内部に存在するため、テストには稼働中のデータベースインスタンス、投入済みのテストデータ、そしてはるかに大掛かりな準備が必要となる。これにより開発サイクルは大幅に遅くなる。


#### バージョン管理とデプロイ


アプリケーションコードはGitで管理される。標準的なツールでレビュー、ブランチ作成、差分比較、ロールバックが可能である。ストアドプロシージャはスキーマオブジェクトであるため、変更にはマイグレーションスクリプトが必要であり、その履歴は`.sql`ファイルに散在していたり、データベースダンプに埋もれていたりすることが多い。開発の速いチームでは、これが運用上の深刻な断絶を生む。


#### アプリケーション層のスケーラビリティ


アプリケーションサーバはステートレスで水平スケールが可能であり、ロードバランサの背後にインスタンスを追加すればよい。データベースはステートフルであり、水平スケールには多大なコストがかかる。重いロジックをデータベースに置くと、スケールが最も困難な箇所に負荷が集中することになる。


#### 言語とエコシステム


アプリケーション言語（Python、TypeScript、Java）には、ORM、テストライブラリ、リンタ、型システム、パッケージマネージャといった成熟したエコシステムがある。SQLの手続き型拡張（`plpgsql`、T-SQL）は強力であるが、こうしたエコシステムを欠いている。それらで複雑なビジネスロジックを書くことは、現代的な開発者向けツールチェーンの大半を手放すことを意味する。


---


### ストアドプロシージャが今なお有効な場面


こうした転換にもかかわらず、特定の場面ではストアドプロシージャが依然として適切な手段である。


**大量データ操作。**数百万行をデータベース内部で処理すれば、データをアプリケーションに取得し、変換し、書き戻すというネットワークの往復を回避できる。ETLパイプライン、アーカイブジョブ、データ移行は、プロシージャとして実行したほうが高速であることが多い。


**厳格なアクセス制御。**規制の厳しい環境（金融、医療）では、テーブルへの直接アクセスを拒否しつつ特定のプロシージャに`EXECUTE`を付与することで、アプリケーション層の制御では完全には再現できない、検証可能かつ監査可能なアクセス境界が得られる。


**レガシーシステム。**1990年代から2000年代に構築された多くの企業システムは、数十年分のビジネスロジックを記述した数千ものストアドプロシージャを抱えている。それらを書き直すことには莫大なリスクとコストが伴う。現状のまま保守することが合理的な選択であることも多い。


**データベーストリガ。**トリガ（関連する概念）はデータの変更時に自動的に起動し、CHECK制約では表現できない、ある種のテーブル横断的な制約を強制する唯一の手段である。


---


### まとめ


| 観点 | ストアドプロシージャ | アプリケーション層のロジック |
| --------------- | ---------------------------------------- | ----------------------------------------- |
| 実行場所 | データベースエンジン | アプリケーションサーバ |
| テスト容易性 | 稼働中のDBが必要。テストが遅い | モックを用いて単体テスト可能。高速 |
| バージョン管理 | マイグレーションスクリプト。差分比較が困難 | Git。完全な履歴、ブランチ、レビュー |
| スケーラビリティ | DBに負荷をかける（スケールが困難） | ステートレス。水平スケールが可能 |
| エコシステム | 限定的（SQLの手続き型拡張） | 豊富（ORM、フレームワーク、型システム） |
| 最適な用途 | 大量操作、アクセス制御、レガシーシステム | ビジネスロジック、検証、オーケストレーション |


データベースは、ただ1つのこと、すなわち**データを確実に格納し、索引付けし、返すこと**に秀でているべきである。ビジネスロジックは、独立してテスト、バージョン管理、スケールが可能な層に属する。ストアドプロシージャは、データベースが唯一の共有ランタイムであった時代には理にかなっていたが、現代の分散システムではその前提はもはや成り立たない。

### シラバスの講義

```shl
psql -U postgres -d pagila
```

## language-processors/index

## 言語処理系


### ソースコードの解析

## ソースコードの解析

- ソースコードの解析

    コンパイラは、最初にソースコードを解析し、文法的に正しいかどうかをチェックします。


    また、変数や関数の宣言など、プログラムの要素を把握して、後続の処理のために情報を収集します。


### 言語の実行

### LLVM

## LLVM


[LLVMとは - IT用語辞典](https://e-words.jp/w/LLVM.html#:~:text=LLVM（Low%20Level%20Virtual%20Machine,として公開されている%E3%80%82)


詳細は [source-code-analysis.md](https://nguekwang.github.io/ja/blog/source-code-analysis/) を参照。


LLVM


### 機械語

### アセンブラ

## アセンブラ

- 概要

    機械語に変換する前のテキスト形式のアセンブリコード        アセンブラは、一般的にはプログラミング言語として分類されます。        アセンブラは、コンピュータが理解できる機械語に変換するために、人間が読みやすいアセンブリ言語と呼ばれるテキスト形式の言語を使用します。アセンブリ言語は、機械語に一対一に対応しており、コンピュータが理解できるバイナリコードに直接変換されます。したがって、アセンブラは、プログラマが直接コンピュータの命令を書くことができる、低水準のプログラミング言語とも言えます。


    [【5分で覚えるIT基礎の基礎】だれでも一度はアセンブラを学んでおこう！　第1回](https://xtech.nikkei.com/it/members/ITPro/ITBASIC/20021218/1/)


「mnemonic」の配列。ニックネームみたいなのもの。

- ニーモニック

    ギリ語由来。記憶術の、という意味


### 機械語

## 機械語


数字の羅列。そのCommand達にニックネームつけたのがassembler


アセンブラ


### Prolog

## Prolog


### 言語の実行

## 言語の実行


[コンパイラ型、インタプリタ型、中間コード型の違い - やさしくて平和な技術ぶろぐ](https://tkjou.hateblo.jp/entry/2016/01/13/022641)

- コンパイル型か、インタプリタ型か


    ただし、近年の技術の進歩により、コンパイラとインタプリタの境界は曖昧になってきており、多くのプログラミング言語が両方のアプローチを組み合わせて使用することがあります。_

    - **コンパイラ言語**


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

    - **インタプリタ言語**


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


機械語 

- 手続き型言語

    関数の適用と変数の変更を制限し、不変性を重視する


    関数は第一級の値として扱われ、高階関数やラムダ式（無名関数）を利用することが一般的です。代表的な関数型言語には、Haskell、Scala、Clojureなどがあります。

- OOP（オブジェクト指向プログラミング）
    - クラス

    javaだと、実行用のクラス(main methodがある)設計図クラス(attributeとproposalがある)

- 論理プログラミング

    Prolog

- 宣言型

    SQL

- **JIT**

機械語に一対一に対応するように設計されており、直接コンピュータの命令を記述することができる。


機械語と低水準言語の違いは、主に人間が理解しやすさとプログラミングの容易さにあります。


機械語は、コンピュータが直接理解できるバイナリ形式の命令で書かれた言語です。機械語の命令は、通常、数値またはビットパターンで表されます。


機械語は、直接コンピュータによって実行されるため、非常に高速です。しかし、機械語でプログラミングを行うには、コンピュータのアーキテクチャや命令セットについて深い理解が必要であり、可読性や保守性に欠けるという欠点があります。



### 中間表現 742dbc5dd54d474b86d54584b64eac5a

### CIL（Common Intermediate Language） 64c74575202345c88a72eb63a2387b41

## CIL（Common Intermediate Language）


.NETフレームワークは、CILと呼ばれる中間コードを使用します。


CILは、命令セット、データ型、変数、制御構造、オブジェクト指向の機能などを含む中間表現です。


### LLVM IR（LLVM中間 d477b73ee4d94925a64f48dfca9baa75

## LLVM IR（LLVM中間


コンパイラのためのオープンソースのインフラストラクチャで、LLVM IRと呼ばれる中間コードを使用しています。LLVM IRは、機械語と同じように、命令セット、データ型、変数、制御構造などを含む中間表現です。

### 言語別のノート

以前このファイルに複製されていた言語別のページは、各言語のディレクトリにある。

- Go：[basic-code.md](../go/)、[server.md](../go/)、[go-dev-docs.md](../go/)
- Java：[java.md](../programming-languages/)
- Python：`[main.md](../../python/main.md)`、[django.md](../python/)、[misc-syntax.md](../python/)、[virtualenv.md](../python/)、[numpy-python.md](../python/)
- Ruby：[main.md](../ruby/)、[overview.md](../ruby/)、[ctl.md](../ruby/)、[ctl-block.md](../ruby/)、[ctl-thread.md](../ruby/)、[stx-oop.md](../ruby/)

## java

### クラスについて


public class クラス名


public class クラス名 extends 継承したクラス


class abstract クラス名


class クラス名


### メソッド


クラス内に定義された処理のことです。クラスは、オブジェクトを作成するための設計図のようなものであり、メソッドはその設計図に従ってオブジェクトが実行できる処理を定義します。


例えば、Animalクラスにはeat、move、sleepという3つのメソッドがあります。これらのメソッドは、Animalクラスから作成されたオブジェクトが実行できる処理を定義しています。つまり、Animalクラスのオブジェクトが、eatメソッドを実行することで食べ物を食べたり、moveメソッドを実行することで移動したりすることができます。


したがって、メソッドは単体でオブジェクトではありません。メソッドは、クラスに属しており、そのクラスから作成されたオブジェクトによって実行されます。


##### 条件分岐



### コンストラクタ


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


クラスについて


ChatGPTによるJAVA解説


フィールド


コンストラクタ


eclipse

### フィールド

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

## プログラミング言語の選択

OSS
[https://hnavi.co.jp/knowledge/blog/oss/#title2](https://hnavi.co.jp/knowledge/blog/oss/#title2)
無料レンタルサーバ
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

# 汎用ソフトウェア（システム）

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
    
- 型駆動、データ駆動、イベント駆動
    
    
    [データ駆動型とは？意味・定義 | ITトレンド用語 | ドコモビジネス | NTTコミュニケーションズ](https://www.ntt.com/bizon/glossary/j-t/data-driven.html)
    
- 手続き型言語
- コンパイラ、インタプリタ、JIT、中間
- 関数型
- 命令型プログラミング
- 宣言型プログラミング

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

データモデリングにおける2つの基礎的なパラダイムを、構造、思想、実践上のトレードオフに焦点を当てて概念的に比較する。

---

## 概要

| 観点 | リレーショナルモデル | オブジェクト指向モデル |
| --- | --- | --- |
| 起源 | E.F. Codd、1970年 | OOP言語から登場（1980年代から1990年代） |
| 中核単位 | テーブル（リレーション） | オブジェクト（クラスのインスタンス） |
| データ表現 | 行と列 | オブジェクトにカプセル化された属性とメソッド |
| 関係 | 外部キー、結合 | オブジェクト参照 / ポインタ |
| スキーマの柔軟性 | 固定スキーマ | 柔軟。継承とポリモーフィズム |
| 問い合わせ言語 | SQL | OQL、または言語固有のAPI |
| 代表的なシステム | PostgreSQL、MySQL、Oracle | db4o、ObjectDB、Versant |

---

## 1 リレーショナルモデル

### 中核となる思想

リレーショナルモデルは、すべてのデータを**リレーション**、すなわち行（タプル）と列（属性）から成る2次元のテーブルとして扱う。E.F. Coddが1970年の論文で提唱したこのモデルは、**集合論**と**一階述語論理**に基づいている。

### 主な特徴

- **値の原子性**：各セルは単一の分割不可能な値を保持する（1NF）。
- **スキーマ先行の設計**：データを格納する前に構造を定義する。
- **宣言的な問い合わせ**：SQLでは、*どのように*取得するかではなく、*何を*求めるかを指定する。
- **参照整合性**：関係は外部キー制約によって強制される。
- **正規化**：冗長性を最小化するためにデータを分解する（1NF -> BCNF）。

### 長所

- 数十年にわたるツール、最適化、標準を備えた成熟したエコシステム。
- 強力な一貫性の保証（ACIDトランザクション）。
- 関係が明確に定義された、構造化された表形式のデータに非常に適している。
- SQLは広く理解されており、プラットフォーム間で移植可能である。

### 限界

- **オブジェクト・リレーショナル・インピーダンスミスマッチ**：複雑なOOPのクラス階層を平坦なテーブルに対応付けるのは扱いにくく、多くの場合ORM（例：SQLAlchemy、Hibernate）を必要とする。
- 深く入れ子になったデータやグラフ状のデータには適さない。
- 本番環境ではスキーマ変更が混乱を招くおそれがある。

---

## 2 オブジェクト指向モデル

### 中核となる思想

オブジェクト指向データモデルは、データを**オブジェクト**、すなわちオブジェクト指向プログラミングで用いられるのと同じ構成要素として格納する。各オブジェクトは**状態**（属性）と**振る舞い**（メソッド）をまとめ持ち、オブジェクトは**クラス階層**を通じて組織化される。

### 主な特徴

- **カプセル化**：データとロジックが1つのオブジェクト内に同居する。
- **継承**：クラスは他のクラスを拡張し、構造と振る舞いを再利用できる。
- **ポリモーフィズム**：異なる型のオブジェクトが、同じインターフェースに対して異なる応答をすることができる。
- **オブジェクト識別性**：各オブジェクトは、その値とは独立した一意の識別子（OID）を持つ。
- **複合型**：入れ子のオブジェクト、コレクション、ユーザー定義型をネイティブにサポートする。

### 長所

- 複雑なドメインモデル（例：CAD、マルチメディア、科学データ）に自然に適合する。
- インピーダンスミスマッチがない。オブジェクトはそのまま永続化され、変換層を必要としない。
- クラス階層とコンポジションによる再利用性。
- グラフ状の構造や再帰的な構造により適している。

### 限界

- アドホックな問い合わせは、SQLに比べて能力が低く、標準化も進んでいない。
- エコシステムが小さく、大規模な本番導入の事例が少ない。
- オブジェクト横断的な集約や分析的な問い合わせへのサポートが弱い。
- スキーマの進化（時間の経過に伴うオブジェクトのバージョン管理）が複雑になりうる。

---

## 3 インピーダンスミスマッチ問題

実践上最も重要な相違点の1つは、**オブジェクト・リレーショナル・インピーダンスミスマッチ**、すなわちOOP言語（Python、Javaなど）で書かれたアプリケーションがリレーショナルデータベースとやり取りする際に生じる摩擦である。

| OOPの概念 | リレーショナルにおける対応物 | ミスマッチ |
| --- | --- | --- |
| クラス | テーブル | クラス階層は平坦なテーブルにきれいに対応しない |
| オブジェクトインスタンス | 行 | 1つのオブジェクトが複数のテーブルにまたがることがある |
| オブジェクト参照 | 外部キー | 参照のたどり方が異なる（ポインタ対結合） |
| コレクション（リスト、集合） | 中間テーブル | スキーマ上の余分な手続きが必要となる |
| 継承 | クラスごとのテーブル / 単一テーブル | いずれの戦略にもトレードオフが伴う |

**SQLAlchemy**、**Django ORM**、**Hibernate**などのORM（オブジェクト関係マッパー）は、まさにこの隔たりを埋めるために存在する。ただし、ORM自体が独自の複雑さと性能上の考慮事項をもたらす。

---

## 4 オブジェクトリレーショナルモデル（ハイブリッド）

現代のリレーショナルデータベースはオブジェクト指向の世界から機能を取り入れており、そこから**オブジェクトリレーショナルモデル**が生まれた。

- **PostgreSQL**：ユーザー定義型、テーブル継承、配列、JSON/JSONB、複合型をサポートする。
- **Oracle**：オブジェクト型、ネストした表、REF。

このハイブリッドな手法は、より豊かで複雑なデータ型をサポートしつつ、SQLによる構造化された問い合わせを可能にし、インピーダンスミスマッチを（解消はしないものの）軽減する。

---

## 5 使い分け

| 用途 | 推奨されるモデル |
| --- | --- |
| トランザクション系の業務データ（注文、ユーザー、決済） | リレーショナル |
| 分析 / レポート作成のワークロード | リレーショナル |
| 深い階層を持つ複雑なドメインオブジェクト | オブジェクト指向 |
| エンジニアリング / CAD / 科学シミュレーションのデータ | オブジェクト指向 |
| 豊富な型を伴う混在したワークロード | オブジェクトリレーショナル（PostgreSQL） |
| 高度に連結したデータ（ソーシャルグラフ、知識グラフ） | グラフDB（Neo4j）。いずれのモデルも適さない |

---

## まとめ

リレーショナルモデルは、関係が明確に定義された**構造化された表形式のデータ**に優れており、SQLの表現力豊かな問い合わせと成熟したツールのエコシステムの恩恵を受ける。オブジェクト指向モデルは、**データの複雑さがOOPのクラス構造を反映している**場合に自然に適合し、アプリケーションとストレージの間の変換層を削減する。

実際には、汎用的な本番システムではリレーショナルモデルが支配的であり、オブジェクト指向データベースは特化した領域を占めるにとどまる。オブジェクトリレーショナルのハイブリッド（その代表例がPostgreSQL）は、現代のデータチームでますます採用されている実用的な中間点である。

---

> **関連ページ：**RDB――データの基盤 · SQLのデータ型――完全リファレンス · データベースの正規化
> 

データを組織化し表現するための2つの基礎的なパラダイム。それぞれが異なる思想的起源と実践上のトレードオフを持つ。

---

## データモデルとは何か

**データモデル**は、データがどのように構造化され、格納され、操作されるかを定義する。どのような種類の実体が存在しうるか、それらが互いにどう関係するか、どの操作が有効かを決定する。リレーショナルモデルとオブジェクト指向モデルは、この問いに対する2つの競合する答えである。

---

## リレーショナルモデル

1970年にE.F. Coddが提唱したリレーショナルモデルは、すべてのデータを**テーブル**（形式的には*リレーション*と呼ばれる）に整理する。各テーブルは行（タプル）と列（属性）から成る。実体間の関係は、物理的なポインタではなく、共有されたキーによって表現される。

### 中核となる原則

- **データは平坦である。**すべての実体はテーブルの1行である。複雑な階層は複数のテーブルに分解し、結合によって再構成しなければならない。
- **値による同一性。**2つの行は、キーの値が一致すれば同一である。データの内容とは別のオブジェクト識別性という概念は存在しない。
- **集合指向の操作。**SQLは個々のレコードではなく、行の集合全体に対して一度に操作を行う。これによりSQLは宣言的となり、*どのように*得るかではなく、*何を*求めるかを記述する。
- **スキーマは明示的であり、強制される。**列の型、制約、関係は事前に定義され、データベースエンジンによって強制される。
- **正規化。**データは冗長性を排除し一貫性を保つように整理される（参照：データベースの正規化）。

### 長所

- 成熟し、よく理解された理論（関係代数、SQL）
- スキーマが安定した、構造化された表形式のデータに非常に適している
- ACIDトランザクションによる強力な一貫性の保証
- データの任意の組み合わせにわたる強力な問い合わせ

### 短所

- **オブジェクト・リレーショナル・インピーダンスミスマッチ。**複雑なオブジェクトグラフ（継承、コンポジション）を平坦なテーブルに対応付けるのは扱いにくく、ORMを必要とする。
- 階層的なデータやグラフ状のデータには不自然である
- 本番システムではスキーマ変更のコストが高くなりうる

---

## オブジェクト指向モデル

オブジェクト指向（OO）モデルは、1980年代にSmalltalkやC++などのプログラミング言語から生まれた。このモデルはデータを**オブジェクト**、すなわち状態（属性）と振る舞い（メソッド）の両方をカプセル化した自己完結的な単位として表現する。

### 中核となる原則

- **カプセル化。**オブジェクトは、自らのデータとそれに作用する操作をまとめ持つ。外部のコードは、生のデータフィールドではなく、定義されたインターフェースを通じてやり取りする。
- **同一性。**すべてのオブジェクトは、属性値とは独立した一意の識別子（OID：Object Identifier）を持つ。2つのオブジェクトは、内容が等しくても別個の実体であり続けうる。
- **継承。**オブジェクトは親クラスから構造と振る舞いを継承でき、再利用とポリモーフィズムが可能となる。
- **複合型。**オブジェクトは、他のオブジェクト、リスト、入れ子構造をネイティブに含むことができ、分解を必要としない。
- **拡張としての永続化。**オブジェクト指向データベース（OODB）では、オブジェクトは変換されることなく直接格納される。

### 長所

- 複雑なデータ、階層的なデータ、グラフ状のデータに自然に適合する
- インピーダンスミスマッチがない。データベースがアプリケーションコードと同じ言語を話す
- 豊富なユーザー定義型をサポートする
- 継承とポリモーフィズムにより、現実世界のドメインをモデル化しやすい

### 短所

- 問い合わせはSQLに比べて標準化が進んでおらず、表現力も劣ることが多い
- 関係代数に比べて理論的基盤が弱い
- RDBMSに比べて、エコシステム、ツール、業界での採用が限られている
- カプセル化により、アドホックな分析が難しくなりうる

---

## 対照比較

| 観点 | リレーショナルモデル | オブジェクト指向モデル |
| --- | --- | --- |
| 基本単位 | テーブル（リレーション） / 行（タプル） | オブジェクト（クラスのインスタンス） |
| 同一性 | 値に基づく（主キー） | 値から独立したオブジェクト識別性（OID） |
| データ構造 | 平坦で正規化されたテーブル | 入れ子状、階層的、グラフ状のオブジェクト |
| 振る舞い | 分離されている（ロジックはアプリケーションまたはプロシージャに置かれる） | オブジェクト内にカプセル化されている（メソッド） |
| 関係 | 外部キー + 結合 | 直接的なオブジェクト参照 / ポインタ |
| 継承 | ネイティブにはサポートされない（回避策が必要） | モデルの中核的な機能 |
| スキーマ | 明示的で、事前に強制される | クラス階層によって定義される。より柔軟になりうる |
| 問い合わせ言語 | SQL（宣言的、集合ベース） | OQLまたはナビゲーショナルアクセス（オブジェクト単位） |
| 理論的基盤 | 関係代数、集合論 | オブジェクト指向プログラミングの理論 |
| 典型的な用途 | トランザクションシステム、分析、レポート作成 | CAD/CAM、電気通信、科学データ、複雑なドメイン |
| インピーダンスミスマッチ | あり。OOP言語との橋渡しにORMが必要 | なし。モデルがアプリケーションのオブジェクトを直接反映する |

---

## インピーダンスミスマッチ問題

実践上最も重要な相違点の1つは、**オブジェクト・リレーショナル・インピーダンスミスマッチ**、すなわちオブジェクト指向のアプリケーションからリレーショナルデータベースを使用する際に生じる摩擦である。

リレーショナルデータベースはテーブルと行の観点から考える。オブジェクト指向言語は、継承、コレクション、参照を備えたオブジェクトの観点から考える。両者の間の変換には対応付けの層（ORM：Object-Relational Mapper）が必要であり、これは複雑さを増し、非効率な問い合わせを生み出すことがあり、データベースが実際に何をしているかを見えにくくすることもある。

OOモデルはこの問題を完全に回避する。永続化層は、アプリケーション層が作成したものをそのまま格納する。

---

## オブジェクトリレーショナルという妥協

実際には、どちらのモデルも完全に「勝利」したわけではない。現代のリレーショナルデータベースの多くは、オブジェクト指向の拡張を取り入れている。

- **ユーザー定義型（UDT）**により、テーブル内で独自の複合型を使用できる
- PostgreSQLなどのシステムでは**継承**が部分的にサポートされている
- **JSON/JSONB列**により、リレーショナルスキーマ内で半構造化された入れ子のデータを扱える
- BigQuery、Snowflakeなどでは**配列と入れ子のレコード**を利用できる

これらのハイブリッドなシステムは、**オブジェクトリレーショナルデータベース管理システム（ORDBMS）**と呼ばれることがある。

---

## まとめ

リレーショナルモデルは、スキーマが安定した、構造化され、問い合わせ可能で、一貫性のあるデータに優れており、企業向けおよび分析的なワークロードで支配的である。オブジェクト指向モデルは、アプリケーションとデータベースが同じ言語を話すべき、複雑で深く入れ子になったドメインに優れているが、ニッチな用途以外では主流としての採用は限られている。

両モデルを理解することで、データベース設計だけでなく、ORMが存在する理由、NoSQLが登場した理由、そして現代のハイブリッドなデータベースがいかに両者の長所を取り込もうとしているかも明らかになる。
.
# 保守性

- コメントアウト
    
    `![Untitled](../images/untitled.png)`
    
    
    `![Untitled](../images/untitled-2.png)`
    
    
    
- デッドコード
    
    IDEでデッドコード消せ、仕様変わって復活してバグ起こすから
    
- マジックナンバー
    
    数字は説明せずに使ってはダメ！
    
    定数として、数字を覆い隠して使え
    
- ありがた迷惑先回り
    
    おせっかいで変に先回りしたら返って害になる。
    
- 型執着
    
    意味の違う複数の値は、別の変数に格納せよ
    
- グローバル変数
    
    
- コピペ
- マズローのハンマー
    
    新しい技術使ってみたくなる病
    
    プログラミングはあくまで問題解決の一つであり、より保守性高い設計をするべき。そもそもプログラミングしないで良くなる代替案ないか？
    

[【徹底解説】『良いコード/悪いコードで学ぶ設計入門』の要約と活用方法](https://zenn.dev/nameless_sn/articles/point_mino_techbook)

[Martin Fowler](https://martinfowler.com/)によるUMLの本
