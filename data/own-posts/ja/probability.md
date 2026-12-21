---
title: Probability
genre: math
---

# Combinatorics

Combinatorics is a branch of mathematics dealing with the study of finite or countable discrete structures. It encompasses a variety of topics and techniques used to solve problems related to counting, arrangement, and combination of objects. Here are some key concepts and areas within combinatorics:

### Counting Principles

1. **Basic Counting Principle**: If one event can occur in $m$ ways and a second event can occur independently of the first in $n$ ways, then the two events can occur in $m \times n$ ways.
2. **Permutations**: Arrangements of objects where order matters. For \(n\) distinct objects, the number of permutations is $n!$ (n factorial).
3. **Combinations**: Selections of objects where order does not matter. The number of ways to choose \(k\) objects from \(n\) without regard to order is given by the binomial coefficient $(\binom{n}{k} = \frac{n!}{k!(n-k)!})$.

### Advanced Counting Techniques

1. **Pigeonhole Principle**: If \(n\) items are put into \(m\) containers, with \(n > m\), then at least one container must contain more than one item.
2. **Inclusion-Exclusion Principle**: A method to calculate the cardinality of the union of multiple sets by including the sizes of the sets and excluding the sizes of the intersections.
3. **Generating Functions**: Algebraic expressions (often power series) used to encode sequences and solve recurrence relations.

### Graph Theory

1. **Graphs**: Structures used to model pairwise relations between objects. A graph consists of vertices (nodes) and edges (lines connecting the nodes).
2. **Trees**: A special type of graph that is connected and acyclic. Used in data structures and algorithms.
3. **Planar Graphs**: Graphs that can be drawn on a plane without any edges crossing.

### Combinatorial Designs

1. **Block Designs**: Arrangements of elements into subsets (blocks) such that certain balance properties are satisfied.
2. **Latin Squares**: An \(n \times n\) array filled with \(n\) different symbols, each occurring exactly once in each row and column.

### Applications of Combinatorics

1. **Coding Theory**: Designing error-correcting codes to ensure data integrity in digital communications.
2. **Cryptography**: Creating secure communication protocols.
3. **Optimization**: Solving problems in operations research, such as the traveling salesman problem and network flow problems.

### Famous Problems in Combinatorics

1. **The Four Color Theorem**: Every planar map can be colored with at most four colors such that no two adjacent regions share the same color.
2. **Ramsey Theory**: Studies conditions under which order must appear in large enough structures.
3. **Erdős–Ko–Rado Theorem**: Concerns the maximum size of a family of subsets of a finite set such that every two subsets intersect.

Combinatorics is a vast and rich field with connections to many other areas of mathematics and science. It provides powerful tools and techniques for solving a wide range of problems.

つまり$E(X)$と$V(X)$は並列ではなく、E(X)の方が重要なデータである。実際に$V(X)$には$E(X)$を2つの意味で用いる（）。

$E(X)$の例

$V(X)$の例

# Two fundamental concepts of probability

以下のどちらの解釈でも、確率の値を一意に定めることはできない。

## Frequentism

繰り返しが可能な試行の結果。無限回試行する必要がある（不可能）

## Bayesian

- 全ての確率分布関数において、分散・期待値・関数を出せるように！
    
    **分散の導出の大枠**
    
    **期待値の導出の大枠**
    
    **関数の導出の大枠**
    
    x-axisとy-axisが何を表すかは押さえておく。そこからどういう関数か考えたら導出できる。
    

### 1 Bernoulli Distribution

The PMF (Probability Mass Function) represents the probability of an event occurring in a single trial.

### 2 Binomial Distribution

The PMF (Probability Mass Function) represents the probability of an event occurring $k$ times in $n$ trials.

$$
f(x) = {1 \over \sqrt{2\pi}} \exp\left( -{x^2 \over 2} \right)
$$

# Probability=f(Probability distribution, random variable)

確率論は、この関係と、このequationの構成要素3つで成り立っている。

どちらも、「確率は0以上である」「確率は全てを足すと1になる」という意味。

1. Graph
    1. X-axis
    2. Y-axis
2. Expectation(Mean)
3. Variance, Standard deviation $\sigma$

|  | **Discrete** | **Continuous** |
| --- | --- | --- |
| Probability | $p_{k}$ | $P(a\leq X \leq b)=\int _{a}^{b}f(x)dx$ |
| PDF | 確率変数と確率の対応表として与えられる
PMF(Probability mass ) | 関数によって与えられる
PDF/PCF |
| Probability value | とりうるvariableひとつひとつに確率が対応しているvariable
$x_{k}$ | 0.0000…から1.0000…の間の全ての実数から選択した範囲$X$
$a\leq X \leq b$ |

|  | **Discrete** | **Continuous** |
| --- | --- | --- |
| X-axis | $x_{k}$ | $x$ |
| Y-axis | $p_{k}$ | $f(x)$ |

|  | **Discrete** | **Continuous** |
| --- | --- | --- |
| Expected value $E(X)$ | $\sum\limits^{n}_{1} x_{k}\times p_{k}$ | $\int^{\infty}_{\infty}xf(x)dx$ |
| Media $\mu$ | $\frac{1}{n}\sum\limits_{1}^{n}p_{k}$ | $\mu = E(X)$ |
| Variance $V(X)$  | $\sum\limits_{i=1}^{N}(x_{i}-\mu)^{2}\times p_{k}$ | $\int^{\infty}_{-\infty}(x-\mu)^{2}f(x)dx$ |
| 標準偏差 $\sigma$ | $\sqrt{V(X)}$ | $\sqrt{V(X)}$ |

## Discrete

1. $p_{k}\geq0$ 
2. $\sum ^{n}_{1}p_{k}=1$(This indicates that this is a PMF(Probability Mass Function))

<aside>
<img src="https://www.notion.so/icons/sun_lightgray.svg" alt="https://www.notion.so/icons/sun_lightgray.svg" width="40px" /> 全ての$k$に関して、$p_{k}\leq 1$

</aside>

## Continuous

1. $f(x) \geq 0$
2. $\int ^{\infty}_{-\infty}f(x)dx=1$
    - 但し、以下を満たす。
        
        
        $f(x)=\begin{cases}
        1 & (0 \leq x \leq 1) \\
        0 & (-\infty<x<0,1<x<+\infty) \\
        \end{cases}$
        

<aside>
<img src="https://www.notion.so/icons/sun_lightgray.svg" alt="https://www.notion.so/icons/sun_lightgray.svg" width="40px" /> 全ての$a, b$に関して、$\int\limits_{a}^{b}$$f(x)dx\leq1$

</aside>

- CDF(Cumulative Distribution Function)
    
    DEF: CDFは、関数$F$である。 $F(x)=P(X\geq x)=\int ^{x}_{-\infty}f(t)dt$
    
    - Theorem
        1. $a \leq b$ の時、$F(a)\leq F(b)$
        2. $F(–\infty)=0, F(+\infty)=1$
        3. $P(a\leq X \leq b)=F(b)-F(a)$
        4. CDF(Cumulative Density Function)を微分したらPDF(Probability Density Function)が出る。

`![Screenshot 2024-08-06 at 7.50.19.png](../images/probability-screenshot-2024-08-06-at-7-50-19.png)`

|  | Discrete | Continuous |
| --- | --- | --- |
|  | Binomial | Normal |
|  | Geometric | Exponential |
|  | Negative binomial | Gamma |
- Bernoulli distribution
- Binomial distribution
- Normal distribution
- Standard normal distribution
- Chi-squared distribution
- t-distribution
- F-distribution
- 

また、まずは定性的な記述を簡潔に行い、後に数式とその変形を用いた厳密な記述を行う。

## 定性的記述

**Bernoulli分布**

1回のtrialである事象が現れる確率を表すPMF(確率質量関数)である。

**二項分布**

$n$回のtrialである事象がk回現れる確率を表すPMF(確率質量関数)である。

正規分布

## Quantitive distribution (mathematical explanation and equation derivation)

説明の一貫性を持たせるため、Bernoulli分布と二項分布から説明を始める。その二つを含め、以下の順で確率分布が拡張・制約の追加をされるという体で議論を展開する。

The Probability Density Function (PDF) is used in continuous probability distributions, describing the likelihood of a random variable to take on a given value. On the other hand, the Probability Mass Function (PMF) is used in discrete probability distributions, giving the probability that a discrete random variable is exactly equal to some value.

Probability mass function

the Bernoulli distribution deals with the probability of success in a single trial, whereas the binomial distribution deals with the number of successes in multiple independent trials

Bernoulli distribution -> Binomial distribution -> Nomial distro -> $\chi^{2}$distro -> $t$distro -> $F$distro








random variable:起こり得る事象に変数を割り当てたもの

Bernoulli_結果が2つしかない(失敗or成功)


$$
n回のBernoulli試行をしてx回(x\in\mathbb{N},0\leqq x\leqq n)\\ 成功率p\\ とすると\\ 確率関数f(x)は\\ f(x)=\left\{\begin{matrix}{}_nC_x\cdot p^x(1-p)^{n-x}&(x\in\mathbb{Z},x\geqq0)\\0&(x\ne0,1,...,n)\end{matrix}\right.\\確率分布(確率変数と確率の対応)は、nとpによって一意に決まる。\\二項分布B(n,p)という。
$$

---

# binomial_distribution

$$
P(n, p)
$$

`![1000004793.png](../images/binomial-distribution-1000004793.png)`

---

# Binomial to Normal

# Binomial

## 0 Let $Bin(2n, \frac{1}{2})$

- How to write TeX of matrix
    
    $\text{Matrix of } m \times n
    \begin{pmatrix}
    a_{11} & a_{12} & \cdots & a_{1n} \\
    a_{21} & a_{22} & \cdots & a_{2n} \\
    \vdots & \vdots & \ddots & \vdots \\
    a_{m1} & a_{m2} & \cdots & a_{mn}
    \end{pmatrix}$
    

### Function

- Why $(\frac{1}{2})^{2n}$?
    
    この式において、確率 $\frac{1}{2}$の累乗が2n乗になっている理由は、二項分布 $Bin(2n, \frac{1}{2})$ の一般的な形を理解することで説明できます。
    
    二項分布 $Bin(2n, \frac{1}{2})$ は、独立した \(2n\) 回の試行でそれぞれの成功確率が \(\frac{1}{2}\) の場合の成功の回数 \(k\) の分布です。
    
    この分布の確率質量関数（PMF）は次のように表されます：
    $P(X = k) = \binom{2n}{k} \left(\frac{1}{2}\right)^k \left(\frac{1}{2}\right)^{2n-k}$
    
    これを簡略化すると：
    
    $P(X = k) = \binom{2n}{k} \left(\frac{1}{2}\right)^{2n}$
    
    ここで、 $\left(\frac{1}{2}\right)^{2n}$は2n回の試行すべてが考慮されているため、すべての試行に対する成功と失敗の確率が含まれていることを表しています。従って、 $\left(\frac{1}{2}\right)$の累乗が $2n$乗になっているのです。
    

$$
P(X=k)=\begin{pmatrix}2n\\k\end{pmatrix}(\frac{1}{2})^{2n}\\ \text{where }k=0,1,2,\cdots,2n
$$

## 1 Make it continuous

$$
f(x)=\begin{pmatrix}2n\\n+k\end{pmatrix}\begin{pmatrix}\frac{1}{2}\end{pmatrix}^{2n}
\\{}\\
\text{when }\\{}k-\frac{1}{2}<x\le k+\frac{1}{2}\\k=-n,-n+1,\cdots,n-1,n
$$

ここで、$x$を標準化する。

## 2 Standardization(わる、ひく)

$$
V(X)=\frac{n}{2}\\{}\\ \sigma=\sqrt{\frac{n}{2}}
$$

### $V(X)$が1となるように変数を標準偏差で割る

### とはいえ合計面積1はキープする

$$
-\frac{\sqrt{2}}{\sqrt{n}}\begin{pmatrix}n+\frac{1}{2}\end{pmatrix}<x\le\frac{\sqrt{2}}{\sqrt{n}}\begin{pmatrix}n+\frac{1}{2}\end{pmatrix}
$$

$$
x = \frac{X - n}{\sqrt{\frac{n}{2}}}
$$

$x$の値が特定の範囲内にあるとき、その範囲に対応する$k$ の値が必ず存在します。

$$
-\frac{\sqrt{2}}{\sqrt{n}}\begin{pmatrix}n+\frac{1}{2}\end{pmatrix}<x\le\frac{\sqrt{2}}{\sqrt{n}}\begin{pmatrix}n+\frac{1}{2}\end{pmatrix}
$$

<aside>
<img src="https://www.notion.so/icons/language_lightgray.svg" alt="https://www.notion.so/icons/language_lightgray.svg" width="40px" /> **Standardization**

$x$軸に関して、平均を引いて標準偏差で割ることで、データを標準正規分布に従わせる操作。

これにより、二項分布の平均が0、分散が1となるように変換され、正規分布と比較しやすくなります。

</aside>

## $E(X)$$k$の全ての値から$n$を引く

左にnだけずらして、真ん中に向かって$\sqrt{\frac{n}{2}}$狭める

(0を中心に取り直す)

$$
P(X=k)=\begin{pmatrix}2n\\k\end{pmatrix}(\frac{1}{2})^{2n}\\ \text{where }k=-n,-n+1,\cdots,-1,0,1,\cdots,n-1,n
$$

## 3 $\lim\limits_{n\to \infty}$

# Standardized binomial

なぜ標準化？$n->\infty$しても、最大値が$0$になるから。

階段上の連続関数（微分不可能）

# Normal

---

# geometric_distribution

ベルヌーイ試行で、初めて成功するまでの試行回数Xが従う確率分布

---

# Normal Distribution(Gaussian Distribution)

# 

|  | 正規分布 | 標準正規分布 |
| --- | --- | --- |
| 確率密度関数 |  |  |
| 累積分布関数 |  |  |

---

# Normal to Chi-square

The derivation of the probability density function (PDF) for the chi-square distribution can be approached through several methods. Here is a concise derivation for a chi-square distribution with $k$ degrees of freedom:

### Derivation for One Degree of Freedom

1. **Start with a Standard Normal Distribution:**
Let $X$ be a random variable with a standard normal distribution, $X \sim N(0, 1)$. The PDF of $X$ is:
    
    $$
    \varphi(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}
    $$
    
2. **Transformation to Chi-Square Distribution:**
Define $Y = X^2$. We need to find the PDF of $Y$. The cumulative distribution function (CDF) of $Y$ is:
    
    $$
    F_Y(y) = P(Y \leq y) = P(X^2 \leq y) = P(-\sqrt{y} \leq X \leq \sqrt{y})
    $$
    
    The PDF of $Y$ is the derivative of its CDF:
    
    $$
    f_Y(y) = \frac{d}{dy} F_Y(y) = \frac{d}{dy} \left( \int_{-\sqrt{y}}^{\sqrt{y}} \varphi(x) \, dx \right)
    $$
    
    By symmetry and properties of the normal distribution:
    
    $$
    f_Y(y) = \frac{d}{dy} \left( 2 \int_{0}^{\sqrt{y}} \frac{1}{\sqrt{2\pi}} e^{-x^2/2} \, dx \right)
    $$
    
    Using the chain rule:
    
    $$
    f_Y(y) = 2 \cdot \frac{1}{\sqrt{2\pi}} e^{-y/2} \cdot \frac{1}{2\sqrt{y}} = \frac{1}{\sqrt{2\pi y}} e^{-y/2}
    
    $$
    

### Generalization for $k$ Degrees of Freedom

1. **Sum of Squared Standard Normal Variables:**
Let $X_1, X_2, \ldots, X_k$ be independent standard normal random variables. Define:
    
    $$
    Y = \sum_{i=1}^{k} X_i^2
    $$
    
    This is a chi-square distribution with $k$ degrees of freedom, $Y \sim \chi^2(k)$.
    
2. **PDF of Chi-Square Distribution:**
The PDF of $Y$ is given by:
    
    $$
    f_Y(y) = \frac{1}{2^{k/2} \Gamma(k/2)} y^{k/2-1} e^{-y/2}
    $$
    
    where $\Gamma$ is the Gamma function.
    

Citations:
[1] [https://en.wikipedia.org/wiki/Proofs_related_to_chi-squared_distribution](https://en.wikipedia.org/wiki/Proofs_related_to_chi-squared_distribution)
[2] [https://statproofbook.github.io/P/chi2-pdf.html](https://statproofbook.github.io/P/chi2-pdf.html)
[3] [https://math.stackexchange.com/questions/71537/derivation-of-chi-squared-pdf-with-one-degree-of-freedom-from-normal-distributio](https://math.stackexchange.com/questions/71537/derivation-of-chi-squared-pdf-with-one-degree-of-freedom-from-normal-distributio)
[4] [https://www.westga.edu/academics/research/vrc/assets/docs/ChiSquareTest_LectureNotes.pdf](https://www.westga.edu/academics/research/vrc/assets/docs/ChiSquareTest_LectureNotes.pdf)
[5] [https://www.researchgate.net/publication/335206303_Chi-Square_Distribution_New_Derivations_and_Environmental_Application](https://www.researchgate.net/publication/335206303_Chi-Square_Distribution_New_Derivations_and_Environmental_Application)
