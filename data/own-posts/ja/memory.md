---
title: Memory
genre: computers
---

## overview

記憶階層, 高速なものほど高価
`![Memory Hierarchy](../images/mr-memory-hierarchy.jpeg)`
<img src="images/mr_memory-hierarchy.jpeg" alt="Memory Hierarchy" width="500" height="auto">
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


    `![image]()`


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
