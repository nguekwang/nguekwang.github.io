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
