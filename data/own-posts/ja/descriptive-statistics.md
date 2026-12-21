---
title: Descriptive statistics
genre: math
---

- 統計検定2級
    - 推測のためのデータ収集法（観察研究と実験研究、各種の標本調査法、フィッシャーの3原則）
    - 確率（統計的推測の基礎となる確率、ベイズの定理）
    - 確率分布（各種の確率分布とその平均・分散）
    - 標本分布（標本平均・標本比率の分布、二項分布の正
    規近似、七分布・カイニ乗分布、F分布）
    - 推定（推定量の一致性・不偏性、区間推定、母平均・
    母比率・母分散の区間推定）
    - 仮説検定（p値、2種類の過誤、母平均・母比率・母
    分散の検定［1標本、2標本］）
    - カイニ乗検定（適合度検定、独立性の検定）
    - 線形モデル（回帰分析、実験計画）

## 記述統計学の営為

## Representative value

## Visualization(4 x60K speed)

## Single dataset

- 1変数データ（中心傾向の指標、散らばりの指標、中心と散らばりの活用、時系列データの処理）

**`QL`**


**`QN`**

**`QL`**


**`QN`**


## Multiple dataset

- 2変数以上のデータ（散布図と相関、カテゴリカルデータの解析、単回帰と予測）

**`QL`**


**`QN`**


**`QL`**


**`QN`**


代表値、分散と標準偏差、相関と相関係数、最小二乗法と回帰直線

回帰分析

`[��A����(1)](http://www.aoni.waseda.jp/abek/document/regression-1.html)`

統計には色々な道具があるが、メリットとデメリットを理解してどう使い分けるかが重要。

Simpson’s paradox

### 指数

<aside>
 ある値を基準にして、他の値を基準値に対する**比**で表したもの

異なる時点・地点での数量の比較を

数字は人間が生み出したが、客観的で共通認識を作れて良い

</aside>

https://ai-trend.jp/basic-study/basic/distribution/

積率母関数

[積率母関数とは？モーメントの求め方も解説 | AVILEN AI Trend](https://ai-trend.jp/basic-study/basic/moment-generating-function/)

(以上)二級の本の目次

[３分でわかる！「自由度」の意味（なぜ n-1 なのか）](https://blog.apar.jp/data-analysis/5952/)

- **reproductive_property**
    
    試行回数を無限に増やせば正規分布に近くなるという性質。
    

<aside>
 飛ばしてるけど必ずやりたいこと:確率密度関数の導出

</aside>

degree_of_freedom: 自由に値を取れるデータの数のこと。サンプルサイズnの標本の自由度はnであり、基本的にはサンプルサイズがそのまま自由度となります。


- Arbitrary visualisation
    
    `![1000010601.png](../images/descriptive-statistics-1000010601.png)`
    
    - 不適切な印象操作
        
        `![1000010592.png](../images/descriptive-statistics-1000010592.png)`
        
        `![1000010594.png](../images/descriptive-statistics-1000010594.png)`
        
        `![1000010595.png](../images/descriptive-statistics-1000010595.png)`
        
        `![1000010596.png](../images/descriptive-statistics-1000010596.png)`
        
        `![1000010597.png](../images/descriptive-statistics-1000010597.png)`
        
        `![1000010598.png](../images/descriptive-statistics-1000010598.png)`
        
        `![1000010599.png](../images/descriptive-statistics-1000010599.png)`
        
        `![1000010600.png](../images/descriptive-statistics-1000010600.png)`
        
        `![1000010602.png](../images/descriptive-statistics-1000010602.png)`
        
    - データの改ざん
    
    `![1000010593.png](../images/descriptive-statistics-1000010593.png)`
    

`![1000010552.png](../images/descriptive-statistics-1000010552.png)`

`![1000010545.png](../images/descriptive-statistics-1000010545.png)`

ヒストグラムは量的データを区切っており、質的データと扱いが似ている。

|  | 1var | 2var | 3var |
| --- | --- | --- | --- |
| Qualitative |  | ~~積み上げ棒グラフ~~
~~層別帯グラフ~~
モザイクプロット | モザイクプロット行列？ |
| Quantitative |  | 散布図
条件付散布図は**質量量**とも言える | 散布図行列？ |
| Mixture |  | 質量量: 層別ヒストグラム
~~層別箱ひげ図~~ | 質質量: Heat map |

`![Screenshot 2024-06-23 at 0.30.43.png](../images/descriptive-statistics-screenshot-2024-06-23-at-0-30-43.png)`

Stacked Bar chart, 集合棒グラフ

層別Strip chart

# Box-and-whisker plot, 層別Box-and-whisker plot

# Line-graph

- Mosaic plot
    
    `![1000010549.png](../images/descriptive-statistics-1000010549.png)`
    
    `![1000010548.png](../images/descriptive-statistics-1000010548.png)`
    
    `![1000010547.png](../images/descriptive-statistics-1000010547.png)`
    
    `![1000010546.png](../images/descriptive-statistics-1000010546.png)`
    

# 1-variable

# Multiple-variables

バイオリンプロット

折れ線グラフ

### 量質混在

層別箱ひげ図

層別ヒストグラム

ヒートマップ

# 予測

データセットを要約する（分布と広がりに関するインサイトを与える）。

$\text{Average}$: どこら辺に一番データが集まっているか

$\text{Variance}$: どんくらい中心から離れているか

- classification of research
    - experimental research
    - observational research
- 母集団に関して主張したい仮説とは逆の仮説 (帰無仮説) を立てる
- その仮説が正しいとしたとき、標本調査の平均や割合より算出される検定統計量の分布を考える
    
    
    
    
    ```text
    データの種類 / 対応 / 正規性 / 標本数 / 代表的な手法
    カテゴリー
    ├── 対応なし ─────────── 2群以上 ── カイ二乗検定
    └── 対応あり
        ├────────────────── 2群 ────── マクネマー検定
        └────────────────── 3群以上 ── コクランのQ検定
    その他
    ├── 対応なし
    │   ├── 正規性あり
    │   │   ├── 2群 ────── ウェルチのt検定
    │   │   └── 3群以上 ── 分散分析
    │   └── 正規性なし
    │       └── 2群 ────── マンホイットニーのU検定
    └── 対応あり
        ├── 正規性あり
        │   ├── 2群 ────── 対応のあるt検定
        │   └── 3群以上 ── 反復測定分散分析
        └── 正規性なし
            ├── 2群 ────── ウィルコクソンの符号順位検定
            └── 3群以上 ── フリードマン検定
    ```
    
- 調査結果からその検定統計量の値を計算する
- 検定統計量の出現する確率p値を算出する
- p値があらかじめ定めておいた有意水準 (通常5％) より小さければ、帰無仮説を棄却、大きければ帰無仮説の判定を保留する。

[【完全版】検定方法の選び方｜Staat](https://corvus-window.com/select_hypothesis_testing_by_sanplenum/)

## 統計学は、精緻で美しい道具だ

なぜ「精緻な」をつけたかというと、　「統計学は、単なる道具だ」というと、統計学の基盤をなす数学に対する敬意が欠けると思うからだ。

統計学は「美しい」、しかしこれは陥りがちな罠である。それ自体の体系に目を奪われ、実践する力がなくなってしまうのは好ましくない。

精緻で美しいが、統計学はあくまで道具である。これを忘れないでいよう。

「道具であることを忘れない」ためには、「目的を考え抜く」ことが重要だ。なぜデータを記述するのか？なぜ仮設検定をするのか？そもそもなぜこの調査をやっているのか？常に目的を考えよう。

### テーマの設定

- PPDAC
    
    ### STEP 1 Problem 問題
    
    テーマを設定し、そこでの課題を考え、具体的に問題をとらえる。
    
    ### STEP 2 Plan 計画
    
    1. 問題の重要度を測る指標、その変動に影響を与える要
    因系の指標を決定する。
    2. 明らかにしたい仮説を設定する。
    3. 必要なデータや統計資料は何かを考え、その収集計画を立てる。
    4. 分析の見通しを立てる。
    
    ### STEP 3 Data 収集
    
    1. データや統計資料を集める。
    2. データテーブルに整理する。
    
    ### STEP 4 Analysis 分析
    
    表やグラフを作成したり、代表値を計算したりして、デー
    タや統計資料をまとめる。
    分析では、
    ・全体の傾向をみる
    ・条件の違いやグループに分けて、比較する
    ・２つの変数の関連性をみる
    ・２つの変数の因果関係をみる
    ・時間経過による変化をみる
    ・対象を分類する
    などを行う。
    
    ### STEP 5 Conclusion 結論
    
    1. 分析の結果を読み取る。
    2. 最初の仮説に対して判断する。
    3. 問題の解決策を提案する。
    
1. 仮仮説を設定しつつデータの探索
2. 仮説の設定
3. 必要な情報の収集・記述
4. 仮説検定

# Correspondence, Mapping(Function), Relation

---

# 1dataset

# 1 Size of data

沢山のデータがあると一目では何も考察を得ることができません。

そのため、データを一つの数字で表すことを試みます。

## Average

|  | Excel | Python | Definition | Pros | Cons | Examples |
| --- | --- | --- | --- | --- | --- | --- |
| Arithmatic Mean | `AVERAGE()`
`AVERAGEA()`
`AVERAGEIF()`
`AVERAGEIFS()` | `st.mean()`
 |  |  |  |  |
| Trim Mean | `TRIMMEAN()` |  |  |  |  |  |
| Geometric Mean | `GEOMEAN()` | `st.geometric_mean()` |  |  |  |  |
| Harmonic Mean | `HARMEAN()` | `st.harmonic_mean()` |  |  |  |  |
- Excelに関する補足
    
    `AVERAGEA()`
    
    数字以外のものを0とみなす。
    
    論理値は `TRUE` を1と、 `FALSE` を0とみなす。
    
    `AVERAGEIF()` 
    
    AUG1: Range, AUG2: Condition, AUG3: Value Range
    
    `AVERAGEIFS()`
    
    AUG1: Range, AUG2: Condition, AUG3: Value Range, …
    
- Pythonに関する補足
    
    

### 算術平均（相加平均）

$$
A=\frac{1}{n}\sum_{i=1}^{n}k_{i}
$$

### 三点平均

$$
A=\frac{Q_{1}+2Q_{2}+Q_{3}}{4}
$$

### 加重平均

$$
A=\sum_{i=1}^{n}w_{i}x_{i}\quad(\sum_{i=1}^{n}w_{i}=1)
$$

### 幾何平均

$$
A=\sqrt[n]{x_{1}\times x_{2}\times x_{3}\times ... \times ...x_{n}}
$$

### 調和平均

$$
A=\frac{1}{\frac{1}{n}\sum_{i=1}^{n}\frac{1}{x_{i}}}
$$


## Median

データを小さい順・大きい順に並べた時の、中心の値。もし中心の値が2個ある場合はその平均値。

|  | Excel | Python | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- | --- |
| 中央値 | `MEDIAN()` | `st.median()`
`st.median_low()`
`st.median_high()` |  | 平均値に比べ、外れ値に影響を受けづらい。 |  |  |
- Python
    
    `st.median_low()`は、中央値が二つの数字にまたがる際、二数の平均ではなく小さい方の数字を中央値として返すコマンド。
    
    `st.median_high()`は、中央値が二つの数字にまたがる際、二数の平均ではなく大きい方の数字を中央値として返すコマンド。
    

## Mode

最も頻繁に現れる値。

|  | Excel |  | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- | --- |
| 最頻値 | `MODE.SNGL()`
`MODE.MULT()` |  |  |  |  |  |

## Max & Min

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 最小値 | `MIN()`
`MINA()`
`MINIFS()` | データの中で最も小さい値 |  | 外れ値に影響を受けやすいこと。 |  |
| 最大値 | `MAX()`
`MAXA()`
`MAXIFS()` | データの中で最も大きい値。 |  |  |  |

## Order

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 最大値からカウントしてn番目の値を返す | `LARGE()` | 全てのデータの合計を、データの個数で割る。 |  | 外れ値に影響を受けやすいこと。 |  |
| 最小値からカウントしてn番目の値を返す | `SMALL()` | 最小値と最大値とその周辺の観測値を除いて算術平均をとる。あらかじめ「外れ値」は定義しておく。 |  |  |  |
| 順位を返す | `RANK.EQ()`
※1
`RANK.AVG()`
※2 |  |  |  |  |

# 2 Deviance

## 2.1 変動

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 変動 | `DEVSQ()` | 各データの偏差の2乗、の合計。 |  |  |  |

## 2.2 分散

`赤字の関数`では

- 空のセル
- 文字列
- 論理値

のセルは無視される。

`青字の関数`では

- 空のセルは無視される。
- 文字列は0と見做される。
    
    <aside>
    
    
    この機能のために正しい結果を得られなくなる可能性がある。
    
    </aside>
    
- 論理値は以下のように見做される。
    - `TRUE` が1
    - `FALSE` が0

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 分散（標本分散？） | `VAR.P()`
`VARP()`
`VARPA()` | 変動をデータの数で割ったもの。
各データの偏差の2乗、の平均。 |  |  |  |
| 不偏分散（標本分散？） | `VAR.S()`
`VAR()`
`VARA()` | 引数の数値を正規母集団と見做して**不偏分散**（母集団の分散の推定値）を求める。 |  |  |  |

<aside>
 The `.P` in `VAR.P()` stands for "Population", which means the function calculates the variance for the entire population.

The `.S` in `VAR.S()` stands for "Sample", which means the function calculates the variance for a sample of the population.

</aside>

## 2.3 標準偏差

`赤字の関数`では

- 空のセル
- 文字列
- 論理値

のセルは無視される。

`青字の関数`では

- 空のセルは無視される。
- 文字列は0と見做される。
    
    <aside>
    この機能のために正しい結果を得られなくなる可能性がある。
    
    </aside>
    
- 論理値は以下のように見做される。
    - `TRUE` が1
    - `FALSE` が0

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 標準偏差（標本標準偏差？） | `STDEV.P()`
`STDEVP()`
`STDEVPA()` | 分散の平方根。標本の標準偏差を求める。 |  |  |  |
| 不偏標準偏差（標本標準偏差？） | `STDEV.S()`
`STDEV()`
`STDEVA()` | 引数の数値を正規母集団の標本とみなして、**不偏標準偏差**（母集団の標準偏差の推定値）を求める。 |  |  |  |

## 2.4平均偏差

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 標準偏差 | `AVEDEV()` | データの散らばり具合を表す値。平均偏差が大きいほど散らばり具合が大きい。 |  |  |  |

## 2.5 四分位数

中央値と同様に、ちょうど良い値がない場合は補間（境界にある2つの値の平均をとること）が行われる。

**Excel**

- 文字列
- 論理値
- 空のセル

は無視される。

`QUARTILE()`と `QUARTILE.INC()`は互換可能。

`.INC`は “Include”の略で、0と100を含むことを表す。

`.EXC`は “Exclude”の略で、0と100を含まないことを表す。第二引数で0や4を指定すると `[#NUM!]`を返す。

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 第0四分位数=最小値 | `QUARTILE(_, 0)`
`QUARTILE.INC(_, 0)` |  |  |  |  |
| 第1四分位数 | `QUARTILE(_, 1)`
`QUARTILE.INC(_, 1)`

`QUARTILE.EXC(_, 1)` |  |  |  |  |
| 第2四分位数=中央値 | `QUARTILE(_, 2)`
`QUARTILE.INC(_, 2)`

`QUARTILE.EXC(_, 2)` |  |  |  |  |
| 第3四分位数 | `QUARTILE(_, 3)`
`QUARTILE.INC(_, 3)`

`QUARTILE.EXC(_, 3)` |  |  |  |  |
| 第4四分位数=最大値 | `QUARTILE(_, 4)`
`QUARTILE.INC(_, 4)` |  |  |  |  |

Both average deviation (or mean absolute deviation) and standard deviation are zzmeasures of dispersion in a dataset, meaning they describe the spread of the data points.

The average deviation is calculated by taking the average of absolute differences between each data point and the mean of the dataset.

The 'absolute difference' is the absolute value of the difference between two numbers. It is the positive value of the subtraction of two values, regardless of which number is larger. It's a measure of the distance between these two values on the number line.

On the other hand, the standard deviation is calculated by taking the square root of the average of the squared differences from the mean.

The primary difference between the two lies in how they handle outliers. The standard deviation is more sensitive to outliers because it squares the differences. This means that a large outlier could significantly affect the standard deviation. The average deviation, by using absolute differences instead of squares, is less influenced by outliers.

# 3 Misc

## 歪度・尖度

|  | Excel | 定義 | メリット | デメリット | 例 |
| --- | --- | --- | --- | --- | --- |
| 歪度 | `SKEW()`
`SKEW.P()` |  |  |  |  |
| 尖度 | `KURT()`
 |  |  |  |  |

$$
\frac{n(n+1)}{(n-1)(n-2)(n-3)}\sum(\frac{x_{i}-\bar{x}}{s})^{4}-\frac{3(n-1)^{2}}{(n-2)(n-3)}\\{}\\n:標本の数\\x_{i}:各データの値\\\bar{x}:算術平均\\s: 標準偏差
$$

---

# Statistical correspondence

### not statistically correspondent

主体に注目！

異なる個体に対してそれぞれの条件で測定したという意味になります．

個体の属性（年齢や性別など）による差を比較する際に用いるデータ。

- ex
    
    社会人の男性・女性ごとにアンケートして得られたデータ
    
- ex
    
    年代ごとのワインに対する味覚調査で得られたデータ
    
    年代ごとのワインに対する味覚調査
    

### statistically correspondent

条件に注目！

同一の個体に対してそれぞれの条件で測定したという意味になります。方法論・条件の要因を調べることができる。

時間経過やイベントの発生前後での差を比較する際に用いるデータ。

- ex
    
    社会人に5年前の年収と現在の年収を調査した結果，得られたデータは対応のあるデータとなります．
    
- ex

---

# Statistical relation between multiple variables

`![1000010604.png](../images/statistical-relation-between-multiple-variables-1000010604.png)`

# Quantitative - Quantitative

## Visualization

## 相関係数

## 共分散

# Quantitative - Qualitative

相関比

# Qualitative - Qualitative

クラメールの連関係数

---

# SV QL

# Bar chart,

カテゴリの度数。

見やすい順に並べ替えられる。

「全体の中で占める割合」はわからない。

# Pareto chart

->Relative frequency知りたかったら、Pareto chart使う！

カテゴリを度数が大きい順に並べ、その割合を折れ線グラフで描く。

Pros: どの項目がどれくらい影響したか分かる。ボトルネックがわかる。

Cons: 縦軸が左右で分かれるため見づらい。

# Pie chart=面積が大事

割合を知りたい時

Cons: Pie chart 同士を比較することは困難

# Strip chart

# SV QN

ヒストグラム

箱ひげ図

折れ線グラフ

バイオリンプロット


# MV QL
# MV QN
