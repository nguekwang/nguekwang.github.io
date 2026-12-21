---
title: Calculus
genre: math
---

## Limit
> 離散は級数、連続は関数。
- 関数の極限とε-δ論法
- 数列の極限とε-N論法
- Limit of two-variable functions

### Limit of each function
- 三角関数の極限
- 指数対数関数の極限


## Differential

### Basic Differential
- 商の微分・積の微分・合成関数の微分・指数関数の微分・対数関数の微分・三角関数の微分
- 微分係数と導関数の定義式
- ネイピア数eの意味。これをはっきりさせることで、指数関数・対数関数の4つの性質を導ける。
- 微分係数の定義式は不定形。そのため、ある極限値に収束しないこともある。その場合は微分係数はない、と書く。
- 指数関数y=a^xのx=0に於ける微分係数は

### Derivative

導関数とは、ある関数を微分して得た関数のこと。
その関数に収束するかしっかり確かめる必要はある。
Δでなくdを使ったら、向きを表すベクトルのようになる。

微分を、指数関数の微分を用いず、手計算で行うとどうなるだろうか。いろんな関数で試してみたい。

微分する、には2つ意味がある。

1. y=f(x)の導関数を求める->oで微分する（結果：）
    
    y=f(x)
    
    dydx=f′(x)
    
    dydx=f′(x)
    
2. y=f(x)の（両辺の）微小変化を求める（結果：）
    
    y=f(x)
    
    dy=f′(x)dx
    
    dy=f′(x)dx
    

図形的には、傾き自体も関数になる、ということ。

線形性を持つ。

Linearityの項目参照。

加法性・斉次性

和と積がそのままというかなんというか。

- (sin x)’


 複数の関数を操作した関数(積関数, 商関数, 合成関数)の微分、大雑把な導出時々復習。

≃は「だいたい等しい」を意味する

#### Higher Differential

2階微分は、曲線の曲がり具合を表すものだ。

#### Differential calculus of multi-variable functions

#### Deferential calculus & its application

微分係数と導関数

微分計算

ロピタルの定理と関数の極限

微分法と関数のグラフ

テイラー展開・マクローリン展開

### Differential calculus of multi-variable functions
#### Partial Differential







## Integral

### Integral calculus & its application



# Integral of multiple-variable functions








# Untitled


# Composed Function

合成関数

`![5C5C544B-8B5D-4829-A868-3C6D53A4BB43.png](../images/composed-function-5-c5-c544-b-8-b5-d-4829-a868-3-c6-d53-a4-bb43.png)`

u=x^2+3x+1と置く。

ここで、あえてdu/dxを出しておく。

次に、dy/duを出そうとすると、都合よく約分でき、

dy/dxを出すこととなり、

となる。つまりdy/du=2u+3であるから、dy/dx=(dy/du)(du/dx)より、

dy/dx=(2u+3)(2x+3)

を得る。

u=x^2+3x+1より、結局、

dy/dx=(2x^2+9x+9)(2x+3)

となる。

離散は連続に包括される

- Applied Analysis

- Vector Analysis
- Differential equation
- 楕円型偏微分方程式
- 双曲型偏微分方程式
- 放物型偏微分方程式

---

# Definite Integral

## Def- indefinite integral

### 原始関数の定義

F’(x)=f(x)を満たすF(x)をf(x)の原始関数と呼ぶ。

- 原始関数の性質
    
    原始関数は無限に存在する。
    
    しかし、全て定数が異なるだけだ。
    

f(x)の不定積分と定義する。

この時のf(x)を被積分関数と呼ぶ。

### 不定積分の定義

- 前提
    
    任意の原始関数を1つ選び、それをF(x)とおく。
    
    つまり、F(x)には既に定数が含まれているかもしれない。
    

F(x)に積分定数Cをたしたもの

**F(x)+C**

を、

関数f(x)の不定積分と定義する。

また、この時のf(x)を被積分関数と定義する。

## definition by Riemann sum

---

# Indefinite Integral

これが微分の逆。

原始関数は無数にある。


ただ、違いは定数項だけ。

---

# grad, div, rot

gradi


# Nabla symbol

偏微分作用素

をベクトルとする。

$$
\nabla = \partial / \partial x_k(k=1,...n)
$$
