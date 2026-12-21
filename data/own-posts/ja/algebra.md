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

<img src="https://www.notion.so/icons/gavel_gray.svg" alt="https://www.notion.so/icons/gavel_gray.svg" width="40px" /> Def: **Associative property** is the following property.

$$
a,b,b\in{}G\Longrightarrow(ab)c=a(bc)
$$

<img src="https://www.notion.so/icons/mathematics_gray.svg" alt="https://www.notion.so/icons/mathematics_gray.svg" width="40px" />  Set which meets 1.1, is **Semigroup**.

- Ex.

## 1.2 Monoid

---

<aside>
<img src="https://www.notion.so/icons/gavel_gray.svg" alt="https://www.notion.so/icons/gavel_gray.svg" width="40px" /> Def: **Unit** is the e. If **Unit** exists, the condition is met.

</aside>

$$
\exists{}e\in{}G,\forall{}a\in{}G,ae=ea=a
$$

<aside>
<img src="https://www.notion.so/icons/mathematics_gray.svg" alt="https://www.notion.so/icons/mathematics_gray.svg" width="40px" />  Set which meets 1.1, 1.2 is **Monoid**.

- Ex.
</aside>

## 1.3 Group

---

<aside>
<img src="https://www.notion.so/icons/gavel_gray.svg" alt="https://www.notion.so/icons/gavel_gray.svg" width="40px" /> Def: **Inverse** is the $a^{-1}$.

</aside>

$$
\forall{}a\in{}G,\exists{}a^{-1}\in{}G,aa^{-1}=a^{-1}a=e
$$

<aside>
<img src="https://www.notion.so/icons/mathematics_gray.svg" alt="https://www.notion.so/icons/mathematics_gray.svg" width="40px" />  Set which meets 1.1, 1.2, 1.3 is **Group**.

- Ex.
    
    
</aside>

## 1.4 Commutative group(Abelian group, Additive group)

---

$$
a,b\in{}G\Longrightarrow{}ab=ba
$$

<aside>
<img src="https://www.notion.so/icons/mathematics_gray.svg" alt="https://www.notion.so/icons/mathematics_gray.svg" width="40px" />  Set which meets 1.1, 1.2, 1.3, 1.4  is **Commutative group**.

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
