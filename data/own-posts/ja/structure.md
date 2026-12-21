---
title: Control structure
genre: programming
---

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
