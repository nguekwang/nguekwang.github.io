---
title: データベースの正規化
---

正規化とは、**依存性理論**に基づき、**データの冗長性**を排除して**更新時異常**を防止する過程である。

## 更新時異常

更新時異常とは、データの冗長な格納から生じる誤りの類型である。これには3種類がある。

### 修正時異常

同一の事実が複数の行に格納されている場合、ある行でそれを更新し、他の行を更新しないと、矛盾したデータが生じる。


### 削除時異常

ある事実を除去するために行を削除すると、同じ行に格納されていた他の事実まで意図せず失われる。

### 挿入時異常

ある事実は、同じ行にそれを伴う別の無関係な事実が存在するまでは記録できない。

## 依存性理論

正規化は依存性理論を分析の道具として用いる。すなわち、どの構造的依存が冗長性を引き起こしているかを特定し、それを除去するように関係を分解する。

### 関数従属（X -> Y）

属性集合Xが Yを関数的に決定するとは、Xの値が等しいすべてのタプルがYについても等しい値をもつことをいう。関数従属は1NFからBCNFまでの基礎である。

### 多値従属（X ->> Y）

XがYを多値決定するとは、任意のXの値に対応するYの値の集合が、関係内の他のすべての属性から独立していることをいう。多値従属は4NFの基礎である。


### 結合従属

関係が3つ以上の射影に無損失分解でき、それらを結合することで再構成できるとき、その関係は結合従属をもつ。結合従属は多値従属を一般化したものであり、5NFの基礎である。


## 正規形

### UNF — 非正規形

まったく正規化されていない関係である。繰り返しグループ、入れ子構造又は多値のセルを含むことがあり、主キーも定義されていない。

<details>
<summary>かみ砕いて説明すると</summary>

1つのセルに電話番号のカンマ区切りリストが入っているスプレッドシートや、`Phone1`、`Phone2`、`Phone3`のような列が同種のデータを横に並べて繰り返しているスプレッドシートを考えるとよい。一貫した構造はなく、単一の行を確実に識別する方法もない。UNFとは単に、未処理の生の状態、すなわち何らかの整理を始める前の出発点である。


</details>


### 1NF — 第1正規形


すべてのセルがちょうど1つの原子値を保持し、テーブルが明確に定義された主キーをもつ。

<details>
<summary>かみ砕いて説明すると</summary>

`Tags`列が1つのセルに`"red, blue, green"`を格納している場合、それは1NF違反である。個々のタグに対して確実に問合せや結合を行うことができないからである。これを解消するには、それらの値を別々の行に分割する。同様に、`Phone1`、`Phone2`、`Phone3`のような繰り返し列グループは、子テーブルにまとめなければならない。すべてのセルが分割不能となり、すべての行が一意に識別可能となれば、その関係は1NFである。


</details>


### 2NF — 第2正規形


すべての非キー属性が、主キーの一部だけでなく主キー全体に依存する。

<details>
<summary>かみ砕いて説明すると</summary>

2NFが問題となるのは、主キーが複合キー（2つ以上の列から成るもの）である場合に限られる。キーが`(OrderID, ProductID)`であり、ある列が`CustomerName`を格納しているとする。`CustomerName`が製品にかかわらず`OrderID`だけで決まるならば、それはこのテーブルに属すべきではない。`OrderID`のみをキーとする`Orders`テーブルに移すべきである。主キーが単一の列であれば、2NFは自動的に満たされる。


</details>


### 3NF — 第3正規形


非キー属性が他の非キー属性によって決定されることがない。

<details>
<summary>かみ砕いて説明すると</summary>

`EmployeeID → DepartmentID → DepartmentName`を考える。ここで`DepartmentName`は`EmployeeID`に直接結び付いているのではなく、それ自体が非キー列である`DepartmentID`を介してのみ到達可能である。この連鎖は推移的従属であり、3NFはこれを禁止する。これを解消するには、`DepartmentID → DepartmentName`を独自の`Departments`テーブルに切り出す。非キーの各事実は、中間の経由なしにキーに直接ぶら下がるべきである。


</details>


### BCNF — ボイス・コッド正規形


自明でないすべての関数従属X -> Yについて、Xはスーパーキーでなければならない。例外はない。

<details>
<summary>かみ砕いて説明すると</summary>

3NFには小さな抜け穴がある。スーパーキーでないものが素属性（いずれかの候補キーに属する列）を決定することを許容してしまうのである。BCNFはこの抜け穴を完全に塞ぐ。典型例として、`(Student, Course, Instructor)`において、各教員が1つの科目しか担当しないならば`Instructor → Course`が成り立つが、`Instructor`はスーパーキーではない。したがって、BCNFに違反する。その代償として、BCNFへ分解すると一部の制約を単一のテーブル内で強制できなくなる場合があり、実務上3NFが好まれることがあるのはこのためである。


</details>


### 4NF — 第4正規形


決定項がスーパーキーである場合を除き、自明でない多値従属は存在しない。

<details>
<summary>かみ砕いて説明すると</summary>

多値従属（X ->> Y）とは、あるXに対するYの値の集合が、他のすべての属性から完全に独立していることを意味する。従業員が技能と言語を任意に組み合わせてもつことができ、どちらのリストも他方に依存しない`(Employee, Skill, Language)`を考える。従業員ごとにすべての`(Skill, Language)`の組を格納すると、関数従属は何ら破られていないにもかかわらず、冗長な行が生じる。4NFは、独立した多値の事実を別々のテーブル、すなわち`(Employee, Skill)`と`(Employee, Language)`に分割せよと述べる。


</details>


### 5NF — 第5正規形


関係におけるすべての結合従属が、その候補キーによって含意される。

<details>
<summary>かみ砕いて説明すると</summary>

5NFが扱うのは、テーブルを3つ以上のより小さなテーブルに無損失分割でき、それらを再び結合することで完全に再構成できるが、その分解がキーだけからは強制されない状況である。教科書的な例は、三者間の業務規則に支配される`(Supplier, Part, Project)`テーブルである。すなわち、供給者がある部品をあるプロジェクトに供給するのは、二者間の各組合せ（供給者–部品、供給者–プロジェクト、部品–プロジェクト）がそれぞれ独立に成り立つ場合に限られる。5NFに違反すると、この三項制約を通じて冗長な行が紛れ込む。実務上、5NF違反はまれであり、深いドメイン知識なしには発見が難しい。


</details>


## キーの分類


以下の4つの軸は、キーの**論理的性質**を分類するものである。これらは互いに直交し、また単一／複合の区別とも直交する。あらゆるキーを完全に記述するには、両方の次元が必要である。


### 軸1 — 極小性：キーは必要な列のみを含むか


関係：**候補キー ⊂ スーパーキー**。すべての候補キーはスーパーキーであるが、すべてのスーパーキーが候補キーであるわけではない。


### 軸2 — 役割：どの候補キーが有効であり、どれがそうでないか


| 用語              | 定義                                                                                                                                                      |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **スーパーキー**      | すべての行を一意に識別する任意の列の集合。必要以上の列を含んでもよい。定義上、すべてのキーはスーパーキーである。                          |
| **候補キー** | 冗長な列をもたないスーパーキー。いずれか1つの列を除去すると一意性が失われる。これが極小の形である。すべてのテーブルは少なくとも1つの候補キーをもつ。 |


| 用語              | 定義                                                                                                                                                 |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **主キー**   | テーブルの正式な行識別子として選ばれた1つの候補キー。NULL値を含むことはできない。各テーブルにちょうど1つ存在する。                      |
| **代替キー** | 主キーとして選ばれなかった候補キー。一意性は引き続き強制される（通常はUNIQUE制約による。）が、主たる識別子ではない。 |


関係：**主キー**と**代替キー**はMECEである。両者を合わせると、候補キーの全体集合を重複なく分割する。


### 軸3 — 起源：キーの値は現実世界に由来するか、それとも創出されたものか


| 用語              | 定義                                                                                                                                                                              |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **自然キー**   | ドメインに既に存在する現実世界のデータに由来する値をもつキー。例えば、電子メールアドレス、国民識別番号、ISBNなど。データベースの外でも意味をもつ。 |
| **代理キー** | データベース上の目的のためだけに生成される人工的なキー。例えば、自動増分の整数やUUIDなど。業務上の意味をもたない。                                            |


関係：**自然キー**と**代理キー**はMECEである。すべてのキーはドメインに由来するか創出されたものかのいずれかであり、重複はない。


### 軸4 — 範囲：キーは自身のテーブル内の行を識別するか、それとも他のテーブルを参照するか


| 用語            | 定義                                                                                                                                                                                                                                                     |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **外部キー** | あるテーブルの列（又は列の集合）であって、その値が別のテーブルの主キー（又は一意キー）と一致しなければならないもの。テーブル間の参照整合性を強制する。外部キーは自身のテーブルのキーではなく、別のテーブルのキーへの参照である。 |


## 数学的説明

## 0 数学的基礎


### 0.1 関係の形式的定義


**ドメイン**とは値の集合である。


$D_1, D_2, \ldots, D_n : \text{the domain of each attribute}$


**関係スキーマ**$R$は属性の有限集合である。


$R = \{A_1, A_2, \ldots, A_n\}$


**関係（インスタンス）**$r(R)$は直積の有限部分集合である。


$r(R) \subseteq D_1 \times D_2 \times \cdots \times D_n$


**タプル**$t \in r(R)$は、各属性からそのドメインへの写像である。


$t: R \rightarrow \bigcup_{i=1}^n D_i \quad \text{s.t.} \quad t(A_i) \in D_i$


属性集合$X \subseteq R$へのタプルの**射影**：


$t[X] = \{(A, t(A)) \mid A \in X\}$


---


### 0.2 関数従属の形式的定義


属性集合$X, Y \subseteq R$について：


$X \rightarrow Y \iff \forall t_1, t_2 \in r(R): t_1[X] = t_2[X] \Rightarrow t_1[Y] = t_2[Y]$


**自明なFD：** $Y \subseteq X \Rightarrow X \rightarrow Y$（常に成り立つ。）


**非自明なFD：** $X \rightarrow Y$（ただし、$Y \not\subseteq X$）


---


### 0.3 アームストロングの公理


関数従属に対する**健全かつ完全**な推論体系：


**A1（反射律）：** $Y \subseteq X \Rightarrow X \rightarrow Y$


**A2（増加律）：** $X \rightarrow Y \Rightarrow XZ \rightarrow YZ \quad (XZ = X \cup Z)$


**A3（推移律）：** $X \rightarrow Y,\ Y \rightarrow Z \Rightarrow X \rightarrow Z$


導出規則：


$X \rightarrow Y,\ X \rightarrow Z \Rightarrow X \rightarrow YZ \quad \text{(Union)}$


$X \rightarrow YZ \Rightarrow X \rightarrow Y,\ X \rightarrow Z \quad \text{(Decomposition)}$


$X \rightarrow Y,\ WY \rightarrow Z \Rightarrow WX \rightarrow Z \quad \text{(Pseudo-transitivity)}$


---


### 0.4 属性閉包とFD閉包


**属性閉包**$X^+$**：**


$X^+ = \{A \mid X \rightarrow A \text{ is derivable from } F\}$


不動点アルゴリズム：


$X^+_0 = X, \quad X^+_{i+1} = X^+_i \cup \{A \mid \exists (V \rightarrow W) \in F: V \subseteq X^+_i, A \in W\}$


**FD閉包**$F^+$**：** $F^+ = \{X \rightarrow Y \mid Y \subseteq X^+\}$


---


### 0.5 キーの定義


**スーパーキー**$K$：$K \rightarrow R$（すなわち、$K^+ = R$）


**候補キー**$K$：$K \rightarrow R$かつ$\nexists K' \subsetneq K: K' \rightarrow R$（極小のスーパーキー）


**非素属性：** いずれの候補キーにも含まれない属性


**素属性：** 少なくとも1つの候補キーに含まれる属性


---


## 第1正規形（1NF）


### 形式的定義


関係$r(R)$が**1NF**であるのは、次が成り立つとき、かつそのときに限る。


$\forall A_i \in R,\ \forall t \in r(R): t(A_i) \in D_i \quad \text{where } D_i \text{ is an atomic domain}$


**原子ドメインは次を満たす：**


$D_i \neq \mathcal{P}(S),\quad D_i \neq S^*,\quad D_i \neq \text{Rel}(S)$


（すなわち、冪集合でも、列でも、入れ子の関係でもない。）


### 分解操作


非原子値$t(A) = \{v_1, \ldots, v_k\}$をもつタプル$t$は、次のように展開される。


$t \mapsto \{t_1, \ldots, t_k\} \quad \text{where } t_j[A] = v_j,\ t_j[R \setminus \{A\}] = t[R \setminus \{A\}]$


---


## 第2正規形（2NF）


### 形式的定義


**完全関数従属：**


$X \xrightarrow{f} Y \iff X \rightarrow Y \quad \text{and} \quad \nexists X' \subsetneq X: X' \rightarrow Y$


**部分関数従属：**


$X \xrightarrow{p} Y \iff X \rightarrow Y \quad \text{and} \quad \exists X' \subsetneq X: X' \rightarrow Y$


**2NFの条件：**


$\forall A \in R \setminus \text{CK},\ \forall K \in \mathcal{CK}: K \xrightarrow{f} A$


（すべての非素属性が、すべての候補キーに完全関数従属する。）


### 無損失分解の条件


$R_1 \cap R_2 \rightarrow R_1$又は$R_1 \cap R_2 \rightarrow R_2$のいずれかが成り立たなければならない。


$r(R) = \pi_{R_1}(r) \bowtie \pi_{R_2}(r)$


---


## 第3正規形（3NF）


### 形式的定義


**推移的関数従属：**


$X \rightarrow Z$が推移的である$\iff \exists Y$ s.t. $X \rightarrow Y,\ Y \not\rightarrow X,\ Y \rightarrow Z,\ Z \not\subseteq X,\ Z \not\subseteq Y$


**3NFの一般的な形式的定義：**


$\forall (X \rightarrow A) \in F^+,\ A \notin X \Rightarrow \left( X \text{ is a superkey} \right) \lor \left( A \text{ is a prime attribute} \right)$


**正準被覆**$F_c$**：** $F_c \equiv F$であって、右辺が単一属性であり、左辺に無関係な属性がなく、冗長なFDがないもの。


BCNFと異なり、3NFは常に**従属性保存分解を保証する**。


---


## ボイス・コッド正規形（BCNF）


### 形式的定義


$\forall (X \rightarrow Y) \in F^+,\ Y \not\subseteq X \Rightarrow X^+ = R \quad \text{(X is a superkey)}$


BCNFは、$A$が素属性であることを許容する3NFの例外を排除する。


### 3NFとの違い — 例


候補キー$\{A,B\}$及び$\{B,C\}$並びに$A \rightarrow C$をもつ$R = \{A, B, C\}$が与えられたとする。

- $A$はスーパーキーではない：$A^+ = \{A,C\} \neq R$
- $C$は素属性である：候補キー$\{B,C\}$に属する

-> **3NFを満たす**（$C$は素属性）／**BCNFに違反する**（$A$はスーパーキーではない）


$\text{BCNF} \subsetneq \text{3NF}$


BCNFへの分解は**従属性保存を保証しない**（実務家がしばしば3NFで止める主な理由である。）。


---


## 第4正規形（4NF）


### 多値従属（MVD）の形式的定義


$Z = R \setminus XY$とする。


$X \twoheadrightarrow Y \iff \forall t_1, t_2 \in r(R): t_1[X] = t_2[X] \Rightarrow \exists t_3 \in r(R):$


$t_3[X] = t_1[X],\quad t_3[Y] = t_1[Y],\quad t_3[Z] = t_2[Z]$


「$X$の値が等しいとき、$Y$の値の集合と$Z$の値の集合は**独立に**存在する。」


**FDとMVDの関係：** $X \rightarrow Y \Rightarrow X \twoheadrightarrow Y$（FDはMVDの特殊な場合である。）


**フェイギンの定理（MVDと無損失分解の同値性）：**


$X \twoheadrightarrow Y \iff r(R) = \pi_{XY}(r) \bowtie \pi_{XZ}(r)$


### 4NFの形式的定義


$\forall (X \twoheadrightarrow Y) \in D^+,\ Y \not\subseteq X,\ XY \neq R \Rightarrow X^+ = R$


### MVDの推論規則


$X \twoheadrightarrow Y \Rightarrow X \twoheadrightarrow R \setminus XY \quad \text{(Complementation)}$


$X \twoheadrightarrow Y,\ X \twoheadrightarrow Z \Rightarrow X \twoheadrightarrow Y \cup Z \quad \text{(Union)}$


$X \twoheadrightarrow Y,\ Y \twoheadrightarrow Z \Rightarrow X \twoheadrightarrow Z \setminus Y \quad \text{(Pseudo-transitivity)}$


---


## 第5正規形（5NF）


### 結合従属（JD）の形式的定義


$\bigcup_i R_i = R$である$R_1, R_2, \ldots, R_k \subseteq R$について：


$\bowtie\{R_1, R_2, \ldots, R_k\} \iff r(R) = \pi_{R_1}(r) \bowtie \pi_{R_2}(r) \bowtie \cdots \bowtie \pi_{R_k}(r)$


**MVDとJDの関係：**


$X \twoheadrightarrow Y \iff \bowtie\{XY,\ X(R \setminus Y)\} \quad \text{(a 2-way JD is equivalent to an MVD)}$


JDは、MVDをk方向の分割（$k \geq 3$）に一般化したものである。


### 5NF（PJNF）の形式的定義


$\forall \bowtie\{R_1,\ldots,R_k\} \in JD^+: \text{trivial} \lor \forall i,\ R_i \supseteq K \text{ for some candidate key } K$


---


## 第6正規形（6NF）


### 問題設定：時間データベース


**時間関係：**


$r^T(R) \subseteq D_1 \times \cdots \times D_n \times \mathbb{T} \times \mathbb{T} \quad \text{(where $[t_s, t_e)$ is a valid-time interval)}$


時間データでは、時間区間を分割すると通常の結合従属が成り立たなくなる。


$\pi_{XY}(r^T) \bowtie \pi_{XZ}(r^T) \neq r^T$


### 6NFの形式的定義


$r(R) \text{ is in 6NF} \iff |R \setminus K| \leq 1 \quad \text{(at most one non-prime attribute)}$


### 分解形式


スキーマ$R(K, A_1, \ldots, A_n, T_s, T_e)$は、次のように分解される。


$R_i(K, A_i, T_s, T_e) \quad \forall i = 1, \ldots, n$


5NFは時間的一貫性（スナップショット同値性）を保証できないため、6NFが必要となる。


---


## まとめ：正規形の階層


$\text{6NF} \subsetneq \text{5NF} \subsetneq \text{4NF} \subsetneq \text{BCNF} \subsetneq \text{3NF} \subsetneq \text{2NF} \subsetneq \text{1NF}$


| 正規形 | 制約の種類                                          | 形式的条件                                            |               |         |
| ----------- | -------------------------------------------------------- | ----------------------------------------------------------- | ------------- | ------- |
| 1NF         | ドメイン制約                                        | $D_i$は原子的である                                             |               |         |
| 2NF         | FD制約（部分従属なし）                    | $\nexists K' \subsetneq K: K' \rightarrow A$                |               |         |
| 3NF         | FD制約（推移的従属なし、例外あり） | $X \rightarrow A \Rightarrow X$はSK $\lor$ $A$は素属性   |               |         |
| BCNF        | FD制約（例外なし）                             | $X \rightarrow A \Rightarrow X$はSK                       |               |         |
| 4NF         | MVD制約                                           | $X \twoheadrightarrow Y \Rightarrow X$はSK                |               |         |
| 5NF         | JD制約                                            | すべての$\bowtie\{R_i\}$が自明であるか、候補キーを含む |               |         |
| 6NF         | 時間的JD制約                                   | $`\                                                         | R setminus K\ | leq 1`$ |


### トレードオフ


$\text{Higher normalization} \uparrow \Rightarrow \begin{cases} \text{Redundancy} \downarrow \\ \text{Update anomalies} \downarrow \\ \text{JOIN cost} \uparrow \\ \text{Query complexity} \uparrow \end{cases}$


実務上、スキーマは通常**3NF又はBCNF**まで設計され、性能要件を満たすために、必要に応じて意図的な**非正規化**が適用される。
