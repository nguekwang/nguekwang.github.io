---
title: ECMAScript
genre: programming
---

ECMAScript is the standardized core of the JavaScript language. It defines the syntax, the type system, and the built-in objects, independent of any host. A browser adds the Web APIs in `../web-api/`; a server adds the Node.js APIs in `es-tools/node-js/`. This directory covers the language itself.

## Topics

The axis is the part of the language each subdirectory describes, ordered from the values a program holds to the tools that run it.

| Path | Topic |
| --- | --- |
| `data/` | How values and collections are declared and evaluated |
| `data-type/` | The type system: primitive types and objects |
| `operator/` | Operators, their precedence, and associativity |
| `structure/` | Control flow: sequence, branching, iteration, exceptions |
| `json/` | JSON notation |
| `sync-async/` | Synchronous and asynchronous execution on the main thread |
| `es-tools/` | The runtime and tooling around the language: Node.js, Bun, Vanilla.js |
| `external/` | External references: language history, documentation, web frameworks |
| `verb/` | Operator reference material |

## Syntax notes

Single-file notes on language syntax sit at this level.

| File | Topic |
| --- | --- |
| `stx-identifier.md` | Identifiers and naming |
| `stx-data-type.md`, `stx-n-datatype.md` | Type syntax |
| `stx-operator.md` | Operator syntax |
| `stx-method.md` | Method syntax |
| `stx-scope.md` | Scope: global, script, function, block, module |
| `orthographic-rules.md` | Orthographic rules |
| `pkg-module.md`, `pkg-importion.md` | Modules, import, and export |
| `es-api.md` | The three API surfaces: ECMAScript, Web, and Node.js |
| `typescript.md` | TypeScript, the typed superset |

## Note

`reorganize-docs-issue.md` is a standing proposal to refactor this subtree further. It predates the current layout and is kept as a record.
