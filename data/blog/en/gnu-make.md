---
title: GNU Make
genre: dev-tools
---

## Overview

GNU Make is a build/task automation tool.

A Makefile describes:

- dependencies between targets and prerequisites
- recipes used to update targets
- variables
- directives
- conditionals
- functions

The fundamental structure is:

```makefile
target: prerequisites
	recipe
```

Make determines which targets need to be updated based on their prerequisites and executes the corresponding recipes.

Conceptually:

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

### Makefile name

When no `-f` option is specified, GNU Make searches for:

```text
GNUmakefile
makefile
Makefile
```

in that order.

Normally, `Makefile` is recommended.

### Specify Makefile

```bash
make -f <FILE>
```

---

## Variables

Variables store values that can be reused throughout the Makefile.

### Define variables

```makefile
<VAR> := <VALUE>
```

Example:

```makefile
SHELL := /bin/zsh
CC := gcc
CFLAGS := -Wall -O2
```

Other assignment operators include:

```makefile
VAR = value
VAR := value
VAR ?= value
VAR += value
VAR != command
```

---

## Variable Expansion

### Make variable

```makefile
$(VAR)
```

Example:

```makefile
CC := gcc

build:
	$(CC) main.c -o main
```

`$(CC)` is expanded by Make before the recipe is passed to the shell.

---

## Make Variables vs Shell Variables

These must be distinguished.

### Make variable

```makefile
VAR := hello

target:
	echo $(VAR)
```

`$(VAR)` is expanded by Make.

### Shell variable

```makefile
target:
	VAR=hello; echo $$VAR
```

`$$` is converted to `$` by Make.

The shell receives:

```bash
VAR=hello; echo $VAR
```

Therefore:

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

## Shell

GNU Make executes recipes through a shell.

### Define the shell

```makefile
SHELL := /bin/zsh
```

Example:

```makefile
SHELL := /bin/zsh

hello:
	echo "hello"
```

---

# Rules

A rule is the fundamental building block of a Makefile.

```makefile
target: prerequisites
	recipe
```

A rule consists conceptually of:

```text
Rule
├── Target
├── Prerequisites
└── Recipe
```

---

## Target

A target is a named item that Make attempts to update or determine to be up-to-date.

A target can represent:

- a file
- a directory
- a phony task

Example:

```makefile
main: main.o
	gcc main.o -o main
```

Here, `main` is the target.

A target can be specified from the CLI:

```bash
make main
```

### Phony target

A target does not have to represent a real file.

```makefile
clean:
	rm -rf build
```

For task-oriented targets, use `.PHONY`:

```makefile
.PHONY: clean

clean:
	rm -rf build
```

---

## Prerequisites

Prerequisites describe what a target depends on.

```makefile
target: prerequisite1 prerequisite2
	recipe
```

Example:

```makefile
main: main.o
	gcc main.o -o main
```

Conceptually:

```text
main
 ↓ depends on
main.o
```

Make uses prerequisites to determine whether the target needs to be updated.

For file targets, modification times are important.

```text
main.o newer than main
        ↓
main needs updating
        ↓
run recipe
```

---

## Recipe

A recipe contains the commands Make executes to update a target.

```makefile
target: prerequisites
	recipe
```

Example:

```makefile
build:
	echo "Building..."
	mkdir -p dist
```

Recipe lines traditionally begin with a tab:

```makefile
build:
	echo hello
```

not:

```makefile
build:
    echo hello
```

---

## Recipe and Shell Processes

Normally, each recipe line is executed by a separate shell invocation.

For example:

```makefile
build:
	cd foo
	pwd
```

Conceptually:

```text
shell #1:
    cd foo

shell #2:
    pwd
```

Therefore, the `cd` does not persist into the next recipe line.

### `.ONESHELL`

GNU Make can execute all recipe lines for a target using a single shell:

```makefile
.ONESHELL:

build:
	cd foo
	pwd
```

---

## Recipe Line Continuation

Use `\` to continue a logical recipe line.

```makefile
build:
	echo foo \
	     bar \
	     baz
```

This is one logical shell command.

It is approximately equivalent to:

```bash
echo foo bar baz
```

By contrast:

```makefile
build:
	echo foo
	echo bar
	echo baz
```

contains three recipe lines.

---

# Automatic Variables

Make provides special variables inside recipes.

```makefile
$@  # target name
$<  # first prerequisite
$^  # all prerequisites
```

Example:

```makefile
main: main.o
	gcc $< -o $@
```

Make expands this approximately to:

```bash
gcc main.o -o main
```

Important distinction:

```text
$(VAR)   → Make variable

$@       → Make automatic variable
$<       → Make automatic variable
$^       → Make automatic variable

$$VAR    → Shell variable
```

---

# Directives

Directives tell Make itself to perform some action.

Examples include:

```text
include
-include
define
export
override
```

---

## Include

Import another Makefile.

```makefile
include <FILE_PATH>
```

Example:

```makefile
include config.mk
include variables.mk
```

If the file may not exist:

```makefile
-include config.mk
```

`-include` suppresses an error if the included file does not exist.

---

# Conditionals

GNU Make provides conditional syntax.

```makefile
ifeq (...)
	...
endif
```

Available forms include:

```makefile
ifeq
ifneq
ifdef
ifndef
else
endif
```

Example:

```makefile
ifeq ($(OS),Linux)
	SHELL := /bin/bash
else
	SHELL := /bin/zsh
endif
```

Conditionals are processed by Make, not by the shell.

---

# Functions

GNU Make has its own function system.

Functions use the following syntax:

```makefile
$(function arguments...)
```

Examples:

```makefile
$(wildcard src/*.c)
$(patsubst %.c,%.o,$(FILES))
$(shell command)
```

Example:

```makefile
FILES := $(wildcard src/*.c)
```

---

# Dependency Graph

The central concept of Make is the dependency graph.

Example:

```makefile
app: main.o foo.o
	gcc main.o foo.o -o app

main.o: main.c
	gcc -c main.c

foo.o: foo.c
	gcc -c foo.c
```

Dependency graph:

```text
             app
            /   \
           /     \
       main.o    foo.o
          |         |
       main.c     foo.c
```

Make examines this graph and determines which targets need to be updated.

---

# CLI

Basic syntax:

```text
make [OPTION]... [TARGET]...
```

Examples:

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

## Common Options

### `-f`

Specify a Makefile.

```bash
make -f <FILE>
```

### `-C`

Change directory before processing.

```bash
make -C <DIR>
```

### `-j`

Run recipes in parallel.

```bash
make -j4
```

### `-n`

Dry run.

Print commands without executing them.

```bash
make -n
```

### `-B`

Always rebuild.

```bash
make -B
```

### `-k`

Keep going after an error where possible.

```bash
make -k
```

### `-q`

Question mode.

Check whether targets are up-to-date without executing recipes.

```bash
make -q
```

### `-t`

Touch targets instead of running their recipes.

```bash
make -t
```

### `-d`

Print debugging information.

```bash
make -d
```

### `--trace`

Show why targets are being rebuilt and which commands are run.

```bash
make --trace
```

### `-p`

Print Make's database of rules and variables.

```bash
make -p
```

---

# Exit Status

GNU Make returns:

```text
0
```

when Make completes successfully.

```text
1
```

when `-q` is used and Make determines that a target needs to be rebuilt.

```text
2
```

when an error occurs.

---

# Core Mental Model

The most important concepts are:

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

In short:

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

The core rule is:

```makefile
target: prerequisites
	recipe
```

---

# TODO

- DRY RUN / confirmation control
- Pattern rules
- Implicit rules
- Static pattern rules
- Explicit rules
- Multiple targets
- Order-only prerequisites (`|`)
- Wildcards
- Automatic variables
- Variable flavors (`=` vs `:=`)
- Environment variables
- Command-line variables
- `.PHONY`
- `.DEFAULT_GOAL`
- `.DELETE_ON_ERROR`
- `.PRECIOUS`
- `.SECONDARY`
- `.ONESHELL`
- Parallel execution and `.NOTPARALLEL`
- Recursive Make
- `eval`
- `foreach`
- `call`
- `origin`
- `flavor`
- `MAKE`
- Built-in variables and rules

## gnu-make supplement

This post fills in the TODO list at the end of [gnu-make](../gnu-make/). The original post is kept as it was written. Each topic gets a short explanation and an example. Topics the original post already covers (automatic variables, `.ONESHELL`, `-n`) are given only the parts it leaves out.

## Dry run and confirmation

- `make -n` (`--just-print`) prints the recipes without running them.
- `make -q` (`--question`) runs nothing and exits with status 0 if the target is up to date, 1 if it is not.
- A line that starts with `+`, or that contains `$(MAKE)`, is run even under `-n`. This lets a recursive make show what it would do.
- Make has no built-in yes/no prompt. A recipe can ask with the shell:

```make
clean:
	@read -p "Delete build/? [y/N] " ans && [ "$$ans" = y ] && rm -rf build
```

## Kinds of rules

| Kind | What it is | Example |
| --- | --- | --- |
| Explicit rule | Names the target files directly | `app: main.o util.o` |
| Pattern rule | A target with `%`, which matches any stem | `%.o: %.c` |
| Static pattern rule | A pattern rule limited to a listed set of targets | `$(OBJS): %.o: %.c` |
| Implicit rule | A rule make already knows, used when no rule is written | `.c` to `.o` with `$(CC)` |

```make
OBJS := main.o util.o

# Static pattern rule: only main.o and util.o use this recipe
$(OBJS): %.o: %.c
	$(CC) $(CFLAGS) -c $< -o $@
```

## Multiple targets

`a b: c` with a plain colon means two independent rules that share a recipe: the recipe may run once for each target. Since GNU Make 4.3, `a b &: c` (grouped targets) means one run of the recipe makes both files.

```make
parser.c parser.h &: parser.y
	bison -d -o parser.c parser.y
```

## Order-only prerequisites

Prerequisites after `|` are built first, but a newer timestamp on them does not make the target out of date. The common use is an output directory, whose timestamp changes every time a file is added to it.

```make
build/app.o: app.c | build
	$(CC) -c $< -o $@

build:
	mkdir -p $@
```

## Wildcards

Wildcards such as `*.c` expand in targets and prerequisites, but not in variable definitions. Use the `wildcard` function there.

```make
SRCS := $(wildcard src/*.c)
OBJS := $(SRCS:.c=.o)
```

## Automatic variables not in the original post

| Variable | Value |
| --- | --- |
| `$*` | The stem that `%` matched |
| `$?` | The prerequisites newer than the target |
| `$\|` | The order-only prerequisites |
| `$(@D)` and `$(@F)` | The directory part and the file part of `$@` |

## Variable flavors

| Operator | Flavor | When the right side is expanded |
| --- | --- | --- |
| `=` | Recursive | Every time the variable is used |
| `:=` or `::=` | Simple | Once, when it is defined |
| `?=` | Conditional | Only sets it if it is not set yet |
| `+=` | Append | Keeps the flavor the variable already has |
| `!=` | Shell | Runs the right side in the shell once |

```make
A = $(B)
B = later
C := $(B)
B = changed
# $(A) is "changed", $(C) is "later"
```

## Where a variable can come from

- Environment variables: every variable in make's environment becomes a make variable. A definition in the makefile overrides it, unless `make -e` is used.
- Command-line variables: `make CFLAGS=-O2` overrides any normal definition in the makefile. Only an `override` directive in the makefile wins over it.
- `export VAR` passes a make variable to the recipes' environment and to sub-makes.

## origin and flavor

`$(origin VAR)` says where a variable came from: `undefined`, `default`, `environment`, `environment override`, `file`, `command line`, `override` or `automatic`. `$(flavor VAR)` says `undefined`, `recursive` or `simple`.

```make
ifeq ($(origin CC),default)
CC := clang
endif
```

## Special targets

| Target | Effect |
| --- | --- |
| `.PHONY` | The listed targets are not files. They always run, even if a file of that name exists |
| `.DEFAULT_GOAL` | A variable, not a target: names the goal when `make` is run with no target. Without it, the first target in the file is the goal |
| `.DELETE_ON_ERROR` | If a recipe fails, delete the target it was making, so a half-written file is not taken as up to date |
| `.PRECIOUS` | Do not delete the listed targets when make is interrupted, or when they are intermediate files |
| `.SECONDARY` | Treat the listed targets as intermediate, but never delete them automatically |
| `.ONESHELL` | Run all lines of a recipe in one shell, instead of one shell per line |
| `.NOTPARALLEL` | Run this makefile one job at a time, even under `-j` |

## Parallel execution

`make -j4` runs up to four recipes at once. Make only follows the prerequisite graph, so every real dependency must be written down: a missing prerequisite works by luck in a serial build and breaks under `-j`. `.NOTPARALLEL` turns parallel runs off for one makefile; since GNU Make 4.4 it can also list targets whose prerequisites must be built one at a time.

## Recursive make and MAKE

A makefile can run make in a subdirectory. Always call it as `$(MAKE)`, not `make`: `$(MAKE)` is the same program with the same options, it passes on `-j` through the jobserver, and it runs under `-n`.

```make
all:
	$(MAKE) -C lib
	$(MAKE) -C app
```

The well-known critique is that recursive make splits the dependency graph, so no single make sees all of it. One makefile that `include`s the parts avoids this.

## call, foreach and eval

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

Inside `define` used with `eval`, write `$$` where the dollar must survive the first expansion.

## Built-in variables and rules

Make has a database of implicit rules and the variables they use: `CC` (default `cc`), `CXX`, `CFLAGS`, `CPPFLAGS`, `LDFLAGS`, `LDLIBS`, `AR`, `RM` (default `rm -f`) and more. With only `app: app.o` written, make already knows how to build `app.o` from `app.c` and link it. `make -p` prints this database. `make -r` turns the built-in rules off, and `make -R` also turns the built-in variables off.

## Sources

- [GNU Make manual](https://www.gnu.org/software/make/manual/make.html)
- [GNU Make manual: Types of Prerequisites](https://www.gnu.org/software/make/manual/html_node/Prerequisite-Types.html)
- [GNU Make manual: Static Pattern Rules](https://www.gnu.org/software/make/manual/html_node/Static-Pattern.html)
- [GNU Make manual: Multiple Targets in a Rule](https://www.gnu.org/software/make/manual/html_node/Multiple-Targets.html)
- [GNU Make manual: Special Built-in Target Names](https://www.gnu.org/software/make/manual/html_node/Special-Targets.html)
- [GNU Make manual: The Two Flavors of Variables](https://www.gnu.org/software/make/manual/html_node/Flavors.html)
- [GNU Make manual: The origin Function](https://www.gnu.org/software/make/manual/html_node/Origin-Function.html)
- [GNU Make manual: How the MAKE Variable Works](https://www.gnu.org/software/make/manual/html_node/MAKE-Variable.html)
- [GNU Make manual: The eval Function](https://www.gnu.org/software/make/manual/html_node/Eval-Function.html)
- [GNU Make manual: Variables Used by Implicit Rules](https://www.gnu.org/software/make/manual/html_node/Implicit-Variables.html)
- [Peter Miller: Recursive Make Considered Harmful](https://aegis.sourceforge.net/auug97.pdf)
