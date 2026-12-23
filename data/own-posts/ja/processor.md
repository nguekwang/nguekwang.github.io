---
title: Processor
genre: computers
---

## pc




# プロセッサ: コンピュータの「脳」


**プロセッサ**(一般的には「CPU」)は、コンピュータにおける脳のような役割を果たします。あるいは、むしろコンピュータ自体のことと言っても過言ではありません。


## 評価


プロセッサの性能を数値で表す方法を説明します。


## 分類


プロセッサには様々な種類があります。それを分類します。


## 機能


一定の手順に基づいてデータ・命令を変換・演算・加工する機能を持った装置・ソフトウェア・システムの総称。特定の用途に特化したCPUでは、用途を接頭語とした名称がしばしば付けられる。


## 設計思想


現代、プロセッサをどのように設計するかには主に2つの思想があります。


## 歴史


プロセッサの壮絶な過去を振り返ります。


---

## evaluation




# Evaluation and acceleration of CPU


CPUの性能を数字で表す方法を理解しましょう！


## 1 CPUによって変わる数字


### 1.1 頭の回転の速さ

- **クロック周波数**(**Clock Frequency**)単位はHz(N回/秒)。
- **クロックサイクル周期**(Reciprocal): time required for 1 clock cycle(N秒/    回)

### 1.2 命令を処理する効率

- **CPI**(**C**lock **P**er **I**nstruction)(1回/命令)。小さいほど効率よく処理できる。

## 2 1をまとめて一つの値で表す


**M**illion **I**nstructions **P**er **S**econd


$$
MIPS(100万回/秒) = \frac{1}{CPI}(命令/回)\times クロック周波数(回/s) \div 1M
$$


## 3 命令の多様性を考慮した数値


しかし、実際のプログラムでは、必要なクロック数は命令よって異なります。そこで、**よく使う命令ほど大きく反映され**、**あまり使わない命令ほどあまり反映されない**計算をしたものが**命令ミックス**です。
命令ミックス(出現頻度(%)を（重み付け）する。)
重みづけされる対象はMIPSです。


## 4 部品の個数


コア数


[CPUのクロック数やコア数](https://www.pc-koubou.jp/magazine/23926)


コア数は作業を分担できる数
コア数はその1つのCPU内にあるコアの数を表します。コア数が多ければ多いほど、処理速度が上がります。


「シングルコア」と「マルチコア」の違い
CPUのコア数には、大きく分けて「シングルコア」と「マルチコア」の2種類があります。


シングルコアは、1つのCPUに対して1つのコアが内蔵されているCPUで、「マルチコア」は、1つのCPUに複数のコアが内蔵されたCPUを指します。マルチコアは、作業量を複数のコアに分散させられるため、1つのコアの作業量をシングルコアよりも削減でき、1コアあたりの発熱量や消費電力量を抑えられるメリットもあります。


かつては1CPUにつき1コアのシングルコアが主流でしたが、大手半導体メーカーのIntel®とAMDが2005年6月に同時に、CPU内にコアが2つ搭載された「デュアルコア」と呼ばれる製品を発表したのがきっかけで、1つのCPUにつき複数のコアが搭載されるようになりました。


コア数の数え方は「～コア」となるため、2つの場合は2コア、4つの場合は4コアという表現になります。2コアは「デュアルコア」、4コアは「クアッドコア」、6コアは「ヘクサコア」、8コアは「オクタコア」と呼ばれます。


第12世代のIntel Core
プロセッサーからPコアとEコアの2種類が搭載
マルチコアが主流となったのと並行して、IntelのIntel® Core™ iシリーズの第12世代からは、従来の処理性能に優れたPコアとあわせて、電力効率を重視して設計されたEコアが搭載されました。


Pコアが動画編集や演算処理などの高負荷なタスクを受け持つのに対して、Eコアはバックグラウンド処理を行います。


また、Eコアは省電力性に優れており、第12世代からPコアと同時に搭載されたことで、性能と低消費電力の両立が可能となりました。


CPUのスレッド数は1つのCPUが同時実行できるプログラム数
スレッド数とは1つのCPUが同時に実行することのできるプログラムの数のことを示します。


スレッドは英語のThreadから由来しており、「より糸」「脈路」「筋」といった意味を持ちます。


シングルスレッドorマルチスレッド
スレッドは「シングルスレッド」と「マルチスレッド」の2つに分類されます。


「シングルスレッド」は一つの実行プログラムを一つのスレッドで行い、処理を並行で行わない形式のことを指します。一方「マルチスレッド」は複数の処理を並行で行うことを表します。近年のCPUは大方「マルチスレッド」で対応しています。


マルチスレッドは並行でプログラムを実行することができるため、マルチスレッドに最適化されたアプリケーションであれば早い処理速度で動作させることが可能です。


CPUの「クロック周波数」とは
クロック周波数は指示を処理するスピード
クロック周波数はCPUが指示されたことを処理できるスピードのことをいいます。コア数、スレッド数と同様に、CPUの性能を示す指標の一つです。


コンピューターの世界では、情報を0と1の2つの数字で表現します。これは電気のON（1）とOFF（0）の切り替えを行っているためです。このONとOFFの切り替えが早ければ早いほど処理スピードも上がるという仕組みです。


単位はHz。1秒間で何回振動したか
クロック周波数はHz（ヘルツ）という単位で表され、1秒間に何回振動したかを表す単位です。CPUが1秒間に何回ONとOFFの切り替えが可能かを示す指標という理解でよいです。


例えば、最新のCPUはクロック周波数が3GHzである場合、1秒あたり約30億回ONとOFFの切り替えを行っているということになります。


コア数、クロック周波数、スレッド数の確認方法
パソコンなどを購入する際に、企業の公式ホームページや比較サイトなどで、パソコンのスペック表に記載されていることがあります。


一方で現在、使用されているパソコンからそれぞれの数を確認できることは意外に知られていないかもしれません。これより、コア数、クロック周波数、スレッド数の詳しい確認方法についてWindowsとMac別に紹介します。


Windowsでの確認方法
まずは、Windows11で確認する方法を紹介します。


複数の方法で確認できるので、実行しやすいもので確認してみてください。


「システム情報」からの確認
Windows11の場合、左下のタスクバー上にある検索入力欄に「システム情報」と入力すると、「最も一致する検索結果」に「システム情報」が表示されますのでクリックします。


クリックすると、「システム情報」アプリが表示されプロセッサという欄にCPUの情報が記載されています。


cpuコア数_1.png
例えば「Intel(R) Core(TM) i5-7300U CPU @ 2.60GHz、2712 MHz、2個のコア、4個のロジカル プロセッサ」と記載されている場合、それぞれ


2.60GHz・・・クロック周波数
2個のコア・・・コア数
4個のロジカルプロセッサ・・・スレッド数
を表しています。


「タスクマネージャー」からの確認
Windows11の場合、左下のタスクバー上にある検索入力欄に「タスクマネージャー」と入力すると、「最も一致する検索結果」に「タスクマネージャー」が表示されますのでクリックします。または「Ctrl」と「Alt」と「Del」を同時に押すと、「タスクマネージャー」という項目が表示されますのでクリックします。


すると「タスクマネージャー」のアプリケーションが開きます。


cpuコア数_4.pngのサムネイル画像


左横の「パフォーマンス」を選択すると基本速度（クロック周波数）、コア数、論理プロセッサ数（スレッド数）をそれぞれ確認することができます。


「PowerShell」からの確認
Windows11の場合、左下のタスクバー上にある検索入力欄に「Windows PowerShell」と入力すると、「最も一致する検索結果」に「Windows PowerShell」が表示されますのでクリックします。


するとWindows PowerShellと呼ばれるコマンドプロンプトのような画面が表示されます。


cpuコア数_2.pngのサムネイル画像


コマンドに以下の項目を入力するとコア数とスレッド数を取得できます。


コマンド：WMIC CPU Get NumberOfCores,NumberOfLogicalProcessors


Macでの確認方法
ここまでWindowsでの確認方法を紹介しましたが、Macでのコア数、スレッド数、クロック周波数の確認方法も紹介します。


画面右上のリンゴマークのアイコンをクリックして、「このMacについて」をクリックします。


すると、MacOSに関する情報が記載されているポップアップが表示され、プロセッサ欄にクロック周波数が「oGHz」という表記で記載されています。


さらに、「システムレポート」をクリックするとコア数などの詳細な情報を確認できます。


CPUでパソコンを選ぶ際のポイント、見方


コア数とクロック周波数に特に注意
CPUを選ぶ際のポイントとして、特に気にするべきなのはコア数とクロック周波数です。パソコンの用途と使い方によって、コア数ないしクロック周波数のどちらをより重視するべきかが変わります。例えば、CPUへの負荷が高いとされる動画編集や3Dモデリング、ネットゲームを行う場合は、CPUの上位モデルを選ぶとよいでしょう。8コア（オクタコア）以上のCPUを選べば間違いないです。


ネットの閲覧やWeb会議、文書編集を主に利用される場合は、コストパフォーマンスを加味すると2～6コアの下位、ミドルレンジモデルのCPUで十分です


CPUはメーカーやブランドから選ぶのも方法の一つ
CPUは、コア数・スレッド数だけでなく、IntelやAMDなどのメーカー・ブランドから選ぶのも方法の一つです。


---

## classification



- GPU

CPUにグラフィックの機能が入っていない製品が多くあり、 その場合はグラフィックボードを別途用意する必要があります。


【参考】


[グラフィックボードとは？初心者にもわかりやすく解説  - 法人様向けパソコンならドスパラプラス](https://dosparaplus.com/library/details/000636.html)


---

## designConcept

||**CISC**(Complex Instruction Set Computer)|**RISC**(Reduced Instruction Set Computer)|
| --- | --- | --- |
|直観的な説明| Implements complex processes | Limited but powerful |
|定義| Complex instruction set computer | Reduced instruction set computer |
|構造| Micro-programを内蔵
->高機能な命令が実現できる | Wired logic(Physical)
->全てのinstructionをハードウェア的に実装 |
| Type of instruction | Complex and extensive | Simple and minimal |
| Quality of instruction | High functionality | High speed per instruction |
| Machine language implementation | Easy | Difficult |
| Add/change of instruction | Easy | Difficult |
| Speed of instruction | Slow | Fast |
| 命令による実行速度のばらつき | High | Low |


---

## functionality




# 単一プロセッサ


## 1 逐次制御方式


1ステージずつ命令を実行し、一つの命令が完了したら次の命令を実行する。問題: 一つの命令をしている間、他のステージで使うCPUは何もしていないので無駄が多い。


## 2 パイプライン方式


トヨタ生産方式のような流れ作業をプロセッサ上で行う。
問題: パイプライン処理が、以上に書いたようにスムーズに進めば良いが、分岐命令を実行すると、途中から命令が二つになったり、ある命令の実行内容がそれ以前の命令の実行結果に依存するものだったりする場合、処理が乱れてしまう。このようなpipline hazardを特に制御ハザード(分岐ハザード)という。


## 3 スーパパイプライン・スーパスカラ


パイプラインをさらに強化する2つの方法。

- スーパパイプラインは処理を細分化することによって、
- スーパスカラは同時に処理するユニットの数を増やすことによって、強化する。

## 4 VLIW


プログラムのコンパイルの段階で、一つの長い命令にする。


# 複数プロセッサ/並行プロセッサシステム


以上のように、個々のプロセッサの性能を上げるだけでは総合的な性能の向上は見込めなくなってきた。そこで、複数のプロセッサをつなげることで高速化を図る。


# バイトオーダー


命令データ(処理・オペランド)がどのようにCPUや主記憶装置の間でやり取りされる際、データを格納する順番(方向)が異なります。なぜそのようなことが起きているのか、どのように使い分けられているのか理解します。


---

## f singleProcessor




## Execution


(命令とオペランドを実行)
演算装置の汎用レジスタ内の対象データを演算装置ALUで演算し、結果を汎用レジスタに格納。

1. プログラム（命令列）はバイナリデータとしてメインメモリ（主記憶装置/RAM）に格納されている。
2. フェッチ動作: Adress(現在の実行位置であるメモリ上の番地)から、次に実行する命令コードをCPU内部の高速な記憶装置であるregisterに読み出す
3. その内容を実行するにはどの回路にどのような動作をさせれば良いかを決定する（デコード）。これに基づいてデコーダは様々な回路に制御信号を発し、メモリから必要なデータを取り寄せたり、レジスタや演算器（ALU）などに必要な操作を指示する。最後に処理結果をメモリに格納して一回の命令実行サイクルは終了となり、次の命令の実行に取り掛かる
- decode in general

decode: encodingによりcompressed filesの解凍や、暗号化されたデータを復号すること


decoder: hardware or software

- Clock generator

Coordinates the CPU's activities and determines its operating speed

- **control device**
- Control Unit (CU)

Coordinates the CPU's activities by sending control signals to other parts, executing program instructions, and managing the fetch-decode-execute cycle


命令を解釈し、コンピュータの動作を制御。

- **memory inside processer**

command and data wo temporalily preserve suru basho.

- Program counter

(プログラムカウンタ・プログラムレジスタ・命令アドレスレジスタ・命令カウンタ)


次に実行する命令のアドレスを格納する

- instruction register(IR)

次の命令が入ってるメモリのアドレスを格納する

- Instruction field

命令を格納

- Operand field

対象データのadressを格納

- Index register

address修飾


連続したデータの取り出しを使うために増分を格納


[in index adress style]        基準adressを記憶

- Base register

address修飾


[in base adress style]        基準adressを記憶


先頭アドレスを保持する

- Accumulator (oblete)

演算対象や演算結果を記憶

- General-purpose register

用途を限定せず、一時的な価の保持・アキュムレータの代わりに使用

- Registers

Small, fast memory units within the CPU that hold specific information[1]. Key registers include

- Program Counter (PC)

Holds the address of the next instruction

- Accumulator (ACC)

Stores calculation results

- Memory Address Register (MAR)

Holds memory addresses

- Memory Data Register (MDR)

Holds data to be stored or retrieved

- Current Instruction Register (CIR)

Stores the current instruction

- **instruction decoder**

命令解読器
汎用レジスタのデータをALUで実行
命令レジスタの命令の中身解読

- **computing device**

データの計算や演算処理。

- ALU(Arithmetic Logic Unit)

arithmetic(四則演算) and logical operations(comparison)

- 汎用レジスタ
- (base register)
- (index register)

---

## f sequentialControl




# Execution of instruction


命令実行の4つのstage(**命令取り出し**/**解読**/**オペランド読み出し**/**命令実行**)からなる。
以下の1つ1つをステージと呼ぶ。


## Instruction fetch(命令とオペランドをフェッチ)


プログラムカウンタ-命令を取り出して命令レジスタに. MemoryからCPUへ命令とオペランドをとってくる

1. プログラムカウンタに格納されたアドレスの命令をfetch
2. 命令にinstruction fieldとoperand fieldがあるが、それぞれinstruction registerに格納
3. program counter値を1増

メモリ(主記憶装置)とやりとりをする。主記憶に格納された命令を順番に取り出して実行する方式。ノイマン型。Von Nemann Bottleneck


## Decode


(命令を処理)命令をデコーダで解読し、ALUに処理内容を伝える信号を飛ばす

1. instruction register instruction fieldに格納された命令コードをdecoderで解読
2. 演算装置に信号を飛ばすなどする

## Operand fetch


(オペランドを処理/:命令部がデコーダで解読されて演算処理へ信号)
オペランド部にデータを指定してもらって汎用レジスタにデータを送る、
Operand部にadressが格納されているので、そのメモリのデータを演算装置の汎用レジスタに格納する。


命令デコーダのオペランド（対象データ）フィールドでは、（データ量が多いから）様々な方法で工夫してアドレスを指定してある。

- effective address
- addressing mode

オペランド部は、色々な方法で対象データ指定する


[https://youtu.be/qCYXgbMzhLA?si=Xq-Wb3xOplSk5gXy](https://youtu.be/qCYXgbMzhLA?si=Xq-Wb3xOplSk5gXy)

- immediate addressing

オペランド部に対象データそのもの自体を格納する

- direct addressing

operand部に、メモリadressを格納する

- indirect addressing

operand部に入ってるのはadress
そのadressにもadressが格納されている
データの変更の自由度がより高くなる。

- indexed addressing

operand部の値 + index registerの値 = この値はadress。                                index registerは等間隔で増えていく。                                プログラミングで多い、連続したデータを扱う時に便利。

- base addressing

computing deviceにbase registerがある場合


プログラムが補助記憶装置から主記憶装置に移された時の先頭adressを記憶しているので、メモリのどこに来ても、プログラムのデータ自体が連続してくっついていれば、base adress + operand部のnumberのadressに格納されているデータは常に同じになる。                                相対的に同じで便利。


ベースレジスタがない場合、プログラミングカウンタで代用する。

- relative addressing

operand + program counter
ベースレジスタを持たないCPUのベースアドレス指定方式の代わり。
実行する命令を一時的に記憶


---

## f pipeline




パイプライン方式


**一つのCPUで**複数の命令を少しずつ段階的にずらしながら同時実行する。一つの命令の実行中に次の命令の実行を始めてしまうことで高速化を図る。

- 自動車のライン生産方式の例

    自動車工場では、一つの車を0から100まで作ってから次の車を作る、ということはせず、処理過程毎に行う。


**Pipelineで実行した時の時間を表す式**


N個の命令をD個ずつ同時に実行できるパイプラインで処理する際にかかる時間


具体的には、命令の数Nを同時に実行できる最大命令数Dで分割し、それにパイプラインピッチPをかけています。そして、各分割されたグループ（パイプラインステージ）を1ピッチずつ処理する時間を合計しています。


$$
\rm Time\ required\ to\ execute\ in\ N\ pipelines=P(N+D-1)
$$

- Nが10、Dが2、Pが1ピッチの場合

    この場合、10個の命令を2個ずつ同時に処理できるパイプラインで処理するのに、合計で11ピッチの時間がかかることを意味します。


    $\rm{Timerequired\ to\ execute\ in\ N\ pipelines} = P(N+D-1) = 1(10+2-1) = 11ピッチ$


$P:$ Pipeline Pitch (※Pipelineの各ステージは1pitchで処理されるとする。CSやEngineeringの分野では、周期的な出来事やプロセスの間隔)パイプラインの各ステージが1ピッチで処理される時間


$N:$ Number of instructionsパイプラインで処理する命令の総数


$D:$ 同時に実行できる最大命令数=1命令のステージ数に一致パイプライン内で同時に実行できる命令の最大数


clock pitchはプロセッサクロックの周期を指し、ディスクのトラックピッチはディスク上のトラック間の距離を表します。


# パイプライン・ハザード(Pipeline hazards)


パイプライン処理を行うことによって起こる、プログラム処理の乱れのことです。
Pipeline processがスムーズに動作せず、先読みした命令が無駄になったり、待ち合わせが発生したりと、処理の乱れが起きる。


## Control hazard(Branch hazard)


## Structural hazard


ハードウェア資源の競合に起因する乱れ。


## Data hazard


後続の命令で用いるデータが、他の命令の結果待ちになるパイプライン処理の乱れ。


パイプラインのstageを細分化して増やすことで高い周波数で動作できるようにし、さらなる高速化を図る。


Pipeline processingを行う回路を複数持たせることで、全く同時に複数のpipelineを走らせること。パイプラインを複数本用意して高速化。実行段階で実行可能の命令を複数のパイプラインに振り分ける。


# ハザードへの対策

1. 分岐処理をなるべく減らす。
2. **分岐予測->投機実行**で対応する。
3. 分岐命令の前にある命令の中で分岐命令の後に移動しても結果が変わらない命令のいくつかを分岐命令の後に移動して、その命令を無条件に実行した後、実際の分岐を行う。
- 分岐予測と投機実行

命令が固定長(?)なので各命令の実行時間を均一化できる->パイプライン制御を効率的に行える。


---

## f vliw




**VLIW(very long instruction word)**


同時に実行可能な命令をコンパイルの段階で1つの長いcomposed instructionにしてしまうこと。


---

## f parallelProcessing




# M.J.Flynnによる分類


|                          | **Single Instruction**           | **Multiple Instructions**                                           |
| ------------------------ | -------------------------------- | ------------------------------------------------------------------- |
| **Single Data-stream**   | SISD                             | MISD                                                                |
| **Multiple Data-stream** | SIMD 同一命令を複数のデータに適用し、同一の処理を並列の実行 | MIMD 複数のprocesserを結び、それぞれのprocesserに異なる命令を振り分け、それぞれで異なるデータを並行して扱う方式 |


### アダムールの法則


$$
\text{Speedup} = \frac{1}{(1 - P) + \frac{P}{N}}
$$


### If memory is combined or not


**Loosely-coupled**: sharing memory (and the OS that operates it)


many-to-many


**Tightly-coupled**: not sharing memory (and the OS that operates it)


one-to-many






/b/cs/multiprocessors_1.png


/b/cs/multiprocessors_2.jpg

- Multiple processors(**Parallel processing, Multi-processor system**)

    **whether**


    ```mermaid
    graph TD
      q{"How roles are asigned"}
      smp["Symmetrical Multiple Processor"]
      amp["Asymmetrical Multiple Processor"]
      q -->|それぞれのプロセッサに対して役割を決める| smp
      q -->|全てのプロセッサを同等に扱う| amp
    ```


    多対多は、数が多いほど性能が良い。


    一対多は、メモリへのアクセスが競合してしまうので多くても性能の良さに比例はしない。


    **それぞれのprocesser**


---

## history




コア数の多い上位モデルもあり、またコスパの良い6コア8コアが多くラインナップされています。

- Intel

アメリカ カリフォルニア州に本拠地を置く世界的な半導体メーカー。現在、一般向けCPUのシリーズは上位モデルから、


**Core i9**


**Core i7**


**Core i5**


**Core i3**


**Pentium**


**Celeron**

- AMD

アメリカ カリフォルニア州に本拠地を置く半導体メーカー。


CPUでは Ryzen（ライゼン）、ハイエンドデスクトップ向けでは Threadripper（スレッドリッパー）のブランドを展開


デスクトップ向けプロセッサとして上位モデルから順に


**Ryzen 9**


**Ryzen 7**


**Ryzen 5**


**Ryzen 3**


を展開


グラフィックボードであるRADEON（ラデオン）シリーズのGPUも製造

数の表現・浮動小数点・シフト演算・集合・論理演算・情報量などは [math.md](../math/) を参照。

## Memory

## overview

記憶階層, 高速なものほど高価
`![Memory Hierarchy](../images/mr-memory-hierarchy.jpeg)`
Classification of memory
- RAM
(rondom-access Memory), volatile(揮発性を持つ、電源を切ったらデータが消える)
読み書きどちらも可能
|  | **DRAM** | **SRAM** |
| --- | --- | --- |
| 使用する回路 | Condenser | Flipflop circuit |
| Refresh | Necessary | Unnecessary |
| Speed | Low | High |
| Integration density | Hish | Low |
| Price | Cheap | Expensive |
| Often used in … | **Main Memory** | **Cache Memory** |
### DRAM
コンデンサに電荷を蓄えてビット情報を記憶
コンデンサは放っておくと電荷が抜けてしまう
定期的にリフレッシュ動作が必要
仕組みが単純なので集積度が高く、価格も安い。
(dynamic) d-ra=M
記憶構造
メモリセル(回路)
1つのコンデンサ(キャパシタ)と1つのトランジスタで情報保持。

コンデンサに蓄えた電荷の有無で1ビットの情報を保持。

電荷は時間が経つと放電してしまうので、リフレッシュ(定期的に情報を読み出し、再度書き込み)が必要。


sramよりアクセスは低速だが、メモリセル構造が単純なので高集積化と低価格での大容量化が可能

- SDRAM
- DDR SDRAM
- DDR2 SDRAM
- DDR3 SDRAM
- DDR4 SDRAM

### SRAM

Flip-flop

非常に高速だが、価格が高い、小容量のキャッシュメモリとして用いらられるメモリ。

記憶内容を保持するのに、リフレッシュ動作は不要。

一旦set側に1が入力されると、Reset側に1が入力されるまで延々と1を出力し続ける。

### Explanation of SRAM (Static RAM)

**SRAM (Static RAM):**
SRAM is used as a high-speed but expensive, low-capacity cache memory compared to DRAM. Unlike DRAM, SRAM does not require a refresh operation to retain its data.

**Mechanism:**
SRAM uses a circuit called a "flip-flop circuit" to store bit information.

- When "1" is input on the "Set" side, it keeps outputting "1" until "1" is input on the "Reset" side.
- Therefore, a refresh is unnecessary.

### Table: Summary of SRAM Characteristics

| Used Circuit | Refresh Operation | Speed | Integration Level | Cost | Main Usage |
| --- | --- | --- | --- | --- | --- |
| Flip-Flop Circuit | Not Required | High | Low | High | Cache Memory |

(static) s-ra=M

- メモリセル(回路)

フリップフロップ(複数のトランジスタ)で情報保持

the structure is complex

->高集積化しずらい/ビット単価が高い。

でも、dramより高速アクセス可能

高集積化:1つのチップの上に何層ものメモリセルを搭載し、より小さなチップで大容量化すること。

- ROM

理想を言えば、コンピュータでは不揮発性があった上で、読み書きできてほしい。かつて、不揮発性といえばROMしかない暗黒時代があった…必要な機能=CPUにとって必要な機能

- BIOS

The BIOS (Basic Input/Output System) is firmware stored on a small memory chip on the motherboard of a computer. It is the first software that runs when you start your computer. The BIOS performs the POST (Power-On Self Test) to check the computer's hardware components and ensure everything is working properly before loading the operating system from the hard drive into the computer's memory.
Key functions of the BIOS include:

- 1. System Initialization:

It initializes and configures the hardware components like the CPU, RAM, and storage devices.

- 2. **Boot Process Management:**

The BIOS determines which device (e.g., hard drive, USB, CD/DVD) to boot from, loads the bootloader, and starts the operating system.

- 3. **Hardware Configuration:**

The BIOS provides a user interface (BIOS setup utility) where you can configure system settings, such as the boot order, system clock, and power management.

- 4. **Device Communication:**

It acts as an intermediary between the operating system and the hardware, providing low-level communication for the CPU, hard drives, and peripherals.


Modern systems use UEFI (Unified Extensible Firmware Interface) as an advanced replacement for BIOS, offering more features, better security, and a graphical user interface.

- ROM’s circuit

(read-only Memory), non-volatile(揮発性を持たない、電源を切ってもデータが消えない)

読み出しだけ可能（家電などに使われる）

- Mask ROM

mask ROM mask-ro=M

[マスクROM](https://ja.m.wikipedia.org/wiki/%E3%83%9E%E3%82%B9%E3%82%AFROM)

(以上)「用途」に

- PROM

programmable-ro=M

PROMは最初はデータがない。書き込み機（ライター）が必要。ライターは高くはないし自作もしようと思えばできる。ただ、トラブルを防ぐためにDIPスイッチでROMを再現することができたりする。

- EPROM(**e**rasable **p**rogrammingable ROM)
- EEPROM(**e**lectrically **e**rasable **p**rogrammable ROM)

電気的にデータを消去して書き換えることができる

- flash memory

ブロック単位でデータを消去して書き換える。

東芝の人が作った。

**nand(every_page)**

write: fast

read: slow

degree_of_integration: high

- **memory method**

SLC(single-level-cell)

MLC(multiple-level-cell)

TLC(triple-level-cell)


<aside>
 highly integratable->USB_memory, SSD, memory for cellphone

</aside>

**nor(every_byte)**

write: slow

read: fast

degree_of_integration: low

- **memory_method**



<aside>
 high_reliability->firmware

</aside>

NAND and NOR Types
There are two main types of flash memory: NAND Flash Memory and NOR Flash Memory. The basic characteristics of each are as follows:

**NAND Type**
For details, refer to [NAND Flash Memory].
The unit of random access read/write is 1 block.
Reading speed is slower compared to the NOR type.
Writing speed is faster compared to the NOR type.
More advantageous for high-density integration compared to the NOR type.
**NOR Type**
For details, refer to [NOR Flash Memory].
The unit of random access read/write is 1 byte.
Reading speed is faster compared to the NAND type.
Writing speed is slower compared to the NAND type.
Less advantageous for high-density integration compared to the NAND type.

- UV-EPROM(**u**ltra-**v**iolet **e**rasable **p**rogrammable ROM)

紫外線でデータを消去して書き換えることができる。

ぎりぎり現役。


FeRAM(ferroelectric RAM), votality-
強誘電体材料が持つ分極メカニズムをデータ記憶に用いる。

- Ｉ素
- 書き換え可能回数:フラッシュメモリ多

phase-change memory, non-volatile
結晶状態/非結晶で情報を記憶


### Types of ROM and Their Characteristics

| Type | Characteristics |
| --- | --- |
| Mask ROM | Read-only memory. Data is written at the factory and cannot be rewritten later. |
| EPROM | Data is erased by exposure to ultraviolet light and can be rewritten. |
| EEPROM | Data can be partially erased and rewritten by applying an electric charge. |
| Flash Memory | A type of EEPROM where data is rewritten in blocks. |

### Comparison Between DRAM and SRAM

|  | DRAM | SRAM |
| --- | --- | --- |
| Circuit | Capacitor | Flip-Flop Circuit |
| Refresh Operation | Required | Not Required |
| Integration Level | High | Low |
| Cost | Low | High |
| Speed | Slow | Fast |
| Main Usage | Main Memory Device | Cache Memory |



Memory management
    
## register


## Register


Memory inside CPU


---

## cache memory


## Cache memory `SRAM`

- データをMemoryからCPUへ送る

    メモリのデータ、すぐにCPUに使えないかも。

    - 局所参照性
    - 時間的局所性：最近使われたデータほど再度アクセスされる可能性が高い。
    - 空間的局所性：使われたデータの近くにあるデータは、再度アクセスされる可能性が高い。
    - 逐次的局所性：使われたデータの隣は、逐次アクセス（シーケンシャルアクセス）される可能性が高い。
    - **ヒット率**

    目的とするデータがキャッシュメモリに入ってる確率


    実行アクセス時間


    Here's the KaTeX code for the mathematical formula representing the execution access time of cache memory:


    $$
    T_{\text{exec}} = p \cdot T_{\text{cache}} + (1-p) \cdot (T_{\text{cache}} + T_{\text{main}})\\
    \\\\
    \begin{array}{l}\\\\
    \text{Where: }\\\\
    T_{\text{exec}}\text{ is the execution access time}\\\\
    p \text{ is the hit rate}\\\\
    T_{\text{cache}} \text{ is the access time for cache memory}\\\\
    T_{\text{main}}\text{ is the access time for main memory}\\
    \end{array}
    $$


    $$
    
    $$


    ヒット率を$x\%$とすると、キャッシュメモリに目的データがある確率：$x\%$


    キャッシュメモリではなく主記憶装置にある確率$(1-x/100)\%$

    - Cache Memory AllocationMethods

    ブロックという一定長の単位ごとにキャッシュメモリへの割り当てを行う。


    この時、ブロおくをどの場所に格納するか管理する方式として、次の3つがある。

    - Direct mapping cache

    main_memoryのblock(data)をcache_memoryの特定のblock(data)に対応させる方式。


    ハッシュ演算と呼ばれる一定の計算式のよって主記憶のブロック番号からキャッシュ内のロケーションを求め、データの割り当てを行う。


    $$
    あるmain\_memoryのblock\longmapsto{あるcache\_memoryのblock}
    $$

    - Fully associative cache

    main_memoryのaddressとは無関係にblock(data)がcache_memoryの空いてるどのblockの位置を決める。キャッシュメモリの空いてる場所を任意に使用することができる。しかし、そのための管理が複雑。読み出すたびに全体を検索する必要があり、遅い。

    - Set-associative cache

    cache_memoryの内部の$n$個のblockを特定のsetとmain_memoryのblockを対応させる。


    キャッシュメモリとメモリブロックを対応づけされた複数のセットに分けて、そのセット内ならどこへでも空いてる場所をしようすることができる。前述した2方式の折衷案的な割り当て方法。


    $n$-way set-associative cache


    [セットアソシアティブ方式とは](https://medium-company.com/セットアソシアティブ方式/)

- データをCPUからMemoryへ送る

    書いた結果、すぐにメモリに移せないかも。


    ただし、読み出しと違って書き込みの場合は「書いて終わり」とはいかない。更新した内容をどこかのタイミングで主記憶装置にも反映する必要がある。

    - ライトスルー方式

    キャッシュメモリへの書き込みを行う際に、主記憶装置へも同意に書き込みを行う。


    メモリとキャッシュのcoherenceがあって安心

    - ライトバック方式

    普段はキャッシュメモリにしか書き込みを行わない。キャッシュメモリから追い出されるデータが発生した際に、その内容を主記憶装置へと書き戻す。


    高速だが、制御が難しい。

- **伝送単位**

    **word**(CPU —— cache_memory): fast


    **block**(cache_memory —— main_memory): slow


Installing chache_memory is speed-up method of main_memory


但し、主記憶全体をランダムにアクセスするプログラムではhit_ratioが低く、chache_memoryの効果は期待できず

- アクセスされたdataが近い将来に再びアクセスされる可能性が高い場合
- 連続領域にあるdataをaccessするlocality_of_referenceがある場合

### reading and writing cache memory


**`reading`**

- **effective_access_time**: average access time for processors

    ヒット率をもとに重み付けをして出す、データを取得する時間の平均。

    - **hit**: that the required data is in cache_memory

    hit_ratio: ratio of hit, ratio of access to cache_memory

    - **mishit**: that the required data is **not** in cache_memory

    NFP(not_found_prbability): ratio of mishit, ratio of access to main_memory

    - AP試験では、cache memoryやmain memoryの容量というeffective access timeの計算に全く関係ない数値が紛れたりするらしいので、試験対策としては一応、注意。

    $$
    \text{run access time\\=[access time TO cache memory(ns)]*[H.R]\\+[access time TO main memory(ns)]*[1-H.R]\\H.R:hit ratio(ratio that necesarry data is in cache memory)}
    $$


**`writing-out`**


書き込み命令が実行される


->registerに実行結果を格納。


->まず、cache_memoryのdataを書き換える。


->だが、いずれmain_memoryに描き戻されなければならない。


いつ戻るか、でwrite_throughとwrite_backで分かれる。

- **`write_through`**: キャッシュとメモリ、どちらにもデータを書き込む。

    遅いが制御しやすい(cache_memoryとmain_memoryのdataのcoherenceが保たれる)。

- **`write_back`**: まずはcache_memoryに全て入れる。入り切らなくなったらmain_memoryに入れる。

    main_memoryへの書き込み頻度が減流ので速いが、(溢れはじめたら/mishitが発生し、cache_memoryのdataが追い出されたら)制御しづらくなる。


---

## main memory


## Main memory `DRAM`

- Acceleration of memory

    メモリインターリーブ


    主記憶装置の中を複数の区画に（バンク）に分割する。


    主記憶装置内の番地は分割した区画を横断するように割り当てられている。そのため、複数バンクを同時にアクセスすることで、連続した番地のデータを一気に読み出すことができる。


    ### memory_interleave


    主記憶装置そのものを高速化する技術。


    メモリを分割して、連続したデータを一気に取得する。キャッシュいらん。


    一連のアクセスを複数のbankに分割し、並列的に処理することで高速化を図る。




    memory_bank0: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, …


    (以下) bank0にアクセスしたそれに続くbankもできるだけ並行に連続的にアクセスする。


| | |
    | ------------ | ------------------------------- |
    | memory_bank0 | 0, 4, 8, 12, 16, 20, 24, 28, …  |
    | memory_bank1 | 1, 5, 9, 13, 17, 21, 25, 29, …  |
    | memory_bank2 | 2, 6, 10, 14, 18, 22, 26, 30, … |
    | memory_bank3 | 3, 7, 11, 15, 19, 23, 27, 31, … |


    [メモリバンクとは - IT用語辞典](https://e-words.jp/w/メモリバンク.html#:~:text=メモリバンクとは、コンピュータ,されることが多い%E3%80%82)

- バイトオーダ

    Jonathan Swift's _Gulliver's Travels_.


    In this satirical novel, the terms refer to two opposing groups that argue over the correct way to crack an egg, metaphorically representing trivial disputes.


    The computer science community later adopted [these terms] to describe different ways computers store data, specifically the order in which bytes are arranged in **memory**.

    - For a more detailed explanation and historical context, you can refer to sources like:
    1. Tanenbaum, Andrew S., and Herbert Bos. _Modern Operating Systems._ 4th ed., Pearson, 2014.
    2. “Big Endian vs. Little Endian.” _The Art of Assembly Language_, Randall Hyde, No Starch Press, 2010.

    特に様々な機種が混在してデータをやり取りするネットワークの世界では、プロトコルごとにネットワークバイトオーダを規定して、データの送り手が相互に変換しながらデータを送り合う。

- CPUがメモリを参照する具体的な流れ

    CPUからメモリにアドレスバスを送る（データの番地）。


    (以下)


    メモリからCPUにデータバスを送る（実際のデータoperandを呼び出す）。


1度で読み取れるデータの大きさには限界がある。それがnビットCPUということ。


CPUが必要な命令・データ（オペランド）を取り出しやすいような物置き場。料理で喩えるなら、よく使う包丁やすぐ調理する材料を置いておく場所ってかんじ。冷蔵庫はSSD。


**主記憶装置(半導体メモリ)**


一定の領域ごとに目盛りで区切られている。その領域の中に命令・データが保存される。領域ごとにadressがasignされている。adressはnumberであるため、それをdesignateすることで命令やデータの読み書きができる。データの読み書き->アドレスの指定


---

## disk cache


## Disk cache


専用に半導体メモリを搭載したり、主記憶装置の一部を魔が記すなどして実装する。


---

## Internal Bus

> CPUの内部のノードどうしを接続する

# External Bus
> CPUを他のノードと接続する

- 高速バス(システムバス)
    - CPUとメモリ、HHD、拡張カードなどをつなぐ
- 低速バス(入出力バス)
    - キーボード・マウス・ディスプレイ（I/O）を接続する
- ブリッジ(高速と低速を接続するコントローラ)

```
拡張カード（かくちょうカード、英: expansion card）

または**拡張アダプター**とは、コンピュータなどの情報機器で、機能を拡張するための小型のプリント基板を内蔵したカード（アダプター）である。

拡張カードを本体に装備する際のインターフェースは、**拡張バス**（外部バス）、あるいは**拡張スロット**といい、いくつかの標準がある。拡張カード等は、しばしば規格化された拡張バス、拡張スロットに挿入または装着し取り付けて使用する。

追加装備する機能には周辺機器のためのインターフェースも含まれる。デスクトップパソコンの多くには、マザーボード上に拡張バス（拡張スロット）があり、そこに拡張カードのエッジ・コネクタを差し込み装着できる。
```

# interface

## 1 内部(システムバスのインタフェース)

- システムバス
拡張バス用に使われているインターフェースの企画
高速な外部バス
マザーボード（部品がいっぱい刺さった基盤）の上に拡張カードをさせる。
| **PCI Peripheral Component Interconnect** | 動作クロック33MHz->133Mb/s
動作クロック66MHz->533Mb/s |
| --- | --- |
| AGP(Accelerated Graphic Port) |  |
汎用的な拡張インタフェース。PCの標準的な拡張バス規格。
転送方式：パラレル、データバス幅３２か６４
グラフィックカード用の拡張インタフェース。グラフィックカード専用の経路をPCIバスから独立したものとする。高速に画像や動画といった大きなデータを扱えるようにしたもの。インテル社が策定。PCIと同じく、後継規格PCIeに置き換えられる。

- **パソコンの映像出力を担うパーツ**

グラフィックボードとは、別名：ビデオカードとも呼ばれる映像をパソコンのディスプレイに出力するためのパーツです。画像処理に特化して計算を行う半導体チップ「GPU」を搭載しており、ゲームや映像関連の分野で活躍します。

- **CPU搭載GPU（内蔵GPU）で十分な場合がほとんど**

パソコンの画像を処理するために必ずしもグラフィックボードを搭載する必要はありません。GPUはCPUやマザーボードに標準で搭載されている場合が多く、一般的な事務作業やインターネット閲覧、簡単な写真の加工といった作業などでは、CPUに搭載されたGPU（内蔵GPU）のグラフィック性能で十分でしょう。
内蔵GPUについて詳しくは「[内蔵GPUとは？外部GPUとの違いや今後の動向について解説！](https://dosparaplus.com/library/details/000742.html)」をご覧ください。

- **グラフィックボードはGPU性能が高い**

一般的にグラフィックボードが必要になるときとは、その内蔵GPUでは性能が追い付かない場合です。高画質画像や映像など、GPUに高負荷がかかる場合はより高性能なGPUを搭載したグラフィックボードが必要になるのです。具体的なシーンは後述します。
PCIe主流
PCIとAGPを置き換える、現在標準として使われている汎用的な拡張インタフェース。
シリアル方式を採用、パラレル方式の限界を超えた高速化
レーン数が
１、２、４、８、１２、１６、３２といったレーン数が選択可能
I/O Device

2. 外部インタフェース

2.1. 有線
2.1.1. パラレル方式
2.1.2. シリアル方式
2.2. 無線
## 外部インタフェース

### 有線インタフェース

- パラレル方式の外部バスインタフェース

IDE(ATA)
SCSI

- シリアル方式外部バスインタフェース

USB
IEEE1394
SATA


### 無線インタフェース


IrDA
Bluetooth


Display: HDMI, DVI

- I/O interface

（I/O機器を繋ぐ）
メーカ間の互換性

- 差し込み口の形状
- ケーブルの種類
- ケーブルの中を通す信号のパターン

USB Plug and play

- バス（並列）からシリアル（直列）

データを転送する方式によってパラレルバスとシリアルバスに分かれる。
元々、同時に複数のデータを送るパラレルが高速とされていた。しかし、高速化を突き進めるにつれ信号間のタイミングを取ることが難しく、結局シリアルバスによる高速化が主流となった。

## 1 内部インタフェース

- システムバス

拡張バス用に使われているインターフェースの企画
高速な外部バス
マザーボード（部品がいっぱい刺さった基盤）の上に拡張カードをさせる。
| **PCI Peripheral Component Interconnect** | 動作クロック33MHz->133Mb/s
動作クロック66MHz->533Mb/s |
| --- | --- |
| AGP(Accelerated Graphic Port) |  |
汎用的な拡張インタフェース。PCの標準的な拡張バス規格。
転送方式：パラレル、データバス幅３２か６４
グラフィックカード用の拡張インタフェース。グラフィックカード専用の経路をPCIバスから独立したものとする。高速に画像や動画といった大きなデータを扱えるようにしたもの。インテル社が策定。PCIと同じく、後継規格PCIeに置き換えられる。


## 外部インタフェース

## Input / Output

## input device




# キーボード

- キーボード
- MIDIキーボード

# ポインティングデバイス

- マウス
- トラックパッド
- タッチパネル
- ジョイスティック

# 読み取り


Image scanner
OCR
OMR
キャプチャカード
デジタルカメラ


# バーコードリーダ


バーコード


### JANコード


### QRコード

- マイク
- ヘッドホン
- スピーカ
- ポインティングデバイス
- 読み取り装置色々
- バーコード
- FRID
- ディスプレイ
- 解像度・色
- VRAM
- プリンタ
- 3Dプリンタ
- 分類
- 性能指標

---

## output device




# Display


CRT display
液晶ディスプレイ
有機ELディスプレイ
プラズマディスプレイ


## 解像度


ディスプレイ表示面を格子状に細かく区切り、格子一つひとつの点(ドット/画素)を使って画像を表現。きめ細かさのことを解像度。


## 色


1dotにRGB3色の光を重ねて光を表現する。
VRAM(Video RAM)画面という専用のメモリに表示させる内容を保持する。
その後にディスプレイに転送する。
画像データのサイズは大きいので、VRAMには充分な容量が必要。


# Printer


## Dot-impact-printer


印字ヘッドに多数のピンが内蔵されていて、このピンでインクリボンを打ち付けて印字。物理的に叩きつけるので、印字音は大きい。印字品質低い。しかし複写式の伝票印刷に使用できる。


## Inject-printer


印字ヘッドのノズルから用紙に直接インクを吹き付けて印刷。
紙質に左右される側面もある。
音が静か、高速、高品質カラー、安価


## Laser-printer

1. レーザ光線を照射
2. 感光体上に1頁文の印刷画像を作ってそこに付着したトナーを紙に転写する。

性能指標


# 3D printer


3Dプリンタ
FDM方式
光構造方式


## io

## input device
# キーボード

- キーボード
- MIDIキーボード

# ポインティングデバイス

- マウス
- トラックパッド
- タッチパネル
- ジョイスティック

# 読み取り


Image scanner
OCR
OMR
キャプチャカード
デジタルカメラ


# バーコードリーダ


バーコード


### JANコード


### QRコード

- マイク
- ヘッドホン
- スピーカ
- ポインティングデバイス
- 読み取り装置色々
- バーコード
- FRID
- ディスプレイ
- 解像度・色
- VRAM
- プリンタ
- 3Dプリンタ
- 分類
- 性能指標

## output device




# Display


CRT display
液晶ディスプレイ
有機ELディスプレイ
プラズマディスプレイ


## 解像度


ディスプレイ表示面を格子状に細かく区切り、格子一つひとつの点(ドット/画素)を使って画像を表現。きめ細かさのことを解像度。


## 色


1dotにRGB3色の光を重ねて光を表現する。
VRAM(Video RAM)画面という専用のメモリに表示させる内容を保持する。
その後にディスプレイに転送する。
画像データのサイズは大きいので、VRAMには充分な容量が必要。


# Printer


## Dot-impact-printer


印字ヘッドに多数のピンが内蔵されていて、このピンでインクリボンを打ち付けて印字。物理的に叩きつけるので、印字音は大きい。印字品質低い。しかし複写式の伝票印刷に使用できる。


## Inject-printer


印字ヘッドのノズルから用紙に直接インクを吹き付けて印刷。
紙質に左右される側面もある。
音が静か、高速、高品質カラー、安価


## Laser-printer

1. レーザ光線を照射
2. 感光体上に1頁文の印刷画像を作ってそこに付着したトナーを紙に転写する。

性能指標


# 3D printer


3Dプリンタ
FDM方式
光構造方式
