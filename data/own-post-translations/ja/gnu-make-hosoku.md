---
title: gnu-make 補遺
---

本稿は、[gnu-make](../gnu-make/)の末尾にあるTODOリストを補うものである。元の記事は執筆時のまま残してある。各項目について簡潔な説明と例を示す。元の記事ですでに扱っている項目（自動変数、`.ONESHELL`、`-n`）については、元の記事で触れていない部分のみを記す。

## ドライランと確認

- `make -n`（`--just-print`）は、レシピを実行せずに表示する。
- `make -q`（`--question`）は何も実行せず、ターゲットが最新であれば終了ステータス0、そうでなければ1で終了する。
- `+`で始まる行、または`$(MAKE)`を含む行は、`-n`の下でも実行される。これにより、再帰的makeが何を行うかを示すことができる。
- makeには組み込みのyes/no確認機能はない。レシピからシェルを使って尋ねることはできる。

```make
clean:
	@read -p "Delete build/? [y/N] " ans && [ "$$ans" = y ] && rm -rf build
```

## ルールの種類

| 種類 | 内容 | 例 |
| --- | --- | --- |
| 明示的ルール | ターゲットファイルを直接指定する | `app: main.o util.o` |
| パターンルール | 任意の語幹に一致する`%`を含むターゲット | `%.o: %.c` |
| 静的パターンルール | 列挙したターゲットの集合に限定したパターンルール | `$(OBJS): %.o: %.c` |
| 暗黙ルール | ルールが書かれていないときに使われる、makeがあらかじめ知っているルール | `$(CC)`による`.c`から`.o`への変換 |

```make
OBJS := main.o util.o

# Static pattern rule: only main.o and util.o use this recipe
$(OBJS): %.o: %.c
	$(CC) $(CFLAGS) -c $< -o $@
```

## 複数ターゲット

通常のコロンを用いた`a b: c`は、レシピを共有する二つの独立したルールを意味する。つまり、レシピはターゲットごとに1回ずつ実行されうる。GNU Make 4.3以降では、`a b &: c`（グループ化ターゲット）は、レシピの1回の実行で両方のファイルが作られることを意味する。

```make
parser.c parser.h &: parser.y
	bison -d -o parser.c parser.y
```

## order-only前提条件

`|`の後に置いた前提条件は先にビルドされるが、そのタイムスタンプが新しくても、ターゲットが古いとはみなされない。よくある用途は出力ディレクトリである。ディレクトリのタイムスタンプは、ファイルが追加されるたびに変わるからである。

```make
build/app.o: app.c | build
	$(CC) -c $< -o $@

build:
	mkdir -p $@
```

## ワイルドカード

`*.c`のようなワイルドカードは、ターゲットと前提条件の中では展開されるが、変数定義の中では展開されない。変数定義では`wildcard`関数を用いる。

```make
SRCS := $(wildcard src/*.c)
OBJS := $(SRCS:.c=.o)
```

## 元の記事にない自動変数

| 変数 | 値 |
| --- | --- |
| `$*` | `%`が一致した語幹 |
| `$?` | ターゲットより新しい前提条件 |
| `$\|` | order-only前提条件 |
| `$(@D)`と`$(@F)` | `$@`のディレクトリ部分とファイル部分 |

## 変数の種類

| 演算子 | 種類 | 右辺が展開される時点 |
| --- | --- | --- |
| `=` | 再帰展開 | 変数が使われるたび |
| `:=`または`::=` | 単純展開 | 定義時に1回 |
| `?=` | 条件付き | まだ設定されていない場合にのみ設定する |
| `+=` | 追加 | 変数がすでに持つ種類を維持する |
| `!=` | シェル | 右辺をシェルで1回実行する |

```make
A = $(B)
B = later
C := $(B)
B = changed
# $(A) is "changed", $(C) is "later"
```

## 変数の出所

- 環境変数：makeの環境にあるすべての変数はmake変数になる。`make -e`を使わない限り、makefile内の定義がこれを上書きする。
- コマンドライン変数：`make CFLAGS=-O2`は、makefile内の通常の定義をすべて上書きする。これに優先するのは、makefile内の`override`指令のみである。
- `export VAR`は、make変数をレシピの環境とサブmakeに渡す。

## originとflavor

`$(origin VAR)`は変数の出所を示す。値は`undefined`、`default`、`environment`、`environment override`、`file`、`command line`、`override`、`automatic`のいずれかである。`$(flavor VAR)`は`undefined`、`recursive`、`simple`のいずれかを示す。

```make
ifeq ($(origin CC),default)
CC := clang
endif
```

## 特殊ターゲット

| ターゲット | 効果 |
| --- | --- |
| `.PHONY` | 列挙したターゲットはファイルではない。同名のファイルが存在しても常に実行される |
| `.DEFAULT_GOAL` | ターゲットではなく変数であり、ターゲットを指定せずに`make`を実行したときのゴールを指定する。これがなければ、ファイル内の最初のターゲットがゴールとなる |
| `.DELETE_ON_ERROR` | レシピが失敗した場合、作成中だったターゲットを削除し、書きかけのファイルが最新とみなされないようにする |
| `.PRECIOUS` | makeが中断されたとき、またはそれらが中間ファイルであるときに、列挙したターゲットを削除しない |
| `.SECONDARY` | 列挙したターゲットを中間ファイルとして扱うが、自動的に削除することはしない |
| `.ONESHELL` | 1行ごとに別のシェルを使うのではなく、レシピのすべての行を一つのシェルで実行する |
| `.NOTPARALLEL` | `-j`の下でも、このmakefileを一度に1ジョブずつ実行する |

## 並列実行

`make -j4`は最大4つのレシピを同時に実行する。makeは前提条件のグラフに従うだけなので、実際の依存関係はすべて書き出しておかなければならない。前提条件が欠けていても、逐次ビルドでは偶然うまく動くが、`-j`の下では失敗する。`.NOTPARALLEL`は一つのmakefileについて並列実行を無効にする。GNU Make 4.4以降では、前提条件を一つずつビルドしなければならないターゲットを列挙することもできる。

## 再帰的makeとMAKE

makefileからサブディレクトリでmakeを実行することができる。その際は必ず`make`ではなく`$(MAKE)`として呼び出す。`$(MAKE)`は同じオプションを持つ同じプログラムであり、ジョブサーバーを通じて`-j`を引き継ぎ、`-n`の下でも実行される。

```make
all:
	$(MAKE) -C lib
	$(MAKE) -C app
```

よく知られた批判として、再帰的makeは依存関係グラフを分断するため、どのmakeもその全体を把握できないという点がある。各部分を`include`する単一のmakefileにすれば、これを避けられる。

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

`eval`とともに使う`define`の中では、最初の展開を経てもドル記号を残す必要がある箇所に`$$`と書く。

## 組み込みの変数とルール

makeは、暗黙ルールとそれが用いる変数のデータベースを持っている。`CC`（デフォルトは`cc`）、`CXX`、`CFLAGS`、`CPPFLAGS`、`LDFLAGS`、`LDLIBS`、`AR`、`RM`（デフォルトは`rm -f`）などである。`app: app.o`とだけ書けば、makeは`app.c`から`app.o`をビルドしてリンクする方法をすでに知っている。`make -p`はこのデータベースを表示する。`make -r`は組み込みルールを無効にし、`make -R`はさらに組み込み変数も無効にする。

## 出典

- [GNU Makeマニュアル](https://www.gnu.org/software/make/manual/make.html)
- [GNU Makeマニュアル：前提条件の種類](https://www.gnu.org/software/make/manual/html_node/Prerequisite-Types.html)
- [GNU Makeマニュアル：静的パターンルール](https://www.gnu.org/software/make/manual/html_node/Static-Pattern.html)
- [GNU Makeマニュアル：ルール中の複数ターゲット](https://www.gnu.org/software/make/manual/html_node/Multiple-Targets.html)
- [GNU Makeマニュアル：組み込みの特殊ターゲット名](https://www.gnu.org/software/make/manual/html_node/Special-Targets.html)
- [GNU Makeマニュアル：変数の2つの種類](https://www.gnu.org/software/make/manual/html_node/Flavors.html)
- [GNU Makeマニュアル：origin関数](https://www.gnu.org/software/make/manual/html_node/Origin-Function.html)
- [GNU Makeマニュアル：MAKE変数の働き](https://www.gnu.org/software/make/manual/html_node/MAKE-Variable.html)
- [GNU Makeマニュアル：eval関数](https://www.gnu.org/software/make/manual/html_node/Eval-Function.html)
- [GNU Makeマニュアル：暗黙ルールで使われる変数](https://www.gnu.org/software/make/manual/html_node/Implicit-Variables.html)
- [Peter Miller：Recursive Make Considered Harmful](https://aegis.sourceforge.net/auug97.pdf)
