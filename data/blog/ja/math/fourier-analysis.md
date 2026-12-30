---
title: フーリエ解析
---

複雑な関数・現象を扱いやすい三角関数を基準に考える、というもの。

フーリエ級数とフーリエ変換。前者にエッセンスが詰まってる。「全ての関数でできるか？」というのが大きな問。

一般に数学では、ある関数の性質を知りたい時により基本的な関数系で級数展開する。

大きい次数の

f(x)が無限回微分可能ならxの冪乗の関数で級数展開。

- べき乗
- 無限回微分可能ならxのべき乗、なんで？
    
    微積の演習に入ったら出てくるかな…?    
    

f(x)が周期関数

- 周期関数
    
    f(x+a)=f(x)となる関数。
    （aは周期）
    
-

---

# フーリエ変換

[関数](https://en.wikipedia.org/wiki/Function_(mathematics))を周波数成分に分解する[数学的な](https://en.wikipedia.org/wiki/Mathematics)[変換](https://en.wikipedia.org/wiki/Integral_transform)であり、その周波数成分は変換の出力である周波数の関数によって表される。最も一般的には[時間](https://en.wikipedia.org/wiki/Time)または[空間](https://en.wikipedia.org/wiki/Space)の関数が変換され、それぞれ[時間周波数](https://en.wikipedia.org/wiki/Frequency)または[空間周波数](https://en.wikipedia.org/wiki/Spatial_frequency)に依存する関数が出力される。この過程は[*解析*](https://en.wikipedia.org/wiki/Analysis)とも呼ばれる。応用例としては、楽音の[和音](https://en.wikipedia.org/wiki/Chord_(music))の[波形](https://en.wikipedia.org/wiki/Waveform)を、それを構成する[音高](https://en.wikipedia.org/wiki/Pitch_(music))の[強度](https://en.wikipedia.org/wiki/Sound_intensity)によって分解することが挙げられる。*フーリエ変換*という用語は、[周波数領域](https://en.wikipedia.org/wiki/Frequency_domain)表現と、周波数領域表現を空間または時間の関数に対応付ける[数学的操作](https://en.wikipedia.org/wiki/Operation_(mathematics))の両方を指す。

関数のフーリエ変換は、元の関数を構成する[複素正弦波](https://en.wikipedia.org/wiki/Euler%27s_formula)を表す[複素数値関数](https://en.wikipedia.org/wiki/Complex-valued_function)である。各周波数について、[複素数値](https://en.wikipedia.org/wiki/Complex_number#Modulus_and_argument)の大きさ（[絶対値](https://en.wikipedia.org/wiki/Absolute_value#Complex_numbers)）は、その周波数をもつ構成要素としての複素[正弦波](https://en.wikipedia.org/wiki/Sine_wave)の[振幅](https://en.wikipedia.org/wiki/Amplitude)を表し、[複素数値の偏角](https://en.wikipedia.org/wiki/Argument_(complex_analysis))はその複素正弦波の[位相オフセット](https://en.wikipedia.org/wiki/Phase_offset)を表す。ある周波数が含まれていない場合、その周波数における変換の値は0となる。フーリエ変換は時間の関数に限定されないが、元の関数の[定義域](https://en.wikipedia.org/wiki/Domain_of_a_function)は一般に[*時間領域*](https://en.wikipedia.org/wiki/Time_domain)と呼ばれる。[フーリエ反転定理](https://en.wikipedia.org/wiki/Fourier_inversion_theorem)は、周波数領域表現から元の関数を再構成する*合成*の過程を与える。

周波数
