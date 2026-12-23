---
title: Algebra
genre: math
---

対称性・演算のもとでの不変性

同一視と商

抽象から具体へ、何もない所から構造を入れていく。

集合と演算のセット。

数字の代わりに文字を使って方程式の解法を研究する。

[公理](https://ja.wikipedia.org/wiki/%E5%85%AC%E7%90%86)的に定義される[代数的構造](https://ja.wikipedia.org/wiki/%E4%BB%A3%E6%95%B0%E7%9A%84%E6%A7%8B%E9%80%A0)に関する[数学](https://ja.wikipedia.org/wiki/%E6%95%B0%E5%AD%A6)の研究の総称

## Group Theory

集合 *G* 上に以下のような二項演算が定義されている。

$$
GxG∋(a,b)|->ab∈G
$$

## 1.1 Semigroup

Def: **Associative property** is the following property.

$$
a,b,b\in{}G\Longrightarrow(ab)c=a(bc)
$$

Set which meets 1.1, is **Semigroup**.

- Ex.

## 1.2 Monoid

---

<aside>
Def: **Unit** is the e. If **Unit** exists, the condition is met.

</aside>

$$
\exists{}e\in{}G,\forall{}a\in{}G,ae=ea=a
$$

<aside>
Set which meets 1.1, 1.2 is **Monoid**.

- Ex.
</aside>

## 1.3 Group

---

<aside>
Def: **Inverse** is the $a^{-1}$.

</aside>

$$
\forall{}a\in{}G,\exists{}a^{-1}\in{}G,aa^{-1}=a^{-1}a=e
$$

<aside>
Set which meets 1.1, 1.2, 1.3 is **Group**.

- Ex.
    
    
</aside>

## 1.4 Commutative group(Abelian group, Additive group)

---

$$
a,b\in{}G\Longrightarrow{}ab=ba
$$

<aside>
Set which meets 1.1, 1.2, 1.3, 1.4  is **Commutative group**.

</aside>

- Ex.
    
    

## 1.5 Properties of Group

---

1. **Unit** *a* is unique.
2. $\forall{}a\in{}G$,  the **inverse** is unique.
3. $\forall{}a,b\in{}G,(ab)^{-1}b^{-1}a^{-1}$
4. $\forall{}a\in{}G,(ab)^{-1}=a$
5. $\forall{}a,b\in{}G,\\\quad1.\quad{}ab=e\quad\Longrightarrow{}\quad{}b=a^{-1}\\\quad{}2.\quad{}ba=e\quad{}\Longrightarrow{}\quad{}b=a^{-1}$


現代の代数学はその研究範囲を大きく、[半群](https://ja.wikipedia.org/wiki/%E5%8D%8A%E7%BE%A4)・[群](https://ja.wikipedia.org/wiki/%E7%BE%A4%E8%AB%96)・[環](https://ja.wikipedia.org/wiki/%E7%92%B0%E8%AB%96)・[多元環](https://ja.wikipedia.org/wiki/%E5%A4%9A%E5%85%83%E7%92%B0)（代数）・[体](https://ja.wikipedia.org/wiki/%E5%8F%AF%E6%8F%9B%E4%BD%93)・[束](https://ja.wikipedia.org/wiki/%E6%9D%9F_(%E6%9D%9F%E8%AB%96))などの[代数系](https://ja.wikipedia.org/wiki/%E4%BB%A3%E6%95%B0%E7%B3%BB)を研究する学問（[抽象代数学](https://ja.wikipedia.org/wiki/%E6%8A%BD%E8%B1%A1%E4%BB%A3%E6%95%B0%E5%AD%A6)）となった。

[代数系](https://informatics.sist.ac.jp/suganuma/kougi/other_lecture/SE/math/algebraic/algebraic.htm)

<aside>
 群、環、体…は、ある性質を持った集合。どんどん制限するルールが高くなる、イメージ？

</aside>




---

演算+と·が定義され

(1)から(4)を満たすとき, Aを環といい, さらに(5)

も満たすとき可換環

(1) A は + に関して可換群になる. つまり,

1. (1-1) a+(b+c)=(a+b)+c (∀a,b,c∈A). (加法の結合法則).
2. (1-2) + について次を満たす元 0A がある.
    
    a+0A =0A +a=a (∀a∈A).
    
    0A を A の零元という.
    
3. (1-3) 任意の a ∈ A に対して,
    
    a + b = b + a = 0Aを満たす b ∈ A が存在する. このような元 b を a の加法的逆元といい, (−a) で表す.
    
4. (1-4) a+b=b+a (∀a,b∈A). (加法の可換性)

(2) a·(b·c)=(a·b)·c (∀a,b,c∈A) (乗法の結合法則). (3) 分配法則が成り立つ. つまり,

(3-1) a·(b+c)=a·b+a·c (∀a,b,c∈A). (3-2) (b+c)·a=b·a+c·a (∀a,b,c∈A).

1. (4) · に関して次を満たす 1A ∈ A が存在する.a·1A =1A ·a=a (∀a∈A).
    
    1A を A の単位元という.
    
2. (5) a·b=b·a (∀a,b∈A). (乗法の可換性)

整数全体の集合や複素係数多項式全体の集合などが代表的な環の例です。

今回は、環の定義や「環であること」の証明の仕方について具体例を交えながら解説します。また、環の基本的な性質についても紹介します。複素数の世界において、

(−1)x(−1)=1

が成り立ちますが、これは一般的な環上でも成り立つ性質です。

環の定義からこのような性質がどのように導かれるかみます。

ユークリッド

ドメイン

規約元

素元

UFD: 

単行イデアル

[**可換環**](https://ja.wikipedia.org/wiki/%E5%8F%AF%E6%8F%9B%E7%92%B0) ⊃  [**整域**](https://ja.wikipedia.org/wiki/%E6%95%B4%E5%9F%9F) ⊃ [**整閉整域**](https://ja.wikipedia.org/wiki/%E6%95%B4%E9%96%89%E6%95%B4%E5%9F%9F) ⊃ [**一意分解整域**](https://ja.wikipedia.org/wiki/%E4%B8%80%E6%84%8F%E5%88%86%E8%A7%A3%E6%95%B4%E5%9F%9F) ⊃ [**主イデアル整域**](https://ja.wikipedia.org/wiki/%E4%B8%BB%E3%82%A4%E3%83%87%E3%82%A2%E3%83%AB%E6%95%B4%E5%9F%9F) ⊃ [**ユークリッド整域**](https://ja.wikipedia.org/wiki/%E3%83%A6%E3%83%BC%E3%82%AF%E3%83%AA%E3%83%83%E3%83%89%E6%95%B4%E5%9F%9F) ⊃ [**体**](https://ja.wikipedia.org/wiki/%E5%8F%AF%E6%8F%9B%E4%BD%93) ⊃ [**有限体**](https://ja.wikipedia.org/wiki/%E6%9C%89%E9%99%90%E4%BD%93)

PID

Prop.

$\mathbb{R}:PID$

複素係数多項式（Complex Coefficient Polynomial）

係数が複素数である多項式のことを指します。一般的な多項式は、実数の係数を持つものが一般的ですが、複素係数多項式では係数が複素数で構成されています。

一般的な複素係数多項式は以下のように表されます。

P(z)=anzn+an−1zn−1+…+a1z+a0*P*(*z*)=*an**zn*+*an*−1*zn*−1+…+*a*1*z*+*a*0

ここで、z*z* は変数、an,an−1,…,a1,a0*an*,*an*−1,…,*a*1,*a*0 は複素数の係数です。また、n*n* は多項式の次数を表します。

複素係数多項式は、数学や工学、物理学などのさまざまな分野で応用されています。例えば、制御理論や信号処理、量子力学などの分野で複素数を扱う必要がある場合、複素係数多項式が登場することがあります。また、代数学や複素解析などの数学の分野でも重要な概念です。

# Ring theory
# Field theory

# Unary(Monadic/Prefix) and Binary operation

## そもそも単項演算とは

単項演算とは，*a*に対し，−*a*を作るような演算

**集合の中から1つ元を取ってきて，それから別の元を作る操作**

## そもそも二項演算とは

*a*,*b*に対し，*a*+*b*を作るような演算

**集合の中から2つ元を取ってきて，それを組み合わせて別の元を作る操作。**

### Def


この A -> A という際の A は、Aの元を表している？

- Examples
    - increment
        
        一つ増やす操作。
        
        これは単行演算。
        
    - Sum
        
        $$
        ()
        $$

## Set

## Axiomatic set theory

### Definition

$$
\alpha \stackrel{\mathrm{def}}{\Leftrightarrow} \beta
$$

$$
\alpha \stackrel{\mathrm{def}}{=} \beta
$$

### Set $\supset$ Element

$$
x\in S \\ x\notin S
$$

- 伝統的によく使われる集合
    
    $\mathbb{N}$ = the set of natural numbers
    
    $\mathbb{Z}$ = the set of integers
    
    $\mathbb{Q}$ = the set of rational numbers
    
    $\mathbb{R}$ = the set of real numbers
    
    $\mathbb{C}$ = the set of complex numbers
    
    > 右肩に、正の集合なら+を、ふの集合なら-を添える。
    > 
    > 
    > 右下に、$0$を含むなら0を添える。含まないなら何も添えない。
    > 
    > ※自然数に0を含むかどうかは流儀や国によって差異がある。
    > 

部分集合、真部分集合、空集合、

和集合

共通集合

差集合

### 

- 記法
    
    内包的
    
    外延的
    
    # 外延的記法
    
    すべての要素を列挙して集合をあらわす表記法
    
    # 内包的記法
    
    要素の性質を書いて集合を書きあらわす表記法
    
    P(x) を述語とし，述語 P(x) を真にするようなすべての x 全体の集合を{x | P(x)}であらわす方法
    

Redefinition of the basic premise and self-evident items before the foundation of set theory

数学で「集合」 と呼ぶ「ものの集まり」は「どんなものをとってきても，それがその集まりのなかにある かないかがはっきり定まっている」というもの。

A の中に入っている個々の「もの」を A の元, 要素(EN: element)という。

aが集合Aの元であることを$a\in A, または A\ni a$と表す。LaTeX: `\in, \ni`

その否定は$a\notin A,またはa\notni A$と表す。LaTeX:`\notin, \notni`

# 同値、合同

$$
集合の濃度（元の数）|A|,|B|と表すとすると,\\ AxB の要素の個数は ∣AxB∣=∣A∣x∣B∣
$$

一つでも空集合があると，順序対が作れなくなってしまうので，直積は空集合になります。

- Direct Product
    - Ordered pair: 順序対の集合として。
        - 2個の集合の直積集合
            - EX1
                
                $$
                A={a,b,c},B={1,2}とすると,\\AxB={(a,1),(a,2),(b,1),(b,2),(c,1),(c,2)}
                $$
                
            - EX2
                
                $$
                A=\lbrace{a,b}\rbrace とすると,\\A^{2}={(a,a),(a,b),(b,a),(b,b)}
                $$
                
            - EX3
                
                $$
                実数全体の集合に対して，\\R^{2}={(x,y)∣x∈R,y∈R}\\は座標平面上の全ての点の集合を指す.
                $$
                
        - n個の集合の直積集合
            - EX5
                
                $$
                例5.A={1,2}\quad B={a,b}\quad C={α,β}とすると\\{}\\AxBxC=\\(1,a,α),(1,a,β)\\(1,b,α),(1,b,β)\\(2,a,α),(2,a,β)\\(2,b,α),(2,b,β)
                $$
                
            - EX6
                
                $$
                例6.実数全体の集合\mathbb{R}に対して，\\\mathbb{R}^{3}={(x,y,z)∣x,y,z∈\mathbb{R}}
                \\は，座標空間上の全ての点の集合を指す.
                $$
                
    - Mapping: こうすると、無限個の集合の直積集合を考えられる。
        
        $$
        ∏_{k=1}^{n}A_{k} =\\\bigg( f: \lbrace 1, 2, 3, ..., n\rbrace \rightarrow \bigcup_{k=1}^{n}a_{k}|f(k) \in A_{k},({1}\leq{k}\leq{n})\bigg)
        $$
        
        - EX
            
            [【直積集合】集合の直積について詳しく～具体例10個～](https://mathlandscape.com/product-set/)
            
- Binary relation
    
    $$
    xRy
    $$
    

## Correspondence

### Direct product

<aside>
 2つの集合のdirect productは、互いの集合同士を全て結んだその矢印たちの集合。

</aside>

$$
A \times B \stackrel{\rm{def}}{=} \{ (a, b) \mid a \in A \text{ and } b \in B \}
$$

そして、そのDirect productのsubsetがCorresponedenceである。

$$
R:A \rightarrow B
$$

逆対応の表し方

$$
R^{-1}:B\rightarrow A
$$

逆対応の定義

$$
R^{-1}\stackrel{\rm{def}}{=}\{(b,a)|(a,b)\in R\}
$$

合成対応の表し方

合成対応の定義

## Mapping

## 

- Archive
    
    `[集合論
    花木 章秀
    2011 年度後期 (2011/07/03)](Set%20a8786b8a826c4e83ab165ccc2bbd70fb/%E9%9B%86%E5%90%88%E8%AB%96%20%E8%8A%B1%E6%9C%A8%20%E7%AB%A0%E7%A7%80%202011%20%E5%B9%B4%E5%BA%A6%E5%BE%8C%E6%9C%9F%20(2011%2007%2003)%20e4751e30cf504e33aacee72b2878c205.md)`
    


# 空集合

すべての x について述語 P(x) が偽ということもおこりうる．このような場合も {x | P(x)}
を集合として扱えた方が便利である．そこで元を一つも含まないものも集合と考え，これ
を空集合 (empty set) とよび，記号 ∅ であらわす。

# 部分集合

集合 A, B において A の元がすべて B の元であるとき

すなわち
∀x x ∈ A ==> x ∈ B (1.1)
が成り立つならば

A は B の部分集合 (subset) であるという。

A ⊂ B または B ⊃ A。

A は B に含まれる，または B は A を含む。

構造のないただの集合が、実数の連続性を持たせる。

位相という構造を持たせる。

位相空間となり、


これを抽象化すると、距離のある空間**距離空間**の概念が得られる。

<aside>
 空間->集合と関数 ということ？？

</aside>

Def. 

`[](http://www.rimath.saitama-u.ac.jp/lab.jp/Fukui/lectures/Set_Topsp.pdf)`

General topology

Phase and Topological space

[集合](https://ja.wikipedia.org/wiki/%E9%9B%86%E5%90%88) *X* とその開集合系とも呼ばれる[部分集合](https://ja.wikipedia.org/wiki/%E9%83%A8%E5%88%86%E9%9B%86%E5%90%88)の[族](https://ja.wikipedia.org/wiki/%E6%97%8F_(%E6%95%B0%E5%AD%A6)) Σ の組 (*X*, Σ) として与えられる。ここで、Σ の元は *X* の[開集合](https://ja.wikipedia.org/wiki/%E9%96%8B%E9%9B%86%E5%90%88)と呼ばれ、三つの[公理](https://ja.wikipedia.org/wiki/%E5%85%AC%E7%90%86)

1. 開集合の（任意濃度の）[合併](https://ja.wikipedia.org/wiki/%E5%90%88%E4%BD%B5_(%E9%9B%86%E5%90%88%E8%AB%96))もまた開集合である。
2. 開集合の有限個の[交叉](https://ja.wikipedia.org/wiki/%E5%85%B1%E9%80%9A%E9%83%A8%E5%88%86_(%E6%95%B0%E5%AD%A6))もまた開集合である。
3. *X* および[空集合](https://ja.wikipedia.org/wiki/%E7%A9%BA%E9%9B%86%E5%90%88) ∅ は開集合である。

を満足する。

Open set/Closed set

関数の連続性（や極限）、最大値・最小値を持つかといった性質を考えるときに、開区間や閉区間の考え方がいる。
