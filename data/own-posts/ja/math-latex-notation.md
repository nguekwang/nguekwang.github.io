---
title: 数式の LaTeX 記法 (画像の書き起こし)
genre: math
---

## 論理記号の LaTeX コマンド表 (`logical-signs-tex-c3515c58-b8c4-4a75-b771-a487bf92da29.md`)

> Source: `notes/images/Logical signs -TeX_C3515C58-B8C4-4A75-B771-A487BF92DA29.jpeg`

| 記号 | コマンド | 意味 |
| --- | --- | --- |
| ∧ | `\land`, `\wedge` | かつ, 論理積(and) |
| ・ | `\cdot` | かつ, 論理積(and) |
| & | `\&` | かつ, 論理積(and) |
| ∨ | `\lor`, `\vee` | または, 論理和(or) |
| + | `+` | または, 論理和(or) |
| ∥ | `\parallel` | または, 論理和(or) |
| ⊕ | `\oplus` | 排他的論理和(xor) |
| ⊻ | `\veebar` | 排他的論理和(xor) |

## 行列環境の LaTeX コマンド表 (`matrix-latex-d9430e78-c0a0-49b0-a98f-903bedea1c7b.md`)

> Source: `notes/images/Matrix -LaTeX_D9430E78-C0A0-49B0-A98F-903BEDEA1C7B.jpeg`

| 行列 | コマンド | 備考 |
| --- | --- | --- |
| 括弧なしの 2x2 (array) | `\begin{array}{cc} a & b \\ c & d \end{array}` | `{cc}` の c は center(中央揃え)を指す。他にも l (左揃え), r (右揃え)がある |
| 括弧なしの 2x2 (matrix) | `\begin{matrix} a & b \\ c & d \end{matrix}` | |
| 丸括弧の 2x2 | `\begin{pmatrix} a & b \\ c & d \end{pmatrix}` | |
| 角括弧の 2x2 | `\begin{bmatrix} a & b \\ c & d \end{bmatrix}` | |
| 波括弧の 2x2 | `\begin{Bmatrix} a & b \\ c & d \end{Bmatrix}` | |

## smallmatrix 環境 (LaTeX の記法表) (`matrix-latex-5825a001-f86c-47df-b57b-c3ef3e817f52.md`)

> Source: `notes/images/Matrix -LaTeX_5825A001-F86C-47DF-B57B-C3EF3E817F52.jpeg`

| 出力 | コード | 備考 |
| --- | --- | --- |
| 括弧なしの小さな 2x2 行列 | `\begin{smallmatrix} a & b \\ c & d \end{smallmatrix}` | |
| 丸括弧付きの小さな 2x2 行列 | `\bigl( \begin{smallmatrix} a & b \\ c & d \end{smallmatrix} \bigl)` | 文中で使う |

## vmatrix と Vmatrix (LaTeX の記法表) (`determinant-latex-bd64e467-9329-4fba-bd95-4d024ba6c1c0.md`)

> Source: `notes/images/Determinant -LaTeX_BD64E467-9329-4FBA-BD95-4D024BA6C1C0.jpeg`

| 出力 | コード | 用途 |
| --- | --- | --- |
| 縦棒1本で囲んだ 2x2 の行列 | `\begin{vmatrix} a & b \\ c & d \end{vmatrix}` | 行列式 |
| 縦棒2本で囲んだ 2x2 の行列 | `\begin{Vmatrix} a & b \\ c & d \end{Vmatrix}` | (同表内、用途欄は空) |

> 右欄の「行列式」はリンクとして表示されている。

## プライムとドットによる微分表記 (LaTeX コマンド表) (`differential-tex-untitled.md`)

> Source: `notes/images/Differential -TeX_Untitled.png`
>
> 原表では円記号で表示されるが、いずれもバックスラッシュである。

| 記号 | コマンド |
| --- | --- |
| f'(x) | `f'(x)` |
| f'(x) | `f^{\prime}(x)` |
| f'''(x) | `f^{\prime\prime\prime}(x)` |
| f^(n)(x) | `f^{(n)}(x)` |
| a に点1つ | `\dot{a}` |
| a に点2つ | `\ddot{a}` |
| a に点3つ | `\dddot{a}` |
| a に点4つ | `\ddddot{a}` |

## 常微分の記法 (LaTeX コマンド表) (`differential-tex-untitled-1.md`)

> Source: `notes/images/Differential -TeX_Untitled 1.png`
>
> 原表では円記号で表示されるが、いずれもバックスラッシュである。

| 記号 | コマンド | physicsパッケージ |
| --- | --- | --- |
| d/dx | `d/dx` | `\dv*{x}` |
| df/dx | `df/dx` | `\dv*{f}{x}` |
| d/dx (分数) | `\frac{d}{dx}` | `\dv{x}` |
| df/dx (分数) | `\frac{df}{dx}` | `\dv{f}{x}` |
| d^n f/dx^n | `\frac{d^nf}{dx^n}` | `\dv[n]{f}{x}` |
| d/dx ( ) | `\frac{d}{dx}\left(...\right)` | `\dv{x}(...)` |
| d/dx (立体d) | `\mathrm{d}/\mathrm{d}x` | `\dv*{x}` |
| df/dx (立体d) | `\mathrm{d}f/\mathrm{d}x` | `\dv*{f}{x}` |
| d/dx (立体d、分数) | `\frac{\mathrm{d}}{\mathrm{d}x}` | `\dv{x}` |
| df/dx (立体d、分数) | `\frac{\mathrm{d}f}{\mathrm{d}x}` | `\dv{f}{x}` |
| d^n f/dx^n (立体d) | `\frac{\mathrm{d}^nf}{\mathrm{d}x^n}` | `\dv[n]{f}{x}` |
| d/dx ( ) (立体d) | `\frac{\mathrm{d}}{\mathrm{d}x}\left(...\right)` | `\dv{x}(...)` |

## 偏微分の記法 (LaTeX コマンド表) (`differential-tex-untitled-3.md`)

> Source: `notes/images/Differential -TeX_Untitled 3.png`
>
> 原表では円記号で表示されるが、いずれもバックスラッシュである。

| 記号 | コマンド | physicsパッケージ |
| --- | --- | --- |
| ∂/∂x | `\partial/\partial x` | `\pdv*{x}` |
| ∂f/∂x | `\partial f/\partial x` | `\pdv*{f}{x}` |
| ∂/∂x (分数) | `\frac{\partial}{\partial x}` | `\pdv{x}` |
| ∂f/∂x (分数) | `\frac{\partial f}{\partial x}` | `\pdv{f}{x}` |
| ∂^n f/∂x^n | `\frac{\partial^n f}{\partial x^n}` | `\pdv[n]{f}{x}` |
| ∂^2/∂x∂y | `\frac{\partial^2}{\partial x\partial y}` | `\pdv{}{x}{y}` |
| ∂^2 f/∂x∂y | `\frac{\partial^2 f}{\partial x\partial y}` | `\pdv{f}{x}{y}` |
| ∂/∂x ( ) | `\frac{\partial}{\partial x}\left(...\right)` | `\pdv{x}(...)` |

## 偏微分の略記 (LaTeX コマンド表) (`differential-tex-untitled-2.md`)

> Source: `notes/images/Differential -TeX_Untitled 2.png`

| 記号 | コマンド |
| --- | --- |
| f_x | `f_x` |
| f_xy | `f_{xy}` |
| ∂_x f | `\partial_x f` |

## `integral-tex.md`

### 積分記号の一覧 (LaTeX コマンド表)

> Source: `notes/images/Integral -TeX_Untitled.png`
>
> 原表では円記号で表示されるが、いずれもバックスラッシュである。

| コマンド | 意味 |
| --- | --- |
| `\int` | 積分 |
| `\iint` | 2重積分 |
| `\iiint` | 3重積分 |
| `\iiiint` | 4重積分 |
| `\oint` | 周回積分 |
| `\smallint` | 小さな積分 |
| `\idotsint` | 多重積分 |
| `\int\dotsi` | 多重積分 |

> 表はディスプレイスタイルとテキストスタイルの2列で出力を示す。


---

### 積分区間の記法 (LaTeX コマンド表)

> Source: `notes/images/Integral -TeX_Untitled 1.png`
>
> 原表では円記号で表示されるが、いずれもバックスラッシュである。

| 出力 | コマンド |
| --- | --- |
| 0 から ∞ までの積分 | `\int_0^\infty` |
| R 上の積分 | `\int_{\mathbb{R}}` |
| A_1 上の2重積分 | `\iint_{A_1}` |
| C 上の周回積分 | `\oint_C` |
| x_1 から y_1、x_2 から y_2 ... の多重積分 | `\int_{x_1}^{y_1}\int_{x_2}^{y_2}\dotsi` |
| 積分記号の上下に 0 と ∞ | `\int\limits_0^\infty` |
| A_1 上の3重積分(上下添え字) | `\iiint\limits_{A_1}` |

> 表はディスプレイスタイルとテキストスタイルの2列で出力を示す。


---

### limits コマンドの説明 (LaTeX)

> Source: `notes/images/Integral -TeX_Untitled 2.png`

添え字を ∫_a^b ではなく、積分記号の上下につけるには、`\limits` コマンドを付与します。


---

### 定積分と微小量 dx の記法 (LaTeX コマンド表)

> Source: `notes/images/Integral -TeX_Untitled 3.png`
>
> 原表では円記号で表示されるが、いずれもバックスラッシュである。

| 出力 | コマンド | physicsパッケージ |
| --- | --- | --- |
| ∫_a^b f(x)dx (詰めて組む) | `\int_a^b f(x)dx` | |
| ∫_a^b f(x) dx (空きを入れる) | `\int_a^b f(x)\, dx` | |
| ∫_a^b f(x)dx (d を立体) | `\int_a^b f(x)\mathrm{d}x` | `\int_a^b f(x)\dd x` |
| ∫_a^b f(x) dx (d を立体、空きを入れる) | `\int_a^b f(x)\,\mathrm{d}x` | `\int_a^b f(x)\dd{x}` |


---

### 重積分と多重積分の記法 (LaTeX コマンド表)

> Source: `notes/images/Integral -TeX_Untitled 4.png`
>
> 原表では円記号で表示されるが、いずれもバックスラッシュである。

| 出力 | コマンド | physicsパッケージ |
| --- | --- | --- |
| ∬f(x,y)dxdy | `\iint f(x,y)dxdy` | |
| ∬f(x,y) dxdy | `\iint f(x,y)\,dxdy` | |
| ∬f(x,y) dx dy | `\iint f(x,y)\,dx\,dy` | |
| ∬f(x,y)dxdy (d を立体) | `\iint f(x,y)\mathrm{d}x\mathrm{d}y` | `\iint f(x,y)\dd x\dd y` |
| ∬f(x,y) dxdy (d を立体、空きを入れる) | `\iint f(x,y)\,\mathrm{d}x\mathrm{d}y` | |
| ∬f(x,y) dx dy (d を立体、空きを入れる) | `\iint f(x,y)\,\mathrm{d}x\,\mathrm{d}y` | `\iint f(x,y)\dd[x]\dd[y]` |
| ∫...∫f(x_1,...,x_n)dx_1...dx_n | `\idotsint f(x_1,\dots, x_n) dx_1\dots dx_n` | |
| ∫...∫f(x_1,...,x_n) dx_1...dx_n | `\idotsint f(x_1, \dots, x_n)\,dx_1\dots dx_n` | |
| ∫...∫f(x_1,...,x_n)dx_1...dx_n (d を立体) | `\idotsint f(x_1, \dots, x_n)\mathrm{d}x_1\dots\mathrm{d}x_n` | |
| ∫...∫f(x_1,...,x_n) dx_1...dx_n (d を立体、空きを入れる) | `\idotsint f(x_1, \dots, x_n)\,\mathrm{d}x_1\dots\mathrm{d}x_n` | |
