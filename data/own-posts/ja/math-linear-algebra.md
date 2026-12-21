---
title: Linear algebra
genre: math
---

## ベクトル

Schalarと基底ベクトルの組み合わせだ。

### 二次元

それをScaleしている。ということ。基底ベクトル$\begin{bmatrix}\hat{i}\\\hat{j}\end{bmatrix}$の各要素を$\begin{bmatrix}a\\b\end{bmatrix}$倍するということ。

(0) 基底ベクトルがどちらも零ベクトルの時

点しか表せない。

(1) 基底ベクトルが同じ

一直線上になる。

(2) その他

異なる基底ベクトルを用意しても、二次元空間においては、全ての点を終点にすることができる。

### 3本ベクトル

(3)３つのベクトル

線形結合: 

## Span

**Prerequisit: ベクトルは点で表す。**

- 1つのベクトルについて考える時
    
    矢印**arrow**で表す。
    
- 複数のベクトルについて考える時
    
    原点は全て同じとし、終点を点で表す。
    

Span of $\vec{v}(basicVector)$: $\vec{v}$の全てのベクトルの集合

(1)の基底ベクトルのSpanは一直線上に並んだ点の集合、すなわち直線。

(2)の基底ベクトルのSpanはある二次元空間全ての集合、すなわち平面。

(3)の

## $Function\fallingdotseq Transformation \fallingdotseq 行列の積$

関数 $\supseteq$変換 $\supset$ 線形変換

うーん。一次変換という名前は良くない。なぜなら、n次変換がありそう。そうではなくて、座標系それぞれにあるのだと考えるのが適当だ。

一次変換=線形変換。

あるベクトルを入力すれば、あるベクトルを出力をする、ということ。

変換に於いては、基底ベクトルが動く。

二次元のベクトルの変換は、たった4つのパラメータだけで表せる。つまり、$\hat{i}と\hat{j}$の行き先だけ。



二次元におけるベクトルの変換を、行列の積として定義することもできる。

元のベクトル$\vec{v}_{1}$と、変換後のベクトル$\vec{v}_{2}$を考える。

$\vec{v}_{1}$の基底ベクトルを$\begin{bmatrix}\hat{i}\\\hat{j}\end{bmatrix}$とする。

$\vec{v}_{2}$の基底ベクトルに関しては、$\hat{i}が\begin{bmatrix}a\\b\end{bmatrix},\hat{j}が\begin{bmatrix}c\\d\end{bmatrix}$へと変換される。

### 変換の合成

つまり、少なくとも二次元において、ベクトルの積の定義は基底ベクトルの変換とし、計算結果はそれらの線形結合ということ。いちいち、それぞれの基底ベクトルによって線形結合する。

線形結合に関して用語。「独立」と「従属」。

<aside>
 ある単位ベクトル$\vec{v}_{1}$と$\vec{v}_{2}$を基底ベクトルとし、線形結合する場合を考える。

</aside>

「独立」$\vec{v}_{1}$と$\vec{v}_{2}$の線形結合により生まれるベクトルのSpanが、二次元平面全体であること。

「従属」$\vec{v}_{1}$か$\vec{v}_{2}$のSpanが一致する場合。この場合、どちらか一方がなかったとしても、線形結合として得られるベクトルのSpanは全く同じであるため、一方のベクトルはもう一方のベクトルに対して「従属」という。

$\begin{bmatrix}a\\b\end{bmatrix}$の$a,b$はScalarである。

基底ベクトル$\begin{bmatrix}\hat{j}\\\hat{i}\end{bmatrix}$$\begin{bmatrix}a\quad c\\b\quad d\end{bmatrix}$

$\begin{bmatrix}a\\b\end{bmatrix}$倍する。

基底ベクトル

基底ベクトル自体、その時の基底ベクトルに基づく座標によって確定される。$\hat{j}=\begin{bmatrix}1\\0\end{bmatrix}$$\hat{i}=\begin{bmatrix}0\\1\end{bmatrix}$というように。

そのため、**変換**された

行列の計算を簡単にする系

|  | 1 | 2 |
| --- | --- | --- |
| 1 |  |  |
| 2 |  | ケーリー・ハミルトンの定理 |

## Matrix

行列とは、基底ベクトルの行き先を左から並べるものだ。

分子生物学でいる。

情報工学でいる。

ベクトルと空間座標の基本講義２　行列講義３　行列式

連立１次方程式

線形空間（ベクトル空間）

線形写像

行列の対角化

ジョルダン標準形

線型代数学・行列解析

- 連立一次方程式: ガウスの消去法 · クラメルの公式 · ガウス＝ザイデル法 · ヤコビ法
- ベクトル: 線型独立 · 線型結合 · 基底 · 双対基底
- ベクトル空間: 双対空間 · 核空間 · 固有空間 · 広義固有空間 · 線型包 · 行空間 · 列空間 · 次元
- 計量ベクトル空間: ドット積 · コーシー＝シュワルツの不等式 · 直交 · 正規直交系 · 正規直交基底 · グラム・シュミットの正規直交化法 · 直交補空間
- 行列・線型写像
    - 演算・操作: 乗法 · 転置 · 逆行列 · サラスの方法 · 基本変形 · 対角化 · 分解（LU · QR · コレスキー · シューア · 特異値 · 固有値）
    - 不変量: 行列式 · 跡 · 階数 · 固有値と固有ベクトル · 固有多項式 · 最小多項式 · 単因子 · 階数標準形 · スミス標準形 · ジョルダン標準形 · 有理標準形 · 小行列式
    - クラス: 正則 · 基本 · 対称 · エルミート · 正規 · 直交 · 回転 · ユニタリ · 冪零 · 射影 · 正定値 · ユニモジュラー · 置換 · 区分
- 行列式: 余因子展開 · 余因子行列 · ヴァンデルモンドの行列式 · 終結式 · コーシー・ビネの公式
- 多重線型代数: 外積 · 外積代数 · 対称代数 · テンソル代数
- 数値線形代数
    - 基本的な概念: 浮動小数点 · 数値的安定性 · 疎行列 · Z-行列 · M行列 · 条件数 · ゲルシュゴリンの定理 · クリロフ部分空間
    - ソフトウェア: Matrix Laboratory · Basic Linear Algebra Subprograms (BLAS) · LAPACK · 数値解析ソフトの比較/一覧
    - ライブラリ: Armadillo · INTLAB · OpenBLAS · 線型代数学ライブラリの比較
    - 反復法・技法: SOR法 · 共役勾配法 · GMRES法 · 固有値問題の数値解法（ランチョス法 · QR法 · べき乗法 · 逆べき乗法 · ヤコビ法 (固有値問題)） · シュトラッセンのアルゴリズム · ハウスホルダー変換 · ギブンス回転
    - 人物: ジェームズ・H・ウィルキンソン · クリーブ・モラー · ニコラス・ハイアム · ジーン・ゴラブ · リチャード・バルガ
- 行列値関数: 行列指数関数 · 行列の対数 · 行列の平方根
- その他: スカラー · ケイリー・ハミルトンの定理 · ペロン＝フロベニウスの定理 · シューア補行列 · シルヴェスターの慣性法則

*[線型結合 - Wikipedia](https://ja.wikipedia.org/wiki/%E7%B7%9A%E5%9E%8B%E7%B5%90%E5%90%88) · CC BY-SA 4.0*





1-8を満たす場合ベクトル空間という。

ベクトル空間とは？

`![image.jpg](../images/linear-algebra-image.jpg)`

`![image.jpg](../images/linear-algebra-image-1.jpg)`

`![image.jpg](../images/linear-algebra-image-2.jpg)`

`![image.jpg](../images/linear-algebra-image-3.jpg)`

`![image.jpg](../images/linear-algebra-image-4.jpg)`

`![image.jpg](../images/linear-algebra-image-5.jpg)`

`![image.jpg](../images/linear-algebra-image-6.jpg)`

`![image.jpg](../images/linear-algebra-image-7.jpg)`

`![image.jpg](../images/linear-algebra-image-8.jpg)`

未知数が1次式で表される。

解析的に解くことができる。

厳密な手順に基づいて、数学的に解を求めること。

非線形方程式は未知数が1次式で表せない。

数値的に解くことしかできない。->近似解

- 二分法bisection method
- ニュートン法Newton’s method
- レギュラ・ファルシ法regula-Falsi method1
- 割線法Secant method

[数学](https://ja.wikipedia.org/wiki/%E6%95%B0%E5%AD%A6)において、[写像](https://ja.wikipedia.org/wiki/%E5%86%99%E5%83%8F) *f* が[線型](https://ja.wikipedia.org/wiki/%E7%B7%9A%E5%9E%8B%E5%86%99%E5%83%8F)であるとは、*f* について以下の2つの性質

- **加法性**：任意の *x*, *y* に対して *f*(*x* + *y*) = *f*(*x*) + *f*(*y*)
- **斉次性**（作用との可換性）: 任意の *x*, *α* に対して *f* (*αx*) = *αf*(*x*)

が満たされることである。ここで *x*, *y* は[実数](https://ja.wikipedia.org/wiki/%E5%AE%9F%E6%95%B0)や[複素数](https://ja.wikipedia.org/wiki/%E8%A4%87%E7%B4%A0%E6%95%B0)、あるいは[ベクトル](https://ja.wikipedia.org/wiki/%E3%83%99%E3%82%AF%E3%83%88%E3%83%AB)[[*要曖昧さ回避*](https://ja.wikipedia.org/wiki/Wikipedia:%E6%9B%96%E6%98%A7%E3%81%95%E5%9B%9E%E9%81%BF#%E6%9B%96%E6%98%A7%E3%81%95%E5%9B%9E%E9%81%BF%E3%83%9A%E3%83%BC%E3%82%B8%E3%81%B8%E3%81%AE%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AF%E6%A5%B5%E5%8A%9B%E9%81%BF%E3%81%91%E3%82%8B)]など一般に[環](https://ja.wikipedia.org/wiki/%E7%92%B0_(%E6%95%B0%E5%AD%A6))上の[加群](https://ja.wikipedia.org/wiki/%E7%92%B0%E4%B8%8A%E3%81%AE%E5%8A%A0%E7%BE%A4)の元、*α* はその環の元を表す。たとえば、[一次関数](https://ja.wikipedia.org/wiki/%E4%B8%80%E6%AC%A1%E9%96%A2%E6%95%B0)はその[グラフ](https://ja.wikipedia.org/wiki/%E3%82%B0%E3%83%A9%E3%83%95_(%E9%96%A2%E6%95%B0))が[原点](https://ja.wikipedia.org/wiki/%E5%8E%9F%E7%82%B9_(%E6%95%B0%E5%AD%A6))を通るとき、またそのときに限り線型性を持つ。

---

# inner product and outer product

# Inner Product

2つのベクトルがどれほど同じかを表すスカラー値を返す。

# Outer Product

垂直なベクトルの回転

外積の式は以下の通りです。

```text
        | a1 |   | b1 |   | a2 b3 - a3 b2 |
a x b = | a2 | x | b2 | = | a3 b1 - a1 b3 |
        | a3 |   | b3 |   | a1 b2 - a2 b1 |
```

---

# Square matrix

## Determinant

### Permutation

置換

1~nの自然数を同じ1~nの何れかに対応させること。





**Transposition**

下段の1~nのうち、任意の2つを入れ替える置換を互換という。

Any permutation can be made with transposition of identity permutation 

互換のパターンは無限個ある(何回も同じことすれば無限回になってしまう)が、それが「恒等置換」から偶数回か奇数回かは

- 例
    - n=2
        
        `![image-1680316241087.jpg6296299528501868117.jpg](../images/permutation-image-1680316241087-jpg6296299528501868117.jpg)`
        
    - n=3
        
        `![image-1680316261934.jpg3021801626302909014.jpg](../images/permutation-image-1680316261934-jpg3021801626302909014.jpg)`
        
    - n=4
        
        `![image-1680316291255.jpg6160257476160278969.jpg](../images/permutation-image-1680316291255-jpg6160257476160278969.jpg)`
        

$$
i_1, i_2, i_3,...,i_iは\\1,2,3,...,nの何れかを表す
$$

$$
\det A\\|A|
$$



### Calculation of Determinant

- of the size of 2
- of the size of 3
- size n matrix


**Cofactor**

$$
任意の正方行列Aがある。\\この時、A_{ij}の行と列を全て除いた(n-1)行の正方行列に\\(-1)^{i+j}をかけたものを\\(i,j)余因子cofactorと定義する。
$$

余因子による行列式の展開

$$
|A|=a_{i1}A_{i1}+a_{i2}A_{i2}+a_{i3}A_{i3}+...+a_{in}A_{in}
$$

行による余因子展開と、列による余因子展開がある。

行による場合：ある行だけでよい。ある要素と、その余因子の掛け算をしていく。

列による場合：ある列だけでよい。ある要素と、その余因子の掛け算をしていく。

余因子展開

STEP1: 着目する

1. 1つめ：着目する要素a_{ij}を用意する。

次に、これと同じ列の要素全て・これと同じ行の要素全てを消す。

aの右下に、iかjが入った要素は全て消えたはずだ。

残ったもので新しく行列を作る。これが余因子だ。

そして、この余因子の行列式をだす。

- 行列式の復習
    
    「左上から右下かけたもの、から右上から左下にかけたもの、を引く」
    
    「サラスの公式」
    
    「偶置換か奇置換かで符号変えて…」
    
    とかやったら出てくる、一つの数値。
    
2. 2つめ：これで出た行列式の結果の数値。

3. 1つめと2つめの積をだす！これで1セット。
STEP2: i行による展開
着目する要素が、i列で固定。上の1セットを、i列だけ着目してi列全てに着目してやる。

STEP3: j列による展開
着目する要素が、j列で固定。j列だけ着目する。

# Properties of Determinant


## Inverse Matrix

**Adjugate Matrix**

> How to output Adjugate Matrix
元の行列Aの要素a_{ij}について、それの余因子A_{ij}を、すべてのijについてだす。
行列Aと同じ配列(ijの順)に並べる。
それをさらに転置(行と列を入れ替えること入れ替えること)したら、余因子行列になる。

$$
\widetilde{A}={}^t\!\begin{bmatrix}A_{11}\qquad A_{12}\qquad...\qquad A_{1n}\\A_{21}\qquad A_{22}\qquad ...\qquad A_{2n}\\A_{n1}\qquad A_{n2}\qquad ...\qquad A_{nn}\end{bmatrix}
$$

$$
逆行列A^{-1}の定義は\\AA^{-1}=E\\となること。\\{}\\n次の正方行列Aが正則(逆行列を持つ正方行列)ならば\\Inverse\quad Matrix \quad A^{-1}\quad is\\{}\\ A^{-1}=\frac{1}{|A|}\widetilde{A}\\{}\\証明は、展開でできる。
$$


- 証明（余因子展開がスラスラできないと理解がしんどいかも。）
    
    |A|は最後まで残しておく。
    
    元の行列Aと余因子行列\widetilde{A}の積を考える。
    
    どちらも正方行列であるから、積も同じ次数の正方行列になる。
    
    その積の正方行列をCとし、その成分をC_{ij}とする。
    
    -
