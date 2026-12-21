---
title: GNU Make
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
