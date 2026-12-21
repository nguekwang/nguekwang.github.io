---
title: '[EXP]Statistics and Math'
genre: math
---

フェルミ推定・ケース問題・統計学の美しい有機的繋がりコンサル就活は知的で面白い

# 内面

データセットの**平均**（期待値）と**分散**（標準偏差）と、確率変数のそれらはやや異なるもの。FrequentismとBeyesianismの関係と同じ？

### Statistics of Datasets vs Theoretical Statistics of Random Variables:

- **Mean and Variance of Datasets:** These are calculated based on the actual values obtained from the data. They are sometimes referred to as "sample mean" and "sample variance."
- **Expected Value and Variance of Random Variables:** These are theoretical values defined based on the probability distribution. They are sometimes referred to as "population mean" and "population variance."

The sample mean and sample variance are considered estimators of the expected value and variance of random variables, but due to the finiteness of the sample data, they may not completely match the population parameters.

### 2 Relationship between Frequentism and Bayesianism:

- **Frequentism:** Interprets probability based on long-term frequency. It considers the parameters of the population to be fixed and estimates these parameters from the data. For frequentists, parameters are constants and are estimated based on the data.
- **Bayesianism:** Interprets probability as a degree of subjective belief. It treats parameters themselves as random variables and updates the posterior distribution based on prior distribution and data. For Bayesians, parameters have uncertainty as beliefs about them change with the data.

### Data type

- Data type in computer science
    - Boolean
    - Integer
    - Float
    
    …
    
- Data type in algebra
    
    group, ring, field
    

尺度がもつ情報量のイメージ

| 尺度 | 情報 |
| --- | --- |
| 名義尺度 | 区別 |
| 順序尺度 | 区別 + 順序 |
| 間隔尺度 | 区別 + 順序 + 加減法 |
| 比例尺度 | 区別 + 順序 + 加減法 + 四則演算 |

```mermaid
flowchart TD
	DataNode[Data]
    DataNode --> QualitativeData[Qualitative Data]
    DataNode --> QuantitativeData[Quantitative Data]
    QualitativeData --> NominalScale[Nominal Scale]
    QualitativeData --> OrdinalScale[Ordinal Scale]
    QuantitativeData --> IntervalScale[Interval Scale]
    QuantitativeData --> RatioScale[Ratio Scale]
```

**Nominal**

- 性別
- 名前

**Ordinal**

- 1年生, 2年生, 3年生, …
- 

**Interval**

- 

**Ratio**

- 

## データも確率変数も、「中心」と「散らばり」を出す！

## Probability


Frequentism: Population parameterをInvariableとして扱う

### Descriptive

データの特徴を把握する

<-データの要約[統計量]/可視化[グラフ化]

<-データの加工・整理


### Inferential

標本から母集団の特徴を把握する


ベイズの定理

ベイズ理論の応用

母数、展開公式、

# 外面


`![Screenshot 2024-07-02 at 1.39.37.png](../images/exp-statistics-and-math-screenshot-2024-07-02-at-1-39-37.png)`
