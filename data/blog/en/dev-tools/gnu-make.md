---
title: GNU Make
genre: dev-tools
---

## 概要

GNU Makeは、ビルドおよびタスクの自動化ツールである。

Makefileには次のものを記述する。

- ターゲットと前提条件の間の依存関係
- ターゲットの更新に用いるレシピ
- 変数
- ディレクティブ
- 条件分岐
- 関数

基本構造は次のとおりである。

```makefile
target: prerequisites
	recipe
```

Makeは、前提条件に基づいて更新が必要なターゲットを判断し、対応するレシピを実行する。

概念的には次のようになる。

```text
Makefile
│
├── Variables
├── Rules
│   ├── Target
│   ├── Prerequisites
│   └── Recipe
├── Directives
├── Conditionals
├── Functions
└── Comments
```

---

## Makefile

### Makefileの名前

`-f`オプションが指定されていない場合、GNU Makeは次のファイルを探索する。

```text
GNUmakefile
makefile
Makefile
```

探索はこの順に行われる。

通常は`Makefile`が推奨される。

### Makefileの指定

```bash
make -f <FILE>
```

---

## 変数

変数は、Makefile全体で再利用できる値を格納する。

### 変数の定義

```makefile
<VAR> := <VALUE>
```

例：

```makefile
SHELL := /bin/zsh
CC := gcc
CFLAGS := -Wall -O2
```

その他の代入演算子には次のものがある。

```makefile
VAR = value
VAR := value
VAR ?= value
VAR += value
VAR != command
```

---

## 変数の展開

### Make変数

```makefile
$(VAR)
```

例：

```makefile
CC := gcc

build:
	$(CC) main.c -o main
```

`$(CC)`は、レシピがシェルに渡される前にMakeによって展開される。

---

## Make変数とシェル変数

両者は区別しなければならない。

### Make変数

```makefile
VAR := hello

target:
	echo $(VAR)
```

`$(VAR)`はMakeによって展開される。

### シェル変数

```makefile
target:
	VAR=hello; echo $$VAR
```

`$$`はMakeによって`$`に変換される。

シェルが受け取るのは次のコマンドである。

```bash
VAR=hello; echo $VAR
```

したがって、次のようになる。

```text
$(VAR)
    ↓
Make variable

$$VAR
    ↓
$VAR
    ↓
Shell variable
```

---

## シェル

GNU Makeは、シェルを介してレシピを実行する。

### シェルの定義

```makefile
SHELL := /bin/zsh
```

例：

```makefile
SHELL := /bin/zsh

hello:
	echo "hello"
```

---

# ルール

ルールは、Makefileの基本的な構成要素である。

```makefile
target: prerequisites
	recipe
```

ルールは、概念的には次の要素から成る。

```text
Rule
├── Target
├── Prerequisites
└── Recipe
```

---

## ターゲット

ターゲットとは、Makeが更新を試みる、または最新であるかを判定する、名前の付いた項目である。

ターゲットは次のものを表すことができる。

- ファイル
- ディレクトリ
- 疑似タスク

例：

```makefile
main: main.o
	gcc main.o -o main
```

ここでは、`main`がターゲットである。

ターゲットはCLIから指定できる。

```bash
make main
```

### 疑似ターゲット

ターゲットは、実在するファイルを表す必要はない。

```makefile
clean:
	rm -rf build
```

タスク指向のターゲットには`.PHONY`を使用する。

```makefile
.PHONY: clean

clean:
	rm -rf build
```

---

## 前提条件

前提条件は、ターゲットが何に依存するかを記述する。

```makefile
target: prerequisite1 prerequisite2
	recipe
```

例：

```makefile
main: main.o
	gcc main.o -o main
```

概念的には次のようになる。

```text
main
 ↓ depends on
main.o
```

Makeは、前提条件を用いてターゲットの更新が必要かどうかを判断する。

ファイルのターゲットでは、更新日時が重要である。

```text
main.o newer than main
        ↓
main needs updating
        ↓
run recipe
```

---

## レシピ

レシピには、ターゲットを更新するためにMakeが実行するコマンドが含まれる。

```makefile
target: prerequisites
	recipe
```

例：

```makefile
build:
	echo "Building..."
	mkdir -p dist
```

レシピの行は、伝統的にタブで始める。

```makefile
build:
	echo hello
```

次のようには書かない。

```makefile
build:
    echo hello
```

---

## レシピとシェルプロセス

通常、レシピの各行は、それぞれ別のシェル呼び出しによって実行される。

例えば、次のレシピを考える。

```makefile
build:
	cd foo
	pwd
```

概念的には次のようになる。

```text
shell #1:
    cd foo

shell #2:
    pwd
```

したがって、`cd`の効果は次のレシピ行には引き継がれない。

### `.ONESHELL`

GNU Makeでは、ターゲットのすべてのレシピ行を単一のシェルで実行できる。

```makefile
.ONESHELL:

build:
	cd foo
	pwd
```

---

## レシピ行の継続

論理的なレシピ行を継続するには、`\`を使用する。

```makefile
build:
	echo foo \
	     bar \
	     baz
```

これは一つの論理的なシェルコマンドである。

これは、おおよそ次と等価である。

```bash
echo foo bar baz
```

これに対し、次の例を見る。

```makefile
build:
	echo foo
	echo bar
	echo baz
```

これは3つのレシピ行を含む。

---

# 自動変数

Makeは、レシピ内で使用できる特別な変数を提供する。

```makefile
$@  # target name
$<  # first prerequisite
$^  # all prerequisites
```

例：

```makefile
main: main.o
	gcc $< -o $@
```

Makeはこれを、おおよそ次のように展開する。

```bash
gcc main.o -o main
```

重要な区別は次のとおりである。

```text
$(VAR)   → Make variable

$@       → Make automatic variable
$<       → Make automatic variable
$^       → Make automatic variable

$$VAR    → Shell variable
```

---

# ディレクティブ

ディレクティブは、Make自体に何らかの動作を行うよう指示する。

例としては次のものがある。

```text
include
-include
define
export
override
```

---

## インクルード

別のMakefileを取り込む。

```makefile
include <FILE_PATH>
```

例：

```makefile
include config.mk
include variables.mk
```

ファイルが存在しない可能性がある場合は、次のようにする。

```makefile
-include config.mk
```

`-include`は、取り込むファイルが存在しない場合のエラーを抑制する。

---

# 条件分岐

GNU Makeには、条件分岐の構文がある。

```makefile
ifeq (...)
	...
endif
```

使用できる形式には次のものがある。

```makefile
ifeq
ifneq
ifdef
ifndef
else
endif
```

例：

```makefile
ifeq ($(OS),Linux)
	SHELL := /bin/bash
else
	SHELL := /bin/zsh
endif
```

条件分岐は、シェルではなくMakeによって処理される。

---

# 関数

GNU Makeは、独自の関数体系を持つ。

関数は次の構文を用いる。

```makefile
$(function arguments...)
```

例：

```makefile
$(wildcard src/*.c)
$(patsubst %.c,%.o,$(FILES))
$(shell command)
```

例：

```makefile
FILES := $(wildcard src/*.c)
```

---

# 依存関係グラフ

Makeの中心的な概念は、依存関係グラフである。

例：

```makefile
app: main.o foo.o
	gcc main.o foo.o -o app

main.o: main.c
	gcc -c main.c

foo.o: foo.c
	gcc -c foo.c
```

依存関係グラフ：

```text
             app
            /   \
           /     \
       main.o    foo.o
          |         |
       main.c     foo.c
```

Makeは、このグラフを調べて、どのターゲットの更新が必要かを判断する。

---

# CLI

基本構文：

```text
make [OPTION]... [TARGET]...
```

例：

```bash
make
```

```bash
make build
```

```bash
make build test
```

```bash
make clean
```

---

## よく使うオプション

### `-f`

Makefileを指定する。

```bash
make -f <FILE>
```

### `-C`

処理の前にディレクトリを変更する。

```bash
make -C <DIR>
```

### `-j`

レシピを並列に実行する。

```bash
make -j4
```

### `-n`

ドライランを行う。

コマンドを実行せずに表示する。

```bash
make -n
```

### `-B`

常に再ビルドする。

```bash
make -B
```

### `-k`

エラーが発生しても、可能な限り処理を続行する。

```bash
make -k
```

### `-q`

問い合わせモード。

レシピを実行せずに、ターゲットが最新であるかどうかを確認する。

```bash
make -q
```

### `-t`

レシピを実行する代わりに、ターゲットをtouchする。

```bash
make -t
```

### `-d`

デバッグ情報を表示する。

```bash
make -d
```

### `--trace`

ターゲットが再ビルドされる理由と、実行されるコマンドを表示する。

```bash
make --trace
```

### `-p`

Makeが保持するルールと変数のデータベースを表示する。

```bash
make -p
```

---

# 終了ステータス

GNU Makeは、次の値を返す。

```text
0
```

Makeが正常に完了した場合。

```text
1
```

`-q`が使用され、Makeがターゲットの再ビルドが必要であると判断した場合。

```text
2
```

エラーが発生した場合。

---

# 中核となるメンタルモデル

最も重要な概念は次のとおりである。

```text
                 Makefile
                    │
                    ▼
              Dependency Graph
                    │
          ┌─────────┴─────────┐
          ▼                   ▼
       Target              Target
          │                   │
          ▼                   ▼
   Prerequisites       Prerequisites
          │
          ▼
       Recipe
          │
          ▼
        Shell
```

要約すると、次のようになる。

```text
Make
│
├── reads Makefile
│
├── builds dependency graph
│
├── checks prerequisites
│
├── determines what needs updating
│
└── executes recipes through a shell
```

中核となるルールは次のとおりである。

```makefile
target: prerequisites
	recipe
```

---

# TODO

- ドライラン／確認の制御
- パターンルール
- 暗黙ルール
- 静的パターンルール
- 明示ルール
- 複数ターゲット
- 順序のみの前提条件（`|`）
- ワイルドカード
- 自動変数
- 変数の種類（`=`と`:=`）
- 環境変数
- コマンドライン変数
- `.PHONY`
- `.DEFAULT_GOAL`
- `.DELETE_ON_ERROR`
- `.PRECIOUS`
- `.SECONDARY`
- `.ONESHELL`
- 並列実行と`.NOTPARALLEL`
- 再帰的Make
- `eval`
- `foreach`
- `call`
- `origin`
- `flavor`
- `MAKE`
- 組み込み変数と組み込みルール

## gnu-make補遺

本稿は、[gnu-make](../gnu-make/)の末尾にあるTODOリストを補うものである。元の記事は書かれたときのまま残してある。各項目には短い説明と例を付す。元の記事ですでに扱っている項目（自動変数、`.ONESHELL`、`-n`）については、元の記事で扱っていない部分のみを記す。

## ドライランと確認

- `make -n`（`--just-print`）は、レシピを実行せずに表示する。
- `make -q`（`--question`）は何も実行せず、ターゲットが最新であれば終了ステータス0、そうでなければ1で終了する。
- `+`で始まる行、または`$(MAKE)`を含む行は、`-n`の下でも実行される。これにより、再帰的なmakeが何を行うかを表示できる。
- Makeには、組み込みのyes/no確認プロンプトはない。レシピからシェルを用いて尋ねることはできる。

```make
clean:
	@read -p "Delete build/? [y/N] " ans && [ "$$ans" = y ] && rm -rf build
```

## ルールの種類

| 種類 | 内容 | 例 |
| --- | --- | --- |
| 明示ルール | ターゲットファイルを直接指定する | `app: main.o util.o` |
| パターンルール | `%`を含むターゲットで、任意の語幹に一致する | `%.o: %.c` |
| 静的パターンルール | 列挙したターゲットの集合に限定したパターンルール | `$(OBJS): %.o: %.c` |
| 暗黙ルール | makeがあらかじめ知っているルールで、ルールが書かれていない場合に用いられる | `$(CC)`による`.c`から`.o`への変換 |

```make
OBJS := main.o util.o

# Static pattern rule: only main.o and util.o use this recipe
$(OBJS): %.o: %.c
	$(CC) $(CFLAGS) -c $< -o $@
```

## 複数ターゲット

通常のコロンを用いた`a b: c`は、レシピを共有する二つの独立したルールを意味する。すなわち、レシピはターゲットごとに1回ずつ実行される場合がある。GNU Make 4.3以降では、`a b &: c`（グループ化ターゲット）は、レシピを1回実行すれば両方のファイルが作られることを意味する。

```make
parser.c parser.h &: parser.y
	bison -d -o parser.c parser.y
```

## 順序のみの前提条件

`|`の後に置いた前提条件は先にビルドされるが、そのタイムスタンプが新しくても、ターゲットは古いとみなされない。よくある用途は出力ディレクトリである。ディレクトリのタイムスタンプは、ファイルが追加されるたびに変わるためである。

```make
build/app.o: app.c | build
	$(CC) -c $< -o $@

build:
	mkdir -p $@
```

## ワイルドカード

`*.c`などのワイルドカードは、ターゲットと前提条件では展開されるが、変数定義では展開されない。変数定義では`wildcard`関数を使用する。

```make
SRCS := $(wildcard src/*.c)
OBJS := $(SRCS:.c=.o)
```

## 元の記事にない自動変数

| 変数 | 値 |
| --- | --- |
| `$*` | `%`が一致した語幹 |
| `$?` | ターゲットより新しい前提条件 |
| `$\|` | 順序のみの前提条件 |
| `$(@D)`と`$(@F)` | `$@`のディレクトリ部分とファイル部分 |

## 変数の種類

| 演算子 | 種類 | 右辺が展開される時点 |
| --- | --- | --- |
| `=` | 再帰展開 | 変数が使用されるたび |
| `:=`または`::=` | 単純展開 | 定義時に1回 |
| `?=` | 条件付き | 未設定の場合にのみ設定する |
| `+=` | 追加 | 変数がすでに持つ種類を保つ |
| `!=` | シェル | 右辺をシェルで1回実行する |

```make
A = $(B)
B = later
C := $(B)
B = changed
# $(A) is "changed", $(C) is "later"
```

## 変数の由来

- 環境変数：makeの環境にあるすべての変数はmake変数になる。makefile内の定義はこれを上書きする。ただし、`make -e`を使用した場合を除く。
- コマンドライン変数：`make CFLAGS=-O2`は、makefile内の通常の定義をすべて上書きする。これに優先するのは、makefile内の`override`ディレクティブのみである。
- `export VAR`は、make変数をレシピの環境およびサブmakeに渡す。

## originとflavor

`$(origin VAR)`は、変数の由来を示す。値は`undefined`、`default`、`environment`、`environment override`、`file`、`command line`、`override`、`automatic`のいずれかである。`$(flavor VAR)`は`undefined`、`recursive`、`simple`のいずれかを示す。

```make
ifeq ($(origin CC),default)
CC := clang
endif
```

## 特殊ターゲット

| ターゲット | 効果 |
| --- | --- |
| `.PHONY` | 列挙したターゲットはファイルではない。同名のファイルが存在しても、常に実行される |
| `.DEFAULT_GOAL` | ターゲットではなく変数である。ターゲットを指定せずに`make`を実行したときのゴールを指定する。指定がない場合は、ファイル内の最初のターゲットがゴールとなる |
| `.DELETE_ON_ERROR` | レシピが失敗した場合、作成中だったターゲットを削除する。これにより、書きかけのファイルが最新とみなされることを防ぐ |
| `.PRECIOUS` | makeが中断された場合や、列挙したターゲットが中間ファイルである場合でも、それらを削除しない |
| `.SECONDARY` | 列挙したターゲットを中間ファイルとして扱うが、自動的に削除することはない |
| `.ONESHELL` | 1行ごとに別のシェルを使うのではなく、レシピのすべての行を一つのシェルで実行する |
| `.NOTPARALLEL` | `-j`の下でも、このmakefileを1ジョブずつ実行する |

## 並列実行

`make -j4`は、最大4つのレシピを同時に実行する。Makeは前提条件のグラフに従うだけなので、実際の依存関係はすべて書き出しておかなければならない。前提条件が欠けていると、逐次ビルドでは偶然うまく動いても、`-j`の下では壊れる。`.NOTPARALLEL`は、一つのmakefileについて並列実行を無効にする。GNU Make 4.4以降では、前提条件を1つずつビルドしなければならないターゲットを列挙することもできる。

## 再帰的makeとMAKE

makefileは、サブディレクトリでmakeを実行できる。その際は、`make`ではなく必ず`$(MAKE)`として呼び出す。`$(MAKE)`は同じオプションを持つ同じプログラムであり、ジョブサーバーを通じて`-j`を引き継ぎ、`-n`の下でも実行される。

```make
all:
	$(MAKE) -C lib
	$(MAKE) -C app
```

よく知られた批判として、再帰的makeは依存関係グラフを分割するため、どのmakeもグラフ全体を把握できないという点がある。各部分を`include`する単一のmakefileを用いれば、この問題を避けられる。

## call、foreach、eval

```make
# call: a user-defined function. $(1), $(2) are its arguments
greet = Hello, $(1)!
MSG := $(call greet,world)

# foreach: repeat for each word
DIRS := a b c
OUT := $(foreach d,$(DIRS),build/$(d))

# eval: read generated text as makefile syntax, here one rule per program
define PROG_rule
$(1): $(1).o
	$$(CC) -o $$@ $$^
endef
$(foreach p,app tool,$(eval $(call PROG_rule,$(p))))
```

`eval`とともに用いる`define`の中では、最初の展開の後にも残す必要があるドル記号を`$$`と書く。

## 組み込み変数と組み込みルール

Makeは、暗黙ルールと、それらが使用する変数のデータベースを持つ。`CC`（デフォルトは`cc`）、`CXX`、`CFLAGS`、`CPPFLAGS`、`LDFLAGS`、`LDLIBS`、`AR`、`RM`（デフォルトは`rm -f`）などである。`app: app.o`とだけ書いておけば、makeは`app.c`から`app.o`をビルドし、それをリンクする方法をすでに知っている。`make -p`はこのデータベースを表示する。`make -r`は組み込みルールを無効にし、`make -R`はさらに組み込み変数も無効にする。

## 出典

- [GNU Makeマニュアル](https://www.gnu.org/software/make/manual/make.html)
- [GNU Makeマニュアル：前提条件の種類](https://www.gnu.org/software/make/manual/html_node/Prerequisite-Types.html)
- [GNU Makeマニュアル：静的パターンルール](https://www.gnu.org/software/make/manual/html_node/Static-Pattern.html)
- [GNU Makeマニュアル：ルール内の複数ターゲット](https://www.gnu.org/software/make/manual/html_node/Multiple-Targets.html)
- [GNU Makeマニュアル：特殊な組み込みターゲット名](https://www.gnu.org/software/make/manual/html_node/Special-Targets.html)
- [GNU Makeマニュアル：変数の2つの種類](https://www.gnu.org/software/make/manual/html_node/Flavors.html)
- [GNU Makeマニュアル：origin関数](https://www.gnu.org/software/make/manual/html_node/Origin-Function.html)
- [GNU Makeマニュアル：MAKE変数の働き](https://www.gnu.org/software/make/manual/html_node/MAKE-Variable.html)
- [GNU Makeマニュアル：eval関数](https://www.gnu.org/software/make/manual/html_node/Eval-Function.html)
- [GNU Makeマニュアル：暗黙ルールが使用する変数](https://www.gnu.org/software/make/manual/html_node/Implicit-Variables.html)
- [Peter Miller：Recursive Make Considered Harmful](https://aegis.sourceforge.net/auug97.pdf)
