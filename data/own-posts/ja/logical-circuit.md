---
title: Logical Circuit
---

## lc




# 論理回路


## コンピュータの「細胞」


コンピュータ(coputer)とは、「計算するもの」という意味です。その計算は、全て論理回路を複雑に組み合わせることで行われています。つまり、論理回路について学ことは、コンピュータの根幹を深く、直感的に理解するのに非常に重要です。当サイトでは、以下のように学んでいきます。

1. 論理回路の基本的なパーツを理解する。
2. 基本的なパーツを組み合わせてより複雑な処理ができる回路を作る仕組みを理解します。
3. さらに、それらの複雑な回路をさらにまとめて実際に使われるIC(集積回路)ができる仕組みを理解します。また、ICには様々な種類があるので、その分類も

# 分類


分類といっても、様々な基準で分類することができます。ただ、最も一般的な分類方法は根本的な**構造の違い**による分類です。

- 構造による分類
    - 組み合わせ回路
    - 順序回路
- 集積度による分類
- 使い道による分類
- カスタマイズ度合いによる分類



---

## purpose




ASIC、FPGA、MPU、DSP、メモリLSI、アナログLSI
System LSI


---

## logic circuit term




# IC and transister


Integrated Circuit (IC) and transistor are both fundamental components in electronics, but they serve different purposes and have distinct characteristics.

- **Integrated Circuit (IC):**
    - **IC**(Integrated Circuit)
    - Dedicated IC
    - It's like instant curry.
    - General-purpose IC
    - It’s like a potato.
    - An IC is a complete electronic circuit consisting of multiple components, such as transistors, resistors, and capacitors, all fabricated onto a single piece of semiconductor material, usually silicon.
    - ICs can perform complex functions and are used in a wide range of applications, from simple logic gates to complex microprocessors.
    - They are compact, efficient, and can integrate millions of transistors into a small package.
- **Transistor:**
    - A transistor is a single semiconductor device used to amplify or switch electronic signals.
    - It is one of the basic building blocks of modern electronic devices.
    - Transistors can be used individually for simple functions or combined in large numbers within ICs to perform more complex operations.

In summary, while a transistor is a single component used for amplification or switching, an IC is a complex assembly of multiple components, including transistors, designed to perform intricate functions.


# IC and Semiconductor


The terms "semiconductor" and "IC" (Integrated Circuit) refer to different aspects of electronic components, although they are closely related.


### Semiconductor

- **Definition:** A semiconductor is a material, such as silicon, that has electrical conductivity between a conductor and an insulator. The conductivity of a semiconductor can be controlled and manipulated through doping, temperature changes, and the application of electric fields.
- **Role:** Semiconductors form the basis of many electronic components, such as transistors and diodes. These components are the building blocks of electronic circuits.

### Integrated Circuit (IC)

- **Definition:** An Integrated Circuit (IC) is a small electronic device made of a semiconductor material (typically silicon) that contains many electronic components such as transistors, resistors, and capacitors, all integrated into a single chip. ICs can perform complex functions, like processing data or amplifying signals, by combining multiple components in a compact form.
- **Role:** ICs are used in virtually all modern electronic devices, including computers, smartphones, and appliances. They are essential for miniaturization and the efficient functioning of electronics.

### Key Differences

- **Material vs. Device:** A semiconductor is a material, while an IC is a device made using semiconductor materials.
- **Complexity:** Semiconductors are the raw material, whereas ICs are complex assemblies of multiple electronic components built on a semiconductor substrate.
- **Function:** Semiconductors enable the control of electrical properties, while ICs perform specific tasks, such as computing or signal processing, within electronic systems.

In summary, semiconductors are the foundation material that allows ICs to be created, and ICs are the end product used in electronic devices.


---

## structure




### メモリ:


組み合わせ回路はメモリを持たない。出力は入力のみに依存する。
順序回路はフリップフロップ回路のようにメモリを持っている。静的情報を保持できる。


### 出力依存性


組み合わせ回路では、出力は現在入力値のみに依存する。
順序回路では、出力が現在の入力と過去の入力（状態）どちらもに依存する。


### Applications: Used in creating memory elements, control systems, and for implementing complex digital behaviors.


In your hardware-home.md file, while feedback loops aren't explicitly mentioned, they are implicit in the sequential circuits like registers and counters that are listed under the logic circuit section.


### 組み合わせ回路にはフィードバックループがないが、順序回路は大抵フィードバックパスがあり、アウトプットがインプットとして使われる。


### Timing:


組み合わせ回路はクロックシグナルに頼らないが、順序回路状態変化にクロック周波を使う。


### Examples:


組み合わせ回路: Adders, multiplexers, decoders.
順序回路: Counters, registers, finite state machines.


### Complexity:


Column: Feedback
"mechanism where the output of a system is routed back to become an input, influencing future outputs. This creates a cycle of cause and effect.
Key points about feedback loops:
Purpose: They allow circuits to maintain state or memory. Common in sequential circuits: Found in flip-flops, latches, and more complex systems like state machines.
Not present in combinational circuits: Combinational circuits have no memory or state, so they don't use feedback.
Examples:
In an SR latch, the outputs Q and Q̅ are fed back to the inputs of the NAND gates.
In a counter, the current count is fed back to determine the next count.
Timing considerations: Feedback loops introduce timing dependencies, often requiring clock signals to manage state changes properly.
Stability: Proper design is crucial to avoid unstable oscillations or race conditions.


組み合わせ回路: Generally simpler in design.
順序回路: More complex due to state-holding elements and timing considerations.


---

## combinational circuits

## **回路ゲートLogic Gates**

根本的なNOT, AND, ORの三つ。その中でもとりわけNOTが特別な存在。NOTはANDとORにくっついて**N**ANDや**N**ORを形成する。

#### Symbolを覚えよう
||**NOT**|**YES**|**EXCLUSIVE**|
|---|---|---|---|
||`![Logic Gate Not](/b/cs/logic-gate-not.png)`||
|**AND**|`![Logic Gate Nand](/b/cs/logic-gate-nand.png)`|`![Logic Gate And](/b/cs/logic-gate-and.png)`|
|**OR**|`![Logic Gate Nor](/b/cs/logic-gate-nor.png)`|`![Logic Gate Or](/b/cs/logic-gate-or.png)`|`![Logic Gate Xor](/b/cs/logic-gate-xor.png)`|
    
上にあげたシンボルはMILという規格のものだ。それ以外にも、[**DIN-Norm**](https://de.m.wikipedia.org/wiki/DIN-Norm)や[**IEC**(International Electrotechnical Commission)](https://en.m.wikipedia.org/wiki/International_Electrotechnical_Commission)、[**ANSI**(American National Standards Institute)](https://en.m.wikipedia.org/wiki/American_National_Standards_Institute)など、沢山の規格がある。

#### 入力の数（ベン図の円の数）による分類
##### 1 input(ベン図の円)
- ベン図の円が一つのもの
		
| **NOT Gate** | A̅ = Y | A Y  0 1  1 0 | Complement of A |
| --- | --- | --- | --- |

##### 2 inputs (ベン図の円)
論理和・論理積とその逆

|||||
|---|---|---|---|
| **AND Gate** | A · B = Y | A B Y<br>0 0 0<br>0 1 0<br>1 0 0<br>1 1 1 | Intersection of A and B |
| **NAND Gate** | A̅ · B̅ = Y | A B Y  0 0 1  0 1 1  1 0 1  1 1 0 | Complement of AND |
| **OR Gate** | A + B = Y | A B Y  0 0 0  0 1 1  1 0 1  1 1 1 | Union of A and B |
| **NOR Gate** | A̅ + B̅ = Y | A B Y  0 0 1  0 1 0  1 0 0  1 1 0 | Complement of OR |

- 変わり種、ニューラルネットワークのキー
| **XOR Gate** | A ⊕ B = Y | A B Y  0 0 0  0 1 1  1 0 1  1 1 0 | Exclusive A or B |
| --- | --- | --- | --- |

##### 3 inputs (ベン図の円)
    
`![](/b/cs/3inputs-logic-chart.jpg)`

- 1 input(ベン図の円)
    - ベン図の円が一つのもの
        
        
        | **NOT Gate** | A̅ = Y | A Y  0 1  1 0 | Complement of A |
        | --- | --- | --- | --- |
- 2 inputs (ベン図の円)
    - 論理和・論理積とその逆
        
        
        | **AND Gate** | A · B = Y | A B Y  0 0 0  0 1 0  1 0 0  1 1 1 | Intersection of A and B |
        | --- | --- | --- | --- |
        | **NAND Gate** | A̅ · B̅ = Y | A B Y  0 0 1  0 1 1  1 0 1  1 1 0 | Complement of AND |
        | **OR Gate** | A + B = Y | A B Y  0 0 0  0 1 1  1 0 1  1 1 1 | Union of A and B |
        | **NOR Gate** | A̅ + B̅ = Y | A B Y  0 0 1  0 1 0  1 0 0  1 1 0 | Complement of OR |
    - 変わり種、ニューラルネットワークのキー
        
        
        | **XOR Gate** | A ⊕ B = Y | A B Y  0 0 0  0 1 1  1 0 1  1 1 0 | Exclusive A or B |
        | --- | --- | --- | --- |
- 3 inputs (ベン図の円)
    
    `[](/b/cs/3inputs-logic-chart.jpg)`
    
    - 実際の開発
        
        電源につなぐ。
        
        74HC04では7番ピン（GNDグラウンド0V, minus）と14番ピン(Vcc, 5V, plus)につなげる
        
        `[](/b/cs/3inputs-top-view.jpg)`
    
- 実際の開発

電源につなぐ。

74HC04では7番ピン（GNDグラウンド0V, minus）と14番ピン(Vcc, 5V, plus)につなげる

`![](/b/cs/3inputs-top-view.jpg)`

### Adder

2進数の加算は以下のようになる。

**Half adder(下位からの桁上がり考慮する)**    
`![Half Adder Circuit](/b/cs/half-adder.png)`
`![Half Adder Circuit](/b/cs/half-adder-circuit.png)`
    
| A | B | C(2nd degit) |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |
    
**AND**のTruth Tableと一致
    
| A | B | S(1st degit) |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

**XOR**のTruth Tableと一致

$$ 1.\quad 0+0=00 $$
$$ 2.\quad 0+1=01 $$
$$ 3.\quad 1+0=01 $$
$$ 4.\quad 1+1=10 $$
    
**全加算器Full adder(下位からの桁上がり考慮なし)**
    
`![Adder](/b/cs/adder.png)`
`![Adder Circuit](/b/cs/adder-circuit.png)`

### Adder

2進数の加算は以下のようになる

- **Half adder(下位からの桁上がり考慮する)**
    
    `![Half Adder Illustration](/b/cs/half-adder.png)`
    
    `![Half Adder Explained](/b/cs/half-adder-circuit.png)`
    
    | A | B | C
    2nd degit |
    | --- | --- | --- |
    | 0 | 0 | 0 |
    | 0 | 1 | 0 |
    | 1 | 0 | 0 |
    | 1 | 1 | 1 |
    
    **AND**のTruth Tableと一致
    
    | A | B | S
    1st degit |
    | --- | --- | --- |
    | 0 | 0 | 0 |
    | 0 | 1 | 1 |
    | 1 | 0 | 1 |
    | 1 | 1 | 0 |
    
    **XOR**のTruth Tableと一致
    
    $$
    1.\quad 0+0=00\\
    2.\quad 0+1=01\\
    3.\quad 1+0=01\\
    4.\quad 1+1=10\\
    $$
    
- **Full adder(下位からの桁上がり考慮なし)**
    
    `![](/b/cs/full-adder.png)`
    
    `![](/b/cs/full-adder-circuit.png)`
    
- **Ripple Carry Adder**:
    - A series of full adders connected in a cascade that adds multi-bit binary numbers.
    - The carry-out of each adder is connected to the carry-in of the next higher-order adder.
- **Carry-Lookahead Adder**:
    - An optimized type of adder that reduces the time needed to calculate the carry bits, thereby speeding up the addition process.

---

## sequential




# 順序回路Sequential circuits


半加算器の時と同じ2つの入力に加えて、下の桁の繰り上がりがあった場合の入力 $C’$を設ける。


C: c of carry桁あがりした2桁目の数に当たる出力


S: SumのS.1桁目の数に当たる出力


$$
\text{Input(A,B,C')}\longmapsto \text{Full Adder} \longmapsto \text{Output(C,S)}
$$


最大出力は$1+1=11$である。よって、出力は2つでも大丈夫。


### **Registers**

- **Definition**: Registers are small storage devices that hold data. They are made up of a group of flip-flops, each storing a single bit of information.
- **Function**: Registers temporarily hold data, such as the intermediate results of computations, instructions, or addresses. They are a fundamental component in the architecture of CPUs and other digital systems.
- **Types**: Common types include data registers, address registers, and special-purpose registers like instruction registers.

### **Counters**

- **Definition**: Counters are a type of sequential circuit that goes through a prescribed sequence of states upon the application of input pulses.
- **Function**: Counters are used to count the number of occurrences of an event. They can count up, count down, or both. They are widely used in digital clocks, timers, and in the control units of processors.
- **Types**: There are various types of counters, such as binary counters, decade counters, and ring counters.

### **Shift Registers**

- **Definition**: Shift registers are a type of register where the stored data can be shifted left or right. They are made up of a series of flip-flops connected in a chain.
- **Function**: Shift registers are used to store data and move it to the left or right. They are commonly used for data serialization, data transfer, and in various digital communication systems.
- **Types**: Shift registers can be classified as serial-in-serial-out (SISO), serial-in-parallel-out (SIPO), parallel-in-serial-out (PISO), or parallel-in-parallel-out (PIPO).

### **Finite State Machines (FSMs)**

- **Definition**: A Finite State Machine (FSM) is a computational model used to design sequential logic circuits. It consists of a finite number of states, transitions between those states, and actions.
- **Function**: FSMs are used to model systems that can be in exactly one of a finite number of states at any given time. FSMs are integral in designing control logic in hardware, software protocols, and more.
- **Types**: There are two main types of FSMs:
    - **Mealy Machine**: Output depends on both the current state and the input.
    - **Moore Machine**: Output depends only on the current state.

### **Latches**


Yes, there are several types of latches other than the SR latch. Here are the most common ones:


### 1. **D Latch (Data or Delay Latch)**

- **Description**: The D latch is a modification of the SR latch that ensures the inputs S and R are never equal simultaneously. It has a single data input (D) and a clock or enable signal (often labeled as E or CLK).
- **Function**: When the enable signal is active, the output Q takes the value of the data input (D). When the enable signal is inactive, the output remains unchanged.
- **Application**: The D latch is commonly used to store a single bit of data and is often used in memory devices and flip-flops.

### 2. **JK Latch**

- **Description**: The JK latch is a refinement of the SR latch that eliminates the indeterminate state. It has two inputs, labeled J and K, as well as a clock or enable input.
- **Function**: Depending on the values of J and K:
    - If J = 1 and K = 0, the latch sets (Q = 1).
    - If J = 0 and K = 1, the latch resets (Q = 0).
    - If J = 1 and K = 1, the latch toggles its current state.
    - If J = 0 and K = 0, the latch retains its current state.
- **Application**: The JK latch is used in digital circuits where toggling behavior is needed, such as in counters and flip-flops.

### 3. **T Latch (Toggle Latch)**

- **Description**: The T latch is derived from the JK latch by tying the J and K inputs together to form a single input, called T.
- **Function**: When the T input is 1 and the enable signal is active, the output toggles (switches between 0 and 1). If T = 0, the latch retains its current state.
- **Application**: The T latch is used in applications requiring a toggling action, such as in binary counters.

### 4. **Gated SR Latch**

- **Description**: A gated SR latch is an extension of the basic SR latch with an additional enable or clock input. This ensures that the latch only changes state when the enable signal is active.
- **Function**: The output changes according to the S and R inputs only when the enable signal is active; otherwise, it holds its state.
- **Application**: This is used in situations where control over when the latch can change is required.

This circuit is called an "SR latch." Specifically, it is an SR latch that uses NAND gates.


These latches serve as the foundation for more complex storage elements in digital electronics, such as flip-flops, which are edge-triggered versions of latches.

- **S (Set)**: When the input is 1, the output Q becomes 1 (set).
- **R (Reset)**: When the input is 1, the output Q becomes 0 (reset).

This latch retains or changes its output depending on the S and R inputs, but it has the characteristic that when both S and R are 1 simultaneously, the output becomes indeterminate.


```plain text
```mermaid
graph TB
    S((S)) --> A[NOR]
    R((R)) --> B[NOR]
    A -- Q --> D((Q))
    B -- Qnot --> E((Q̅))
    A -- feedback1 --> B
    B -- feedback2 --> A
    style A fill:#f9f,stroke:#333,stroke-width:2px;
    style B fill:#f9f,stroke:#333,stroke-width:2px;
```
```

- **Definition**: Latches are basic storage elements that store one bit of data. Unlike flip-flops, latches are level-triggered devices.
- **Function**: A latch maintains its output state until the input changes, effectively "latching" onto a value. They are used in circuits where data needs to be stored temporarily, but the timing of when the data is captured is not critical.
- **Types**: Common types of latches include the SR (Set-Reset) latch, D (Data) latch, and JK latch.

### RS Flip-flop


使う時のイメージ

1. SetかResetを入力。あるいはどちらも入力しない。どちらも入力しない、というのはしないという同意がある（どちらも入力したら値が定まらないため）。
2. そのまま($Q$)か否定($\bar{Q}$)かを出力
    1. Setを入力→$Q$
    2. Resetを入力→$\bar{Q}$

Reset, Setという二つのsignal-patternで、記憶させる値を切り替える。


| S | R | Q | Q̅          |
| - | - | - | ----------- |
| 1 | 0 | 1 | 0           |
| 0 | 1 | 0 | 1           |
| 0 | 0 | Q | Holds Value |
| 1 | 1 | ? | Undefined   |


```mermaid
graph TB
    S((Set)) --> A[NOT]
    R((Reset)) --> B[NOT]
    A --> C[NAND] 
    B --> D[NAND]
    C -- Q --> E((Q))
    D -- Qnot --> F((Q̅))
    C -- feedback1 --> D
    D -- feedback2 --> C

    style A fill:#f9f,stroke:#333,stroke-width:2px;
    style B fill:#f9f,stroke:#333,stroke-width:2px;
    style C fill:#bbf,stroke:#333,stroke-width:2px;
    style D fill:#bbf,stroke:#333,stroke-width:2px;
```


```mermaid
graph TB
    S["Set (S)"] --> A[NOT]
    R["Reset (R)"] --> B[NOT]
    A --> C[NAND]
    B --> D[NAND]
    C -- "Q" --> E["Output Q"]
    D -- "Q̅" --> F["Output Q̅"]
    C -- feedback1 --> D
    D -- feedback2 --> C

    style A fill:#f9f,stroke:#333,stroke-width:2px;
    style B fill:#f9f,stroke:#333,stroke-width:2px;
    style C fill:#bbf,stroke:#333,stroke-width:2px;
    style D fill:#bbf,stroke:#333,stroke-width:2px;
```


For the first image:

- **S = 1, R = 0**

```mermaid
graph TB
    S1((S = 1)) --> A1[NOT]
    R0((R = 0)) --> B1[NOT]
    A1 --> C1[NAND]
    B1 --> D1[NAND]
    C1 -- "Q = 1" --> E1((Q = 1))
    D1 -- "Q̅ = 0" --> F1((Q̅ = 0))
    C1 -- feedback1 --> D1
    D1 -- feedback2 --> C1

    style A1 fill:#f9f,stroke:#333,stroke-width:2px;
    style B1 fill:#f9f,stroke:#333,stroke-width:2px;
    style C1 fill:#bbf,stroke:#333,stroke-width:2px;
    style D1 fill:#bbf,stroke:#333,stroke-width:2px;
```


For the second image:

- **S = 0, R = 1**

```mermaid
graph TB
    S0((S = 0)) --> A2[NOT]
    R1((R = 1)) --> B2[NOT]
    A2 --> C2[NAND]
    B2 --> D2[NAND]
    C2 -- "Q = 0" --> E2((Q = 0))
    D2 -- "Q̅ = 1" --> F2((Q̅ = 1))
    C2 -- feedback1 --> D2
    D2 -- feedback2 --> C2

    style A2 fill:#f9f,stroke:#333,stroke-width:2px;
    style B2 fill:#f9f,stroke:#333,stroke-width:2px;
    style C2 fill:#bbf,stroke:#333,stroke-width:2px;
    style D2 fill:#bbf,stroke:#333,stroke-width:2px;
```


### English Translation:

- **S = 1, R = 0:**
    - Set (`S`) input is `1`.
    - Reset (`R`) input is `0`.
    - Output `Q` is `1`.
    - Output `Q̅` (Q bar) is `0`.
- **S = 0, R = 1:**
    - Set (`S`) input is `0`.
    - Reset (`R`) input is `1`.
    - Output `Q` is `0`.
    - Output `Q̅` (Q bar) is `1`.

---

## integrity




集積度**小**

1. SSI
2. MSI
3. LSI
4. VLSI
5. ULSI

集積度**大**


# LSIの分類


## システムLSI(SoC)


システムに必要な複数の機能を一つにまとめたLSI。
演算処理LSI、記憶用LSI、グラフィック機能用LSI、そして特定用途向けLSIなど...をまとめて一つにする。


## SiP(System in Package)


複数のLSIを一つのパッケージにまとめたもの。


---

## customizability




# カスタムIC


通常、ICは市販のものを組み合わせて欲しい機能を備えたICを作っていきます。しかし、ある目的を達成するICを自分自身で設計してオーダメードICを作ることもあります。これを**カスタムIC**(**Custom IC**)と言います。


## ASIC(この中で、特定の用途に絞ったもの)


カスタムICの中で、ある特定の目的に絞って作ったものを**ASIC**(Application Specific Integrated Circuit)と言います。


とはいえ、オーダーメイドのICを作るのは非常に高度な技術が必要で、莫大なコストが必要です。そこで、電気を使って自由に回路を書き込むことができるPLDというものが開発されました。


# セミカスタムIC


Semi-custom IC
PLD (Programmable Logic Device)

1. PLD(Programmable Logic Device)
    1. 設計した回路を電気的に書き込むことができるIC。リーズナブル(自由にオリジナルの回路を作ることができる。再度書き換えを行うだけ)
    2. FPGA(Field Programmable Gate Array)
    3. PLD typically stands for "Programmable Logic Device," which refers to a type of electronic component used to build reconfigurable digital circuits. Here’s an enumeration of some common types of PLDs:
    4. **Simple Programmable Logic Devices (SPLD)**   - Includes Programmable Array Logic (PAL), Generic Array Logic (GAL), and Programmable Logic Array (PLA).
    5. **Complex Programmable Logic Devices (CPLD)**   - Combines multiple SPLDs on a single chip and offers a larger capacity and more complex logic functions.
    6. **Field-Programmable Gate Arrays (FPGA)**   - Contains an array of programmable logic blocks and a hierarchy of reconfigurable interconnects, allowing complex designs.
    7. **Field-Programmable Interconnect (FPI)**   - Provides programmable interconnections to customize the configuration of a circuit.
    8. **Field-Programmable System-on-Chip (FPSoC)**   - Integrates FPGA fabric with a processor core, allowing software and hardware to be designed concurrently.
    9. These devices are widely used in applications that require flexibility, such as embedded systems, digital signal processing, and telecommunications.
- SPLD (Simple Programmable Logic Device)
- CPLD (Complex Programmable Logic Device)
- FPGA (Field-Programmable Gate Array)

# 市販のICgeneral-purpose, off-the-shelf ICs.


---

## コンピュータの本質は0と1ではない


titleText: "コンピュータの本質は0と1ではない"


これは物理学アドベントカレンダー2021の12/18の記事ですが、書き進めるうちに物理とほぼ無関係になりました。 そのうえ途中で宣伝が入ります。
さてコンピュータと言えば
「あなたはまるでコンピュータだわ。0と1で考える機械人間なのよ」
という罵声に象徴されるように、本質は0と1、という思想が大流行しています。 これにイチャモンを付ける記事なわけですが、まず前提を知るために、定番の「コンピュータのしくみ」のお話をします。
コンピュータの、よくある説明雑に描くと、電子回路としてのコンピュータは以下のような感じです1。


CPUに様々なデバイスが繋がっています。 青(0)と赤(1)がチカチカしていますが、これは電気信号を表しています。 人がキーボードを叩くと、0や1の信号がCPUに届き、情報が処理され、そして0と1の信号がディスプレイに送られるわけです。
処理の中心はCPUですが、これは
0や1が入力されそれを加工し0や1を出力するという活動をひたすら繰り返す装置といえます。
次にCPUの中身の回路図を見てみます。 本物のCPUは複雑なので簡略化して描くと


CPUの内部でも青(0)と赤(1)がチカチカしています。 目を凝らすと、CPUは3つの部品で作られていることが分かります。


これらは0や1が入力されると、それを加工して0や1を再出力するもので、論理ゲートと呼ばれています。 これをレゴのようにたくさん繋いで、大きなCPUが作られています。
とまぁ、ここまで読んだ方は 「コンピュータやCPUは0と1で動いてるんだなぁ」 と感じたことでしょう。 その感覚は完全に正しいです。
なぜ0と1を使うのか？今まで「0と1が～」みたいな話をしてきましたが、そもそもなぜ0と1を使うのでしょうか？ 答えとしては
回路がシンプルで作りやすいから途中で値が0.1や0.9のようにズレても、元の0や1に補正しやすいから等の理由が挙げられるのですが、しかし実は
0と1でないとコンピュータが作れないからという理由はありません。0と1でなくても、コンピュータは作れます。
例えば ソ連のSetunというコンピュータ は -1,0,1 という三つの値で動いていました。 他にも様々な方式が提案されています。 詳しく知りたい方は「多値論理・コンピュータ」でweb検索すると良いでしょう。
コンピュータの本質とは何か？さてここからが本題です。
コンピュータは、普通の物体とは明らかに異なる、不思議な動きをするモノだと思うのですが、あの不思議さの源泉って何なのでしょう？ 要するにコンピュータの本質って何ですか？という質問です。 答えは人によって違うと思いますが、しかし私としては
🤔「コンピュータの本質は0と1だ」
という意見にはノーと言いたくなります2。 0と1でなくてもコンピュータは作れるわけで、そんな制約をコンピュータの本質として尊ぶのは、歪んだ思想に見えて仕方ありません。 もっと重大な
😱「xxxxという制約が無いと、コンピュータという概念自体が崩壊する！」
みたいな制約は無いのでしょうか。 ここで、さっき説明したCPUの動作を思い出して下さい。
0や1が入力されそれを加工し0や1を出力するつまりこの
「入力と出力こそが、本質だ」
というのが、本日のメインテーマです。
入出力の矢印CPUの入力と出力を図示してみます。


赤の矢印で入出力を表現しました。 もちろんキーボードは入力線に、ディスプレイは出力線に繋げます。
ところでCPU内の論理ゲートにも入出力がありました。


この矢印をCPU本体に描き入れると


CPU内部の全ワイヤーに矢印が描かれました。 これは強烈な制約です。 実は1と0の他に、こんな制約が潜んでいたのです。 二つの制約を比較すると
全ワイヤーが0か1の値を持つ全ワイヤーが→か←の向きを持つどちらもワイヤーに対する2値性を要求しており、制約の厳しさは同レベルと考えて良いでしょう。 そしてこの矢印の存在は、決して自明ではありません。
矢印があるか？コンピュータ	ある普通の電気回路	ない小中学校の理科を思い出してほしいのですが、回路図に矢印を描いた記憶はありますか？ ないですよね。 普通の回路には矢印なんて無いのです。 もしかすると「電流の向きを矢印で描いた記憶が…」と思ったかもしれません。 しかし現在普及しているコンピュータの矢印は、電流とは関係ないものです3。 この矢印はコンピュータに特有なのです。
矢印があると何が嬉しいの？矢印のメリットは、信号の追跡が簡単になることです。
まず外部から入力信号が来てそれが論理ゲートAで加工されてさらに論理ゲートBで加工されてさらに論理ゲートCで加工されて出力信号として外部に送られるみたいな感じで情報の流れが追えます。 プログラミングに例えると、関数を呼び出して、引数を渡し、返値を受け取り、それを別の関数に渡し、、、をやる感覚で、情報の流れが追跡できるのです。 雑にまとめると
「回路の全ワイヤーに矢印が定まっている」
という制約のおかげで
「回路にプログラミング風の世界が宿る」
のです。
ピンとこなければ、矢印を持たない普通の電気回路を考えて下さい。 小中学校の豆電球の回路や、高校物理のLC回路を思い出すと、「値を受け取って別の関数に渡す」みたいな雰囲気ではなかったですよね。 解き方としては、閉ループに対するキルヒホッフ則と、各点での電荷保存則を連立させて、電流と電圧を求めていました。 矢印が存在しないので、値を渡す/受け取る、みたいな話にならなかったのです。
この矢印の存在に比べると、「値が0と1」なんて些末な話だと思いませんか？ 「信号の種類は0と1か？あるいは0と1と2か？」というのはプリミティブ変数の型に過ぎません。 どちらの方式でもコンピュータが作れるのは、その背後に宿る矢印が、回路全体を統括しているからなのです。
矢印を核として説明すべきそんなこんなで、コンピュータの回路を説明する際には、矢印を中心に話を進めるべきだと私は思いました。 ところが「論理回路の基礎」とか「計算機アーキテクチャ」みたいな教科書を開くと、ひたすら0と1の話ばかり載ってて、矢印を詳述している本は見当たりません4。 「この矢印は、物理的にはxxxxに対応する」みたいな説明が皆無なのです。
なぜだ。 おかしいじゃないか。 みんなもっと矢印の話をすべきだ。 そういう本が存在しないなら、もう、俺が書くしかないではないか。 そんな思いを込めて書いたのが、以下の拙著です5。


最初の100ページでは矢印を使って論理回路の理解を深めます。 残りの100ページでは簡単なCPUを設計し、FPGAで動かします。 目的は後半のCPUの設計ですが、そのためには矢印の理解が必須(だと私は思う)ので、約半分のページを基礎パートに費やしています。
あ、そういえば「矢印の正体は結局何なのか？」という話をしていませんでした。 実は 拙著24ページ の右図6が、この矢印の正体です。 電流との違いが一目瞭然ですね。 といっても、この図だけで矢印のココロを理解するのは無理なので、わざわざ100ページもかけて説明しているわけですが。
なぜ0と1が重視されているのか以下は完全に蛇足なので、暇人以外はページを閉じてOKです。
巷では0と1による説明(つまりブール代数を重視する説明)が大流行しているのですが、これは一体なぜでしょう？ 私の独断と偏見によると、ポイントは大きく3つあります。
歴史の流れまず歴史の視点です。 1935-1940年頃に、中嶋章氏とクロード・シャノン氏という2人の天才が、それぞれ独立に、今日に至るコンピュータ技術の基礎を建設しました7。 いわゆる「スイッチング理論」と呼ばれるものです。 雑に要約すると、スイッチのみで作られている電子回路内の2地点が、繋がっているか？絶縁しているか？を扱う理論です。 この二択を記述する上で、ブール代数が便利だと中嶋氏は気づきました。 一方シャノン氏は回路上にブール代数を実装するという目的で、スイッチング理論を考案したようです。
結果としてスイッチング理論が大成功し、何やかんやあった末に、今日のコンピュータになりました。 純粋数学に過ぎなかったブール代数が、まさかの工学的応用を経て、大成功をおさめたわけです。 そうした経緯により「コンピュータの基礎=ブール代数」という風潮が形成されたようです。
ブール代数の重要性別の視点としては、ブール代数自体の重要性が挙げられます。 論理回路とは無関係の話として、ブール代数は習得すべき知識です。 プログラミングや数学などで幅広く役立つ(というか必須)なので、情報科学の学習カリキュラム的に、どこかにねじ込む必要があります。 となると論理回路の講義に入れてるのが安牌なのかなと思います。 実際、身の回りのコンピュータは0と1で動いているので、回路の動作を理解する上でブール代数は大いに役立ちます。 まぁその前に矢印の話をすべきだと思いますが。
話題性最後はキャッチコピーの視点です8。 「0と1」という言葉は、大変キャッチーで、心を刺激し、人々をギョッとさせます。 冒頭の「あなたは0と1で考える機械人間なのよ」というセリフでは、0と1の響きが効いていますね。 いかにもキカイって感じです。 一方で「系の本質はグラフ構造の有向性である」とか言われても、なんかいまいち、グッとこないわけです。 0と1にはマーケティング上の絶大な利があるので、「矢印が本質だ」みたいな言説がメインストリームを占める日は当分来ないでしょう。
なんでこんな文章を書いたのか本当は物理アドベントカレンダーとして、様々な計算機アーキテクチャにおける「矢印の物理実装」を概観する予定でした。 CMOS回路・リレー回路・マリオメーカー・マインクラフト等で作られた論理回路を、矢印を中心に眺める予定だったのです。 ところが書き進めるうちに、「そもそもなぜ矢印を重視するのか？」というモチベーションを語らないと話にならないという認識に達し、こういう記事になってしまいました。 物理っぽい話はまた別の機会に。。。
脚注わかりやすさを優先するため、キーボードやディスプレイをCPUに直結した回路図を描いた。実際のコンピュータではCPUの前段に様々なモジュールが挟まる。 ↩
ちなみに「ワイヤーの信号が離散値化されている」という性質はまぁまぁ本質的だと思うが、しかしそれより矢印の方が重要だと思う。まぁこのあたりの優先順位は答えが定まるものでは無いだろう。 ↩
リレー式のコンピュータにおける矢印の正体は、おおむね電流の向きと考えて良い。本当はこうした矢印の実装をアドベントカレンダーで詳述したかったのだが、その前提の話題で分量が逼迫したので、割愛した。 ↩
和書だけでも膨大な量の解説書が出版されており、洋書まで含めるとチェックしきれなかった。 ↩
アドベントカレンダーに自著の紹介を載せて良いのか、Qiitaのレギュレーションを読んでもよく分からなかったのだが、しかし企業アカウントもあるので大丈夫だろう。たぶん。 ↩
色覚異常者の方に読みにくい配色で出版してしまったので、色違いバージョンのPDFを提供しています。ご不便をおかけします。[https://book.mynavi.jp/pcbook/b/detail/id=119121](https://book.mynavi.jp/pcbook/b/detail/id=119121) ↩
スイッチング理論の発見史については、この資料が大変詳しい。 [https://www.jstage.jst.go.jp/article/essfr/3/4/3_4_4_9/_pdf](https://www.jstage.jst.go.jp/article/essfr/3/4/3_4_4_9/_pdf) ↩
正直これがめっちゃ効いてる気がする。 ↩


---

## 実際に回路を触ってみよう


# 実際に回路を繋いでみる


## 静電気


ICは静電気に弱い

1. 静電気を溜めない
2. 静電気を発生させない
3. 人間は電気をよく通す→静電気がたまらない
4. しかし、スリッパなどの絶縁体の上にいるとバリバリ帯電する
5. ICに静電気を流さない
6. 他の方法で放電する。人間-IC-机で放電したら最悪
- 電源も必要

電源にはプラスとマイナスがある。ACアダプタにもプラスの極性表示として+と-がある。電圧の種類が増えてくると、-12V, -5V, GND(0), +3.3V, +5V, +12Vなどと書かれている。これらは、すべてGNDからの相対値。

1. 5V出力の電源
2. もちろんCPUを動作させる際にも使う
3. 本書の回路で使用 する74HCシリーズは消費電力の少ないCMOSで作られている
4. ロジック回路自体に電流はほとんど必要ない
5. 多分100~200mAもあれば十分
