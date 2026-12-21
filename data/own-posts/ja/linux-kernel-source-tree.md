---
title: 'Linux kernel: source tree'
genre: linux
---

## linux-kernel

[child page: network.md]

## repo-structure

世間には「コンピュータサイエンス」「Linuxの仕組み」などに関する技術書や学術書が数多く存在する。
また、「コンピュータサイエンス」に限らず、その下部領域に思える「ネットワーク」「プログラミング言語」などの領域も、コンテンツが溢れかえっている。

しかしながら、全てはLinux Kernelのソースコードや、データモデリングを理解すれば、理解できる。

コンピュータやそれにまつわる技術を知りたければLinux Kernelとその周辺の知識を深く習得することで、後から勝手についてくるように理解できるのだ。

それは何もソフトウェア的な側面にとどまらない。メモリやプロセッサ、ネットワークの物理的レイヤー、ストレージディスクに関する知識や扱い方も理解できるようになる。

一神教の経典に喩えると分かりやすい。ある一神教について、周辺知識も含めて、詳細かつ正確に知りたければ、その宗教の経典を読み込めば良い。その経典の構造がそのままその宗教の構造だし、その経典にかかれている外界の捉え方、「大きな物語」が、そのままその宗教の教義そのものだからだ。

つまりは、下手な「解説書」「入門書」をいくら読んでも、コンピュータの本質は理解できない。本質に「近づいた」「おぼろげにわかった」と感じることはできるかもしれないが、その本質に「到達する」ことはできない。

- [ ] 制御者ディレクトリの、詳細

- [ ] ローカルで開発する方法

- [ ] 主要ドキュメント

- [ ] コミュニティ探索

---

## Overall MECE Structure of the Top-Level Directories

The 24 top-level directories and 18 top-level files can be classified along the following dimensions in a mutually exclusive and collectively exhaustive (MECE) way. The files do not run inside the kernel, so they all sit under Kernel Development Support, mixed with the directories (2026-11-03).

### Shared Libraries

[child page: include/]

- **`include/`**** vs ****`lib/`**
  `include/`はヘッダファイルのみ（インターフェース宣言）。`lib/`は実装コード（汎用アルゴリズムの実体）。宣言と実装で相互排他。
  `lib/`は自分でも処理を実行するため、2026-11-03に制御者の下の「補助制御者」へ移した。

### Runs at Boot

[child page: usr/]

[child page: init/]

[child page: certs/]

- **`init/`**** vs ****`usr/`**** vs ****`certs/`**
  `init/`は起動手順の実行（`start_kernel()`からルートFSのマウント、PID 1の起動まで）
  `usr/`はルートFSが使えない起動直後のための初期環境（initramfs）の素材生成。
  `certs/`はモジュール署名検証に使う証明書・鍵の組み込み。
  「手順」「初期環境」「信頼の起点」という別々の目的を担当。重複なし。

### Always Running

#### Absorbers

差分の吸収の仕方は？

[child page: arch/]

[child page: crypto/]

[child page: drivers/]

[child page: sound/]

- **`arch/`**** vs ****`drivers/`**
  `arch/`はCPU命令セット固有コード（MMU・割り込みコントローラ等）。`drivers/`はペリフェラルデバイス固有コード。CPUとデバイスは別物。

- **`sound/`**** vs ****`drivers/`**
  `sound/`はALSAフレームワーク全体（コア層＋オーディオドライバ）を内包。`drivers/`はオーディオ以外のすべてのハードウェアドライバを内包。

- **`crypto/`**** vs ****`security/`**
  `crypto/`は暗号アルゴリズムの実装（AES・SHA等のプリミティブ）。`security/`はLSMフレームワークとアクセス制御ポリシー。暗号化と認可制御は別レイヤー。

- **制御者→吸収者の向きは必ず成り立つか**
  必ずではない。「誰が命令するか（呼ばれ方を決めるか）」で見ればおおむね制御者→吸収者だが、「コードが誰を直接呼ぶか」で見るとほぼ逆向きになる。成り立つのは「制御者が型を決め、吸収者がそれを実装する」という向き。
  - `drivers/`（命令は上から、呼び出しは下から）: 制御者はドライバの関数を名前で呼ばず、ドライバが登録した関数ポインタ経由で呼ぶ。ネットワークは `include/linux/netdevice.h:5455` `ops->ndo_start_xmit()` が、e1000eが `drivers/net/ethernet/intel/e1000e/netdev.c:7361` で登録した `e1000_xmit_frame` を呼ぶ。ブロックは `block/blk-mq.c:2131` `q->mq_ops->queue_rq()` が `drivers/block/virtio_blk.c:1236` で登録された関数を呼ぶ。逆にドライバは制御者を名前で直接呼ぶ（`netdev.c:7721` `register_netdev()`）。数えると `drivers/`→`kernel/` は約8万1千回、→`net/` は約2万1千回。受信ではドライバの方から動き出し、割り込みで起きたドライバが `netdev.c:585` `napi_gro_receive()` でパケットを `net/` へ押し上げる。
  - `arch/`（両方向に直接呼ぶ）: 1回のビルドでアーキテクチャは1つに決まるので関数ポインタを挟まない。上から下は `kernel/sched/core.c:5583` `switch_to()`、下から上は `arch/x86/mm/fault.c:1394` がページフォルトを受けて `mm/` の `handle_mm_fault()` を呼ぶ。
  - `crypto/`（いちばん素直に一方向）: `fs/`と`net/`がcrypto API（`crypto_aead_encrypt()`など）を呼び、`crypto/`からはロック程度しか呼び返さない。
  呼び出し回数は正規表現で数えた概算。file:lineは実際に読んで確認した（nguekwang/linux 66d710c335、2026-11-03）。

#### Controllers

**主制御者（資源ドメインを持ち、いつ誰に渡すかを判断する）**

[child page: kernel/]

[child page: fs/]

[child page: block/]

[child page: io_uring/]

[child page: mm/]

[child page: security/]

[child page: virt/]

- **`kernel/`**** vs ****`mm/`**** vs ****`fs/`**** vs ****`net/`**** vs ****`block/`**** vs ****`ipc/`**** vs ****`io_uring/`**
  それぞれ「プロセス」「メモリ」「ファイル」「ネットワーク」「ブロックI/O」「SysV IPC」「非同期I/O」という独立した資源ドメインを担当。重複なし。`net/`と`ipc/`はプロセス間のやり取りを担当するので、下の「通信」にまとめた（2026-11-03）。

**主制御者のうち、プロセス間のやり取りを担当するもの（通信）**

[child page: net/]

[child page: ipc/]

- **`net/`**** vs ****`ipc/`****（ネットワークとIPCの違い）**
  **やり取りとは何か**: あるプロセスのメモリにあるバイト列を、別のプロセスのメモリへコピーし、相手を起こすこと。プロセス同士は互いのメモリを見られないので、必ずカーネル経由になる。パイプでは書き込み `fs/pipe.c:564` `copy_page_from_iter()`（送り手→カーネルのページ）と読み出し `fs/pipe.c:418` `copy_page_to_iter()`（カーネルのページ→受け手）の2回のコピーだけで済む。
  **本質的な違い**: 送り手と受け手が同じカーネルの実体（同じメモリ）を共有しているかどうか。バージョンやディストリが同じでも、別のマシンで起動していれば別の実体になる。
  - IPC（同じ実体）: メモリやポインタをそのまま渡せる。共有メモリは同じ物理ページを両方にマップする（`ipc/shm.c:1664` `do_mmap()`）。AF_UNIXはfdを `struct file *` ポインタのままメッセージに載せる（`net/core/scm.c:115` `fget_raw()`、`net/unix/af_unix.c:1946`）。接続先も自分のカーネルの表からしか探さない（`net/unix/af_unix.c:1219` `kern_path()`）。
  - ネットワーク（別の実体）: 渡せるのはバイト列だけなので、自分で説明を書き込む。TCPヘッダのポートと順番号（`net/ipv4/tcp_output.c:1687-1689`、`htonl()`でバイト順をそろえる）、チェックサム（同`:1741`）、IPヘッダの宛先とTTL（`net/ipv4/ip_output.c:167-169`）、失われたときの再送（`net/ipv4/tcp_timer.c:536` `tcp_retransmit_timer()`）。NICへ渡すのは `include/linux/netdevice.h:5455` `ndo_start_xmit()`、受け取るのは `net/core/dev.c:6175` `__netif_receive_skb_core()`。
  **ディレクトリはなぜ別か**: ディレクトリは「マシン内か外か」ではなく、どの共通の土台に乗っているかで分かれている。
  - `ipc/`: keyで名前を付けるオブジェクト（System Vのmsg/sem/shmとPOSIX mq）。`include/linux/ipc.h:12-16` の `struct kern_ipc_perm` と、作成処理を共通化した `ipc/util.c:670` `ipcget()` を共有する。System V UNIX由来。
  - `net/`: `socket()`（`net/socket.c:1833`）で作るもの全部。BSD UNIX由来。AF_UNIXはマシン内のIPCだが、`net/unix/af_unix.c:3972` `sock_register()` でソケット層に登録されるので `net/` にある。
  - パイプは `fs/pipe.c:1620` `register_filesystem()` でファイルとして実装されるので `fs/`、シグナルは `kernel/signal.c:4042` `kill` なので `kernel/`。
  **境目の例**: 127.0.0.1へのTCPは同じマシン内でも、ヘッダ作成・チェックサム・再送を全部通り、最後に `drivers/net/loopback.c:90` `__netif_rx()` で自分に戻すだけ。つまり「ネットワーク」は物理的な場所ではなく、相手が別のカーネルだという前提で書かれたコードかどうかで決まる。
  （nguekwang/linux 66d710c335 で確認、2026-11-03）

**補助制御者（自分でも処理するが、基本は指示待ち）**

[child page: lib/]

- **主制御者 vs ****`lib/`**
  主制御者は資源を持ち、方針を決める。`lib/`は資源も方針も持たず、主制御者や吸収者から呼ばれたときだけ処理する（例: `lib/sort.c`の`sort()`は渡された配列を並べて返すだけ）。AIで例えると、主制御者がメインのエージェント、`lib/`はサブエージェント。ただし一部は仕事の途中で主制御者を呼ぶ（`lib/rhashtable.c:464`は`kernel/`のワークキュー、`lib/kobject.c:73`は`fs/`のsysfsを使う）。

## Kernel Development Support

カーネルの中では動かず、ホストのmake・開発者・gitが使うもの。トップレベルのファイル18個もここに入れ、ディレクトリと混ぜて役割ごとにまとめた（2026-11-03、nguekwang/linux 66d710c335 で確認）。

### ビルド（ホストでカーネルを組み立てる）

| ファイル | 役割 |
| --- | --- |
| `Makefile` | `make`の入口。`Makefile:2-5`のVERSION/PATCHLEVEL/SUBLEVELがuname -rの元。`Makefile:380`で`scripts/Kbuild.include`を読む |
| `Kbuild` | サブディレクトリへ降りる前に共通の生成ヘッダを作る（`Kbuild:10` `include/generated/bounds.h`、`Kbuild:28` `asm-offsets.h`） |
| `Kconfig` | 設定メニューの根。`Kconfig:10-34`でinit/ mm/ net/ drivers/ fs/ security/ crypto/ lib/ io_uring/ のKconfigを読み込む |

[child page: scripts/]

- **ビルドの3ファイル vs ****`scripts/`**
  3ファイルは「何をどの順で組み立てるか」の定義。`scripts/`はそれを実行する道具（Kconfigを解釈する`scripts/kconfig/`、モジュールを検査する`scripts/mod/`など）。中身はカーネルに何を入れるかを決めるが、どちらもホストで動くだけなのでここに置く。

### コードの品質チェック・整形

| ファイル | 役割 |
| --- | --- |
| `.editorconfig` | エディタ共通の文字コード・改行・インデント（CとMakefileはタブ幅8） |
| `.clang-format` | Cの自動整形ルール |
| `.cocciconfig` | Coccinelle（Cの意味的パッチ）の実行オプション。規則本体は`scripts/coccinelle/` |
| `.rustfmt.toml` | Rustの整形設定 |
| `.clippy.toml` | Rustのリンター設定（`kernel::dbg`を禁止） |
| `.pylintrc` | Pythonのリンター設定（`tools/lib/python`をパスに足す） |

### 開発・学習用プログラム

[child page: tools/]

[child page: samples/]

- **`scripts/`**** vs ****`tools/`**
  `scripts/`はビルド時にホスト上で動くスクリプト。`tools/`は開発者が手動で使うユーザー空間プログラム。実行タイミングと用途が異なる。

- **`samples/`**** vs ****`tools/`**
  `samples/`はカーネル機能の使い方を示すサンプルコード（学習用）。`tools/`は実際の開発・デバッグ・計測に使う実用ツール。

### 文書

| ファイル | 役割 |
| --- | --- |
| `README` | 入口の案内。Documentation/の主要ページへのリンク集 |
| `AGENTS.md` | `README`へのシンボリックリンク。AIエージェントが読む決まった名前に合わせたもの |

[child page: Documentation/]

### ライセンス

| ファイル | 役割 |
| --- | --- |
| `COPYING` | 「GPL-2.0 WITH Linux-syscall-note」の宣言だけで、本文は`LICENSES/`を指す（`COPYING:3`、`:8`、`:12`） |

[child page: LICENSES/]

### 人と連絡先

| ファイル | 役割 |
| --- | --- |
| `MAINTAINERS` | サブシステムごとの担当者（約3万行）。`scripts/get_maintainer.pl:357-368`が読んでパッチの送り先を出す |
| `.get_maintainer.ignore` | `get_maintainer.pl`が候補から外す人（`scripts/get_maintainer.pl:218`） |
| `CREDITS` | 過去の主な貢献者 |
| `.mailmap` | 同じ人の別表記の名前・メールを1つにまとめる（git shortlog用） |

### gitの設定

| ファイル | 役割 |
| --- | --- |
| `.gitignore` | ビルド生成物を追跡しない |
| `.gitattributes` | `*.[ch]`をcpp、`*.rs`をrustとしてdiff表示する |

### Rust対応

[child page: rust/]

- **`rust/`****の置き場所（見直し候補）**
  `rust/`の`kernel`クレートはCONFIG_RUSTのときカーネルにリンクされて動くので、厳密にはShared Libraries寄り。今は元の位置のまま。

---

- ## Documentation/
  ここに隠れたコンテンツを書きます。
複数行でもOK。
  - リスト
  - もできる

1. Process management

1. Prcess scheduling

1. Memory management

1. Device access

1. File system

1. Memory hierarhcy

1. Block layer

1. Vitualization

1. Container

## アーキテクチャ差分の吸収機構

### 1. 差分の全体像

| カテゴリ | 具体的な差分 |
| --- | --- |
| **レジスタ・ABI** | 引数渡し：スタック（x86-32）vs レジスタ（ARM/RISC-V）、レジスタ幅 32/64bit |
| **MMU・ページテーブル** | ページサイズ（4KB/16KB/64KB）、階層数（2〜5段） |
| **システムコール** | `syscall`（x86）/ `svc`（ARM）/ `ecall`（RISC-V） |
| **割り込み・例外** | ベクターテーブル形式、レジスタ退避方法 |
| **メモリオーダリング** | x86=TSO（強順序）/ ARM=弱順序 → バリア命令の必要タイミングが異なる |
| **I/Oアクセス** | Memory-Mapped I/O（汎用）vs Port I/O（x86固有：`in`/`out`命令） |
| **アトミック操作** | `cmpxchg`（x86）vs LL/SC（`ldrex/strex`, `lr/sc`）（ARM/RISC-V） |
| **コンテキストスイッチ** | 保存レジスタの種類（呼び出し規約依存）、FPU状態の保存タイミング |

---

### 2. 吸収の3つの手段

```
カーネルコア（共通コード）
        ↓  同じ名前で呼ぶ
┌───────────────────────────────┐
│  手段1: ヘッダの差し替え       │  arch/x86/include/asm/
│  手段2: asm-generic オプトイン │  include/asm-generic/
│  手段3: 関数・マクロIF         │  arch/arm64/include/asm/
└───────────────────────────────┘
        ↓  各CPUの命令に翻訳
    arch/ 層（アダプター）
```

| 手段 | 仕組み | 使いどころ |
| --- | --- | --- |
| **ヘッダ差し替え** | `asm/` をビルド時に `arch/<target>/include/asm/` へ解決 | ほぼすべての差分の基本メカニズム |
| **asm-generic オプトイン** | 汎用実装を `include/asm-generic/` に置き、アーキ側が宣言して採用 | 独自最適化不要なアーキが共通実装を流用する場合 |
| **関数・マクロIF** | コアは決まった関数名を呼ぶだけ、実装は各アーキが提供 | システムコール、コンテキストスイッチ等の振る舞いが大きく異なる部分 |

---

### 3. 構造の本質（一言で）

> **「カーネルコアが呼ぶ関数・型・マクロの集合」＝共通インターフェース****`arch/`**** ＝ それを各CPUの命令に翻訳するアダプター層**

```
カーネルコア              arch/ アダプター
─────────────            ─────────────────────────
switch_to()       →      x86版 / ARM64版 / RISC-V版
local_irq_disable() →    cli命令 / cpsid命令 / csrci命令
smp_mb()          →      (x86: 暗黙的) / ARM: dmb ish命令
```

コアは「何をするか」だけを知っており、「どう実現するか」は完全に `arch/` に委譲されています。

### Linux Kernel と Process Model(silver-lake/tech/`[space.md](http://space.md/)` から移行)
## Linux Kernel & Process Model
### 1. Why the Kernel Exists
Processes cannot be trusted to access hardware directly. Without the kernel, any process could read or write any memory, corrupt the entire system, or monopolize hardware resources.
The kernel exists as the **sole, trusted intermediary** between untrusted processes and hardware:
```javascript
Without kernel:   process ──────────────────► hardware  (dangerous)
With kernel:      process → syscall → kernel → driver → hardware  (controlled)
```
The kernel provides three core roles:
| Role | Meaning |
| --- | --- |
| **Abstraction** | Hides hardware complexity (everything is a file) |
| **Protection** | Prevents processes from accessing hardware directly |
| **Arbitration** | Fairly allocates shared resources (CPU, memory, devices) |
---
### 2. CPU Modes
The kernel's authority is not a software convention — it is **physically enforced by the CPU**.
General-purpose CPUs have two modes:
| Mode | Also called | Privilege |
| --- | --- | --- |
| **Kernel mode** | Ring 0 | Unrestricted — full hardware access |
| **User mode** | Ring 3 / Userland / User space | Restricted — certain instructions are forbidden |
> Note: Some CPU architectures have more than two rings, but kernel mode and user mode are the two that matter in practice.
---
### 3. Spaces
"Space" refers to a **privilege boundary** tied directly to the CPU's current mode.
```javascript
┌─────────────────────────┐
│      User Space         │  ← processes run here (user mode)
│  process A  process B   │
└────────────┬────────────┘
             │  syscall (boundary crossing)
┌────────────▼────────────┐
│      Kernel Space       │  ← kernel + drivers run here (kernel mode)
│   scheduler, drivers,   │
│   memory management...  │
└─────────────────────────┘
```
| Space | CPU Mode | Who lives here | Access |
| --- | --- | --- | --- |
| **User Space** | User mode | Processes, applications | Restricted |
| **Kernel Space** | Kernel mode | Kernel, drivers | Unrestricted |
The boundary exists for **stability and security** — a crashing user-space process cannot corrupt the kernel.
---
### 4. Virtual Address Space & Segments
Each process gets its own **private virtual address space** — an illusion that it owns all memory. The kernel maps this to physical RAM behind the scenes.
```javascript
Memory
├── Kernel Space              (one, shared across all processes)
└── User Space
    └── per-process virtual address space
        ├── Text    — program code
        ├── Data    — global/static variables
        ├── Heap    — dynamic memory (malloc), grows upward
        └── Stack   — function calls, local variables, grows downward
```
> These are **segments**, not spaces. They are logical divisions within user space — organized by convention, not enforced by a hardware boundary.
---
### 5. System Calls (syscall)
*(to be filled)*
---
### 6. Rings
*(to be filled)*

### How to learn CS(silver-lake/tech/`[overview.md](http://overview.md/)` から移行)
### How to learn CS?
**Conclusion: A site for learning computer science practically through OSS.**
#### Reason 1: The foundation of computer science is reading source code
CS concepts tend to be abstract, making it hard to visualize concrete behavior through theory alone. Reading actual source code makes those concepts concrete.
#### Reason 2: OSS is the ideal learning material
OSS (Open Source Software) is software whose source code anyone can freely download, read, and modify.
Why use OSS:
1. Source code is freely available to read and modify
1. Widely used in real business and development environments
1. Business-specific noise and complexity are stripped away
1. Refined over years by many expert contributors
#### Scope: What This Site Covers
Within "computer science," coverage is limited to techniques up to the level of operating with source code. The OS covered is principally Linux and its distributions only.
#### Reference: Key OSS Repositories
```bash
git clone --depth 1 <URL>
```
| Project | URL |
| --- | --- |
| Linux | `https://github.com/torvalds/linux.git` |
| X11 | `https://gitlab.freedesktop.org/xorg/xserver.git` |
| Wayland | `https://gitlab.freedesktop.org/wayland/wayland.git` |

### Linux Kernelの全体像: 確認事項・ディレクトリ一覧・MECE構造(silver-lake/tech/`[kernel.md:1355](http://kernel.md:1355/)`-1426 から移行)
- [ ] init, cert, usrが何をしてるか
- [ ] 吸収者ディレクトリの、差分の吸収の仕方
- [ ] 制御者ディレクトリの、詳細
- [ ] ローカルで開発する方法
- [ ] 主要ドキュメント
- [ ] コミュニティ探索
- arch/
  - alpha/ arc/ arm/ arm64/ csky/ hexagon/ loongarch/ m68k/ microblaze/ mips/ nios2/ openrisc/ parisc/ powerpc/ riscv/ s390/ sh/ sparc/ um/ x86/ xtensa/
- block/
  - partitions/
- certs/
- crypto/
  - asymmetric_keys/ async_tx/ krb5/
- drivers/
  - accel/ accessibility/ acpi/ amba/ android/ ata/ atm/ auxdisplay/ base/ bcma/ block/ bluetooth/ bus/ cache/ cdrom/ cdx/ char/ clk/ clocksource/ comedi/ connector/ counter/ cpufreq/ cpuidle/ crypto/ cxl/ dax/ dca/ devfreq/ dibs/ dio/ dma/ dma-buf/ dpll/ edac/ eisa/ extcon/ firewire/ firmware/ fpga/ fsi/ fwctl/ gnss/ gpio/ gpib/ gpu/ greybus/ hid/ hsi/ hte/ hv/ hwmon/ hwspinlock/ hwtracing/ i2c/ i3c/ idle/ iio/ infiniband/ input/ interconnect/ iommu/ ipack/ irqchip/ leds/ macintosh/ mailbox/ mcb/ md/ media/ memory/ memstick/ message/ mfd/ misc/ mmc/ most/ mtd/ mux/ net/ nfc/ ntb/ nubus/ nvdimm/ nvme/ nvmem/ of/ opp/ parisc/ parport/ pci/ pcmcia/ peci/ perf/ phy/ pinctrl/ platform/ pmdomain/ pnp/ power/ powercap/ pps/ ptp/ pwm/ rapidio/ ras/ regulator/ remoteproc/ reset/ rpmsg/ rtc/ s390/ scsi/ sh/ siox/ slimbus/ soc/ soundwire/ spi/ spmi/ ssb/ staging/ target/ tc/ tee/ thermal/ thunderbolt/ tty/ ufs/ uio/ usb/ vdpa/ vfio/ vhost/ video/ virtio/ vme/ w1/ watchdog/ xen/ zorro/
- fs/
  - 9p/ adfs/ affs/ afs/ autofs/ befs/ bfs/ btrfs/ cachefiles/ ceph/ coda/ configfs/ cramfs/ crypto/ debugfs/ devpts/ dlm/ ecryptfs/ efivarfs/ efs/ erofs/ exfat/ exportfs/ ext2/ ext4/ f2fs/ fat/ freevxfs/ fuse/ gfs2/ hfs/ hfsplus/ hostfs/ hpfs/ hugetlbfs/ iomap/ isofs/ jbd2/ jffs2/ jfs/ kernfs/ lockd/ minix/ netfs/ nfs/ nfs_common/ nfsd/ nilfs2/ nls/ notify/ ntfs/ ntfs3/ ocfs2/ omfs/ openpromfs/ orangefs/ overlayfs/ proc/ pstore/ qnx4/ qnx6/ quota/ ramfs/ resctrl/ romfs/ smb/ squashfs/ sysfs/ tests/ tracefs/ ubifs/ udf/ ufs/ unicode/ vboxsf/ verity/ xfs/ zonefs/
- include/
  - acpi/ asm-generic/ clocksource/ crypto/ cxl/ drm/ dt-bindings/ hyperv/ keys/ kunit/ kvm/ linux/ math-emu/ media/ memory/ misc/ net/ pcmcia/ ras/ rdma/ rv/ scsi/ soc/ sound/ target/ trace/ uapi/ ufs/ vdso/ video/ xen/
- init/
- io_uring/
- ipc/
- kernel/
  - bpf/ cgroup/ configs/ debug/ dma/ entry/ events/ futex/ gcov/ irq/ kcsan/ livepatch/ liveupdate/ locking/ module/ power/ printk/ rcu/ sched/ time/ trace/ unwind/
- lib/
  - 842/ crc/ crypto/ dim/ fonts/ kunit/ lz4/ lzo/ math/ pldmfw/ raid/ raid6/ reed_solomon/ test_fortify/ tests/ vdso/ xz/ zlib_deflate/ zlib_dfltcc/ zlib_inflate/ zstd/
- mm/
  - damon/ kasan/ kfence/ kmsan/ tests/
- net/
  - 6lowpan/ 802/ 8021q/ 9p/ appletalk/ atm/ batman-adv/ bluetooth/ bpf/ bridge/ can/ ceph/ core/ dcb/ devlink/ dns_resolver/ dsa/ ethernet/ ethtool/ handshake/ hsr/ ieee802154/ ife/ ipv4/ ipv6/ iucv/ kcm/ key/ l2tp/ l3mdev/ lapb/ llc/ mac80211/ mac802154/ mctp/ mpls/ mptcp/ ncsi/ netfilter/ netlabel/ netlink/ nfc/ nsh/ openvswitch/ packet/ phonet/ psample/ psp/ qrtr/ rds/ rfkill/ rxrpc/ sched/ sctp/ shaper/ smc/ strparser/ sunrpc/ switchdev/ tipc/ tls/ unix/ vmw_vsock/ wireless/ x25/ xdp/ xfrm/
- rust/
  - bindings/ helpers/ kernel/ macros/ pin-init/ proc-macro2/ quote/ syn/ uapi/
- samples/
  - acrn/ auxdisplay/ binderfs/ bpf/ cgroup/ check-exec/ configfs/ connector/ coresight/ damon/ fanotify/ fprobe/ ftrace/ hid/ hidraw/ hung_task/ hw_breakpoint/ kdb/ kfifo/ kmemleak/ kobject/ kprobes/ landlock/ livepatch/ mei/ nitro_enclaves/ pfsm/ pidfd/ pktgen/ qmi/ rpmsg/ rust/ seccomp/ timers/ trace_events/ trace_printk/ tsm-mr/ uhid/ user_events/ v4l/ vfio-mdev/ vfs/ watch_queue/ watchdog/ workqueue/
- scripts/
  - atomic/ bash-completion/ basic/ clang-tools/ coccinelle/ crypto/ dtc/ dummy-tools/ gcc-plugins/ gdb/ gendwarfksyms/ genksyms/ include/ ipe/ kconfig/ ksymoops/ livepatch/ mod/ package/ selinux/ tracing/
- security/
  - apparmor/ bpf/ integrity/ ipe/ keys/ landlock/ loadpin/ lockdown/ safesetid/ selinux/ smack/ tomoyo/ yama/
- sound/
  - ac97/ aoa/ arm/ atmel/ core/ drivers/ firewire/ hda/ i2c/ isa/ mips/ oss/ parisc/ pci/ pcmcia/ ppc/ sh/ soc/ sparc/ spi/ synth/ usb/ virtio/ x86/ xen/
- tools/
  - accounting/ arch/ bootconfig/ bpf/ build/ certs/ cgroup/ counter/ crypto/ debugging/ dma/ docs/ firewire/ firmware/ gpio/ hv/ iio/ include/ kvm/ laptop/ leds/ lib/ memory-model/ mm/ net/ objtool/ pcmcia/ perf/ power/ rcu/ sched/ sched_ext/ scripts/ sound/ spi/ testing/ thermal/ time/ tracing/ unittests/ usb/ verification/ virtio/ wmi/ workqueue/ writeback/
- usr/
  - dummy-include/ include/
- virt/
  - kvm/ lib/
---
### トップレベル全体のMECE構造
トップレベルの24ディレクトリは、以下の軸で相互排他・完全網羅的に分類できる。
### 共通ライブラリ
`include/` `lib/`
### 起動時に実行
`init/` `usr/` `certs/`
### 常時実行
#### 吸収者
`arch/` `block/` `crypto/` `drivers/` `fs/` `sound/`
#### 制御者
`io_uring/` `ipc/` `kernel/` `mm/` `net/`  `security/` `virt/`
## kernel開発の支援
`Documentation/` `LICENSES/` `samples/` `scripts/` `tools/` `rust/`
#### 主要な兄弟間の境界線

## linux-kernel/LICENSES/

リポジトリ内で使用されるすべてのSPDXライセンスのテキストを格納する。`SPDX-License-Identifier:`タグで参照される。

**兄弟との棲み分け**: `COPYING`はLinuxカーネル本体のGPLv2ライセンス全文を1ファイルで提供。`LICENSES/`はサードパーティコードを含む多様なライセンスのすべてを種別ごとに整理する。

#### `deprecated/`

使用を非推奨とされたライセンスのテキスト（新規追加不可）。

#### `dual/`

デュアルライセンス（例：GPL-2.0 OR MIT）のテキスト。

#### `exceptions/`

GPLの例外条項テキスト（例：Linux-syscall-note）。ユーザー空間へのヘッダ利用許可等。

#### `preferred/`

推奨ライセンスのテキスト（GPL-2.0-only, MIT, BSD-2-Clause等）。新規コードへの使用を推奨。

## linux-kernel/arch/

CPU命令セットアーキテクチャ（ISA）固有のコードをすべてここに集約する。各サブディレクトリが1つのISAに対応し、ブート処理・割り込みハンドラ・MMU操作・システムコールエントリ等のハードウェア依存部分を実装する。

**兄弟との棲み分け**: `arch/`はCPU固有コードの唯一の置き場所。`drivers/`はデバイスペリフェラル固有コード。`kernel/`はアーキテクチャ非依存のOS機能。この3者でハードウェア依存性を段階的に吸収する。

**サブディレクトリのMECE性**: 各サブディレクトリはCPUの命令セットアーキテクチャで完全に相互排他的に分類される。ある1つのCPUコアが2つのISAに同時に属することはなく、サポートされる全ISAがいずれかのサブディレクトリをカバーする。

| ディレクトリ | 役割 |
| --- | --- |
| `alpha/` | Digital Equipment Corporation（DEC）製 Alpha（64bit RISC）アーキテクチャ向けコード。現在はレガシー扱いだが保守継続中。 |
| `arc/` | Synopsys ARC（組み込み向け32bit RISC）アーキテクチャ向けコード。IoT・組み込み機器で使用。 |
| `arm/` | 32bit ARM（ARMv4〜ARMv7）アーキテクチャ向けコード。スマートフォン・組み込み機器で広く使われた世代。 |
| `arm64/` | 64bit ARM（AArch64/ARMv8以降）アーキテクチャ向けコード。スマートフォン・Apple Silicon・AWS Graviton等の現行主流アーキテクチャ。 |
| `csky/` | 杭州中天微電子（C-SKY）製 32bit RISCアーキテクチャ向けコード。中国製組み込みCPU。 |
| `hexagon/` | Qualcomm Hexagon DSPアーキテクチャ向けコード。主にスマートフォンのモデム/DSPに使用。 |
| `loongarch/` | Loongson（龍芯）製 LoongArch 64bit RISCアーキテクチャ向けコード。中国製汎用CPU。 |
| `m68k/` | Motorola 68000系アーキテクチャ向けコード。旧Mac・Amiga・Atari等のレガシーハードウェア。 |
| `microblaze/` | Xilinx MicroBlaze（FPGAソフトコアCPU）アーキテクチャ向けコード。 |
| `mips/` | MIPS（32/64bit RISC）アーキテクチャ向けコード。ルーター・ゲーム機・組み込み機器で使用。 |
| `nios2/` | Intel（旧Altera）Nios II（FPGAソフトコアCPU）アーキテクチャ向けコード。 |
| `openrisc/` | OpenRISC（オープンソースCPU設計）アーキテクチャ向けコード。 |
| `parisc/` | HP PA-RISC（Hewlett-Packard製）アーキテクチャ向けコード。旧HP UNIXワークステーション。 |
| `powerpc/` | IBM PowerPC・POWER（32/64bit）アーキテクチャ向けコード。IBMサーバー・旧Mac・組み込み機器で使用。 |
| `riscv/` | RISC-V（オープンソース命令セット）アーキテクチャ向けコード。急速に普及中の新世代オープンISA。 |
| `s390/` | IBM System z（zArchitecture）アーキテクチャ向けコード。IBMメインフレーム専用。 |
| `sh/` | SuperH（ルネサス製32bit RISC）アーキテクチャ向けコード。家電・組み込み機器で広く使用された。 |
| `sparc/` | Sun/Oracle SPARC（32/64bit）アーキテクチャ向けコード。旧Sunワークステーション・Oracle SERVERで使用。 |
| `um/` | User Mode Linux（UML）向けコード。Linuxカーネル自身を通常のユーザー空間プロセスとして実行するための仮想アーキテクチャ。 |
| `x86/` | Intel x86（IA-32）およびAMD64/Intel 64（x86_64）の両方を扱うコード。デスクトップ・サーバー・クラウドの主力アーキテクチャ。 |
| `xtensa/` | Tensilica Xtensa（設定可能RISC）アーキテクチャ向けコード。Espressif ESP32等の組み込みCPUで使用。 |

The `arch/` directory contains **architecture-specific code** for all CPU architectures supported by Linux. Each subdirectory implements the low-level, hardware-dependent functionality required to make Linux run on that particular processor family.

**Total Architectures:** 21
**Organization:** One subdirectory per architecture
**Purpose:** Isolate hardware-specific code from the portable kernel core
**Philosophy:** “Write once, port everywhere” - most kernel code is in common areas (kernel/, mm/, fs/), while arch/ provides the platform-specific glue.

### Architecture List & Categories

#### Tier 1: Major Production Architectures

Widely used, actively developed, excellent support.

#### `x86/` - x86 and x86-64 (AMD64/Intel 64)

- **Processors:** Intel, AMD processors

- **Modes:** 32-bit (i386), 64-bit (x86_64)

- **Usage:** Desktops, laptops, servers, cloud

- **Features:**
  - Extremely mature codebase
  - Advanced virtualization (KVM, Xen)
  - Intel SGX, TDX, AMD SEV support
  - Extensive CPU feature detection
  - APIC, IOAPIC interrupt controllers
  - Page table isolation (PTI) for Meltdown
  - Retpoline for Spectre

- **Market Share:** Dominant in servers and desktops

- **Status:** Primary development platform

#### `arm64/` - 64-bit ARM (AArch64)

- **Processors:** ARM Cortex-A, Apple M-series, AWS Graviton, Ampere

- **Usage:** Smartphones, tablets, servers, embedded, Apple Macs

- **Features:**
  - ARMv8-A and newer
  - Scalable Vector Extension (SVE)
  - Pointer Authentication (PAC)
  - Branch Target Identification (BTI)
  - Memory Tagging Extension (MTE)
  - KVM virtualization

- **Growth:** Rapidly growing in servers and desktop (Apple Silicon)

- **Status:** Very active development

#### `arm/` - 32-bit ARM

- **Processors:** ARM Cortex-A (32-bit), older ARM cores

- **Usage:** Embedded systems, IoT, older smartphones

- **Features:**
  - ARMv6, ARMv7 support
  - Massive device tree support (100+ SoCs)
  - Thumb-2 instruction set

- **Status:** Mature, maintenance mode (being replaced by arm64)

#### `powerpc/` - PowerPC and POWER

- **Processors:** IBM POWER8/9/10, older PowerPC

- **Usage:** IBM servers, embedded (automotive, networking)

- **Features:**
  - Big endian and little endian
  - Hypervisor (PAPR, PowerVM)
  - KVM on POWER
  - VSX (Vector-Scalar Extension)

- **Status:** Active for POWER servers, declining for embedded

#### `s390/` - IBM System z (Mainframe)

- **Processors:** IBM z/Architecture

- **Usage:** IBM mainframes (z15, z16)

- **Features:**
  - 64-bit only
  - Extensive virtualization (z/VM, KVM)
  - Channel I/O subsystem
  - Crypto acceleration
  - High reliability features

- **Status:** Active, niche but critical market

#### `riscv/` - RISC-V

- **Processors:** SiFive, StarFive, various implementations

- **Usage:** Embedded, IoT, future servers

- **Features:**
  - Open ISA
  - 32-bit (rv32) and 64-bit (rv64)
  - Vector extension (RVV)
  - Hypervisor extension
  - Growing ecosystem

- **Status:** Rapidly evolving, high future potential

- **Note:** Newest major architecture (merged 2017)

#### Tier 2: Specialized & Embedded Architectures

Active but smaller user base, often embedded or specialized use.

#### `mips/` - MIPS Architecture

- **Processors:** Imagination Technologies MIPS

- **Usage:** Embedded (routers, networking), older systems

- **Features:**
  - Big and little endian
  - MIPS32, MIPS64
  - Compact instruction set

- **Status:** Declining (Imagination stopped licensing MIPS)

#### `parisc/` - HP PA-RISC

- **Processors:** HP PA-7xxx, PA-8xxx

- **Usage:** Legacy HP servers

- **Status:** Legacy, minimal development

#### `sparc/` - SPARC (Sun/Oracle)

- **Processors:** Oracle SPARC (formerly Sun UltraSPARC)

- **Usage:** Oracle servers (legacy)

- **Features:**
  - 32-bit (SPARC v8) and 64-bit (SPARC v9)
  - Register windows

- **Status:** Legacy, Oracle ended SPARC development in 2020

#### `sh/` - SuperH (Hitachi/Renesas)

- **Processors:** Renesas SuperH

- **Usage:** Embedded systems, older game consoles (Sega)

- **Status:** Minimal activity, legacy

#### `m68k/` - Motorola 68000

- **Processors:** MC68000, ColdFire

- **Usage:** Embedded systems, vintage computers (Amiga, Atari)

- **Status:** Maintenance mode, hobbyist support

#### `alpha/` - DEC Alpha

- **Processors:** Digital Equipment Corporation Alpha

- **Usage:** Legacy scientific computing

- **Status:** Dead architecture, minimal maintenance

#### `csky/` - C-SKY

- **Processors:** C-SKY CPU cores (Chinese)

- **Usage:** Embedded systems in China

- **Status:** Active in embedded market

#### `arc/` - Synopsys ARC

- **Processors:** ARC cores

- **Usage:** Embedded (SSD controllers, IoT)

- **Status:** Active in embedded

#### `microblaze/` - Xilinx MicroBlaze

- **Processors:** Xilinx soft-core processor

- **Usage:** FPGAs

- **Status:** Active in FPGA space

#### `nios2/` - Altera Nios II

- **Processors:** Intel/Altera soft-core

- **Usage:** FPGAs

- **Status:** Active in FPGA space

#### `openrisc/` - OpenRISC

- **Processors:** Open-source OR1K cores

- **Usage:** Academic, some embedded

- **Status:** Niche, open-source hardware

#### `xtensa/` - Tensilica Xtensa

- **Processors:** Cadence Xtensa (ESP32 uses this)

- **Usage:** IoT, WiFi chips (Espressif ESP32)

- **Status:** Active in IoT

#### `hexagon/` - Qualcomm Hexagon DSP

- **Processors:** Qualcomm Hexagon DSP

- **Usage:** Signal processing in Qualcomm SoCs

- **Status:** Active in mobile

#### `loongarch/` - LoongArch

- **Processors:** Loongson (Chinese MIPS derivative)

- **Usage:** Chinese domestic market

- **Status:** New architecture (merged 2021), active development

- **Note:** China’s effort for processor independence

#### Tier 3: Special Purpose

#### `um/` - User-Mode Linux

- **Not a Real Architecture:** Virtual architecture

- **Purpose:** Run Linux kernel as a userspace process

- **Use Cases:**
  - Kernel development and testing
  - Sandboxing
  - Education

- **Mechanism:** Maps kernel to userspace, syscalls to ptrace

- **Status:** Active, useful for development

### Common Architecture Structure

Each architecture directory typically contains these subdirectories:

#### Essential Subdirectories

#### `kernel/`

**Purpose:** Core architecture-specific kernel functionality
**Contents:**

- Process management (context switching, thread creation)

- System call entry/exit (`entry.S`, `syscall_64.c`)

- CPU initialization

- Interrupt and exception handling

- Signal handling (`signal.c`)

- Time management (timer setup, clocksource)

- SMP support (CPU hotplug, IPI)

- Ptrace support

- Module loading

- CPU feature detection

**Key Files:**

- `entry_*.S` - Low-level syscall/interrupt entry

- `process.c` - Process creation, context switch

- `setup.c` - Architecture initialization

- `irq.c` - Interrupt handling

- `smp.c` - SMP support

#### `mm/`

**Purpose:** Memory management
**Contents:**

- Page table setup and manipulation

- TLB management

- Memory initialization

- NUMA support

- Cache management

- Virtual memory setup

- Page fault handling

- ioremap implementation

**Key Functions:**

- `paging_init()` - Initialize paging

- `flush_tlb_*()` - TLB invalidation

- `ioremap()` - Map I/O memory

#### `boot/`

**Purpose:** Boot and decompression code
**Contents:**

- Bootloader handoff

- Kernel decompression (if compressed)

- Initial setup before entering `start_kernel()`

- Boot protocol implementation

- Device tree handling (ARM, PowerPC)

**Examples:**

- x86: BIOS/UEFI boot, bzImage decompression

- ARM: Device tree parsing, U-Boot handoff

- RISC-V: SBI (Supervisor Binary Interface) calls

#### `include/`

**Purpose:** Architecture-specific headers
**Subdirectories:**

- `include/asm/` - Assembly interfaces

- `include/uapi/asm/` - Userspace API headers

**Key Headers:**

- `asm/processor.h` - CPU and task_struct definitions

- `asm/ptrace.h` - Register definitions for debugging

- `asm/page.h` - Page size, address definitions

- `asm/pgtable.h` - Page table definitions

- `asm/atomic.h` - Atomic operations

- `asm/barrier.h` - Memory barriers

- `asm/bitops.h` - Bit manipulation

- `asm/spinlock.h` - Spinlock implementation

- `asm/io.h` - I/O memory access

- `asm/irq.h` - Interrupt definitions

#### `lib/`

**Purpose:** Architecture-optimized library functions
**Contents:**

- Optimized `memcpy()`, `memset()`, `copy_user()`

- Checksum functions

- String operations

- Atomic helpers

- Bitops

**Why:** Hand-optimized assembly for performance

#### `crypto/`

**Purpose:** Hardware-accelerated cryptography
**Examples:**

- x86: AES-NI, SHA extensions

- arm64: ARM crypto extensions

- s390: CPACF (crypto facility)

#### `kvm/`

**Purpose:** KVM (Kernel Virtual Machine) virtualization
**Contents:**

- Hypervisor support

- Virtual CPU (VCPU) management

- MMU virtualization (EPT/NPT)

- I/O virtualization

**Architectures:** x86, arm64, powerpc, s390, riscv, mips

#### `entry/`

**Purpose:** Kernel entry code (newer organization)
**Contents:**

- Syscall entry/exit

- Interrupt/exception entry

- Common entry infrastructure

**Note:** Some architectures moved to common kernel/entry/

#### `platform/`

**Purpose:** Platform-specific code (SoC support)
**Usage:** Mainly ARM, MIPS
**Examples:**

- `arch/arm/mach-*` - Machine-specific (legacy)

- `arch/arm/plat-*` - Platform-specific

- Device tree mostly replaced this

#### `configs/`

**Purpose:** Default kernel configurations
**Files:** `defconfig`, specific board configs
**Usage:** `make defconfig` for default config

#### `pci/`

**Purpose:** PCI bus support
**Contents:**

- PCI enumeration

- PCI configuration space access

- MSI/MSI-X interrupt setup

#### `net/`

**Purpose:** Network optimizations
**Contents:**

- BPF JIT compiler

- Checksum offload

#### `xen/`

**Purpose:** Xen hypervisor support
**Architectures:** x86, arm64
**Contents:**

- Paravirtualization

- Event channels

- Grant tables

#### `hyperv/`

**Purpose:** Microsoft Hyper-V support
**Architecture:** x86, arm64

### Build System Files

#### `Kconfig`

**Purpose:** Architecture-specific kernel configuration options
**Contents:**

- CPU features selection

- Platform support

- Memory model

- Virtualization options

#### `Makefile`

**Purpose:** Architecture-specific build rules
**Contents:**

- Compiler flags

- Linker scripts

- Subdirectory recursion

- Boot image creation

#### `Kbuild`

**Purpose:** Kbuild infrastructure
**Contents:** Generic includes, exported headers

### Architecture-Specific Subdirectories

#### x86-Specific

**`realmode/`** - Real mode code (16-bit)

- BIOS calls

- APM (Advanced Power Management)

- Trampoline for SMP boot

**`math-emu/`** - x87 FPU emulation

- For CPUs without FPU

**`ia32/`** - 32-bit compatibility on 64-bit

- 32-bit syscalls on x86_64

**`um/`** - User-mode Linux support

- x86 can host UML

**`virt/`** - Virtualization helpers

- VMX (Intel VT-x) support

- SVM (AMD-V) support

**`purgatory/`** - Kexec purgatory code

- Runs between old and new kernel

**`ras/`** - Reliability, Availability, Serviceability

- Machine check handling

**`coco/`** - Confidential Computing

- TDX (Intel Trust Domain Extensions)

- SEV (AMD Secure Encrypted Virtualization)

**`tools/`** - Architecture-specific tools

- `relocs` - Relocation tool for bzImage

**`video/`** - Early VGA/framebuffer

**`events/`** - Perf events

- Performance counter support

- PMU (Performance Monitoring Unit)

**`power/`** - Power management

- Hibernate support

- CPU idle states

#### ARM-Specific

**`mach-*/`** - Machine-specific code (legacy)

- Over 100 subdirectories for different SoCs

- Being replaced by device tree

**`plat-*/`** - Platform code

- Shared code across machine families

**`firmware/`** - Firmware interfaces

- EFI support

**`probes/`** - Kprobes for ARM

**`vfp/`** - Vector Floating Point

- FPU support

**`nwfpe/`** - NetWinder FP emulator

**`common/`** - Common ARM code

#### PowerPC-Specific

**`platforms/`** - Platform support

- `platforms/pseries/` - IBM pSeries

- `platforms/powernv/` - PowerNV (bare metal)

- `platforms/embedded/` - Embedded PowerPC

**`sysdev/`** - System devices

- Interrupt controllers

- PCI controllers

**`perf/`** - Performance monitoring

**`oprofile/`** - OProfile support

### Key Concepts

#### Hardware Abstraction Boundaries

`plain text ┌─────────────────────────────────────────┐ │ Generic Kernel Code                     │ │ (kernel/, mm/, fs/, net/, drivers/)    │ └─────────────────────────────────────────┘            ↕ (well-defined interfaces) ┌─────────────────────────────────────────┐ │ Architecture Code (arch/*)              │ │ - Memory management (TLB, page tables)  │ │ - Process management (context switch)   │ │ - Interrupt handling                     │ │ - Syscall entry/exit                     │ │ - CPU features and initialization        │ └─────────────────────────────────────────┘            ↕ ┌─────────────────────────────────────────┐ │ Hardware                                │ │ - CPU, MMU, Interrupt controllers       │ └─────────────────────────────────────────┘`

#### What Goes in arch/?

**YES - Belongs in arch/:**

- CPU-specific assembly code

- Page table format and manipulation

- Context switching

- Interrupt/exception vectors

- Boot protocol

- Atomic operations

- Memory barriers

- Cache management

- CPU feature detection

- Hardware-accelerated crypto

- Virtualization (KVM)

**NO - Belongs in drivers/:**

- Device drivers (even on-SoC devices)

- Interrupt controllers (drivers/irqchip/)

- Clocks (drivers/clk/)

- Pinctrl (drivers/pinctrl/)

- GPIO (drivers/gpio/)

**MAYBE - Depends:**

- PCI: arch/*/pci/ for arch-specific, drivers/pci/ for generic

- Platform code: Moving from arch/*/platform/ to device tree

#### Porting a New Architecture

**Minimum Requirements:**

1. Boot code to reach `start_kernel()`

1. Memory management (page tables, TLB)

1. Interrupt handling

1. Timer support

1. Process creation and context switching

1. Syscall entry/exit

1. Basic I/O

**Full Support Adds:**

1. SMP support

1. KVM virtualization

1. Perf events

1. Hardware crypto

1. Optimized library functions

1. Kprobes/tracing

1. CPU idle and frequency scaling

### Critical Interfaces (arch → generic)

#### Process Management

- `copy_thread()` - Set up new task

- `switch_to()` - Context switch

- `start_thread()` - Start new user process

#### Memory Management

- `paging_init()` - Initialize MMU

- `flush_tlb_*()` - TLB invalidation

- Page table macros: `pgd_*()`, `pud_*()`, `pmd_*()`, `pte_*()`

#### Interrupts

- `do_IRQ()` - IRQ handler entry

- `irq_enter()` / `irq_exit()` - IRQ context tracking

#### System Calls

- `syscall_*` - Syscall entry points

- `SYSCALL_DEFINE*` - Syscall wrappers

#### Time

- `read_persistent_clock()` - Read RTC

- `calibrate_delay()` - Bogomips calculation

#### Synchronization

- `atomic_*()` - Atomic operations

- `smp_mb()`, `smp_rmb()`, `smp_wmb()` - Memory barriers

- `arch_spin_lock()` / `arch_spin_unlock()` - Spinlocks

### Boot Process (Architecture-Specific)

#### Example: x86 Boot Flow

`plain text BIOS/UEFI     ↓ Bootloader (GRUB, systemd-boot)     ↓ [arch/x86/boot/header.S] - Real mode entry     ↓ [arch/x86/boot/main.c] - Setup code     ↓ [arch/x86/boot/compressed/head_64.S] - Decompress kernel     ↓ [arch/x86/kernel/head_64.S] - Enable paging, setup GDT     ↓ [arch/x86/kernel/head64.c] - Early C code     ↓ [init/main.c] start_kernel() - Generic kernel init`

#### Example: ARM64 Boot Flow

`plain text Bootloader (U-Boot, UEFI)     ↓ [arch/arm64/kernel/head.S] - Initial setup     ↓ Parse device tree     ↓ Enable MMU     ↓ [arch/arm64/kernel/setup.c] - Architecture setup     ↓ [init/main.c] start_kernel()`

### Performance Considerations

#### Architecture Optimizations

**x86:**

- Fast string operations (ERMS)

- AES-NI for crypto

- AVX-512 for SIMD

- Huge pages (2MB, 1GB)

- PCID (Process Context Identifiers) - avoid TLB flush

**ARM64:**

- NEON for SIMD

- LSE (Large System Extensions) for better atomics

- Tagged pointers (MTE)

- SVE for vector processing

**PowerPC:**

- AltiVec/VSX for SIMD

- Huge pages

- Hardware transactional memory (HTM)

**RISC-V:**

- Vector extension (RVV)

- Bit manipulation extension

### Debugging Architecture Code

#### Tools

**Early Boot:**

- `early_printk()` - Print before console ready

- Serial output

- JTAG debuggers

**Runtime:**

- `arch/*/kernel/process.c:show_regs()` - Dump registers

- Stack unwinding (arch-specific)

- Hardware breakpoints

**Crashes:**

- `oops` reports include arch-specific register dump

- `crash` utility understands arch-specific formats

### Historical Notes

#### Architecture Evolution

**1990s:**

- x86 (i386) dominant

- Alpha for high-end

- SPARC, MIPS for workstations

- ARM emerging in embedded

**2000s:**

- x86-64 replaces 32-bit

- PowerPC in Apple, IBM

- ARM explodes in mobile

- Itanium fails

**2010s:**

- ARM64 for servers and mobile

- x86 remains dominant in data center

- RISC-V emerges

**2020s:**

- ARM64 growth (Apple M-series, AWS Graviton)

- RISC-V adoption accelerating

- LoongArch for Chinese independence

- Many legacy architectures in maintenance mode

#### Removed Architectures

Linux has removed support for several dead architectures:

- **Blackfin** - Removed 2018

- **Cris** - Removed 2018

- **FRV** - Removed 2017

- **Metag** - Removed 2018

- **Tile** - Removed 2018

- **Unicore32** - Removed 2020

- **Itanium (ia64)** - Removed 2023

### Relationship with Other Directories

#### arch/ Provides To:

- **kernel/** - Low-level primitives

- **mm/** - Architecture MMU specifics

- **drivers/** - I/O operations, DMA setup

- **fs/** - Executable format (ELF parsing)

#### arch/ Depends On:

- **include/linux/** - Generic kernel headers

- **lib/** - Generic library functions

- **init/** - Startup code calls arch setup

### Development Practices

#### Adding Architecture Support

1. **Minimum Viable:**
  - Boot to `start_kernel()`
  - Basic MM, interrupts, timer
  - Syscall infrastructure

1. **Gradual Enhancement:**
  - SMP support
  - Device tree / ACPI
  - KVM virtualization
  - Crypto acceleration
  - Perf events

1. **Mainline Requirements:**
  - Active maintainer
  - CI/testing
  - User base
  - Open toolchain

#### Code Quality

- **Assembly:** Must be well-commented

- **Portability:** Use generic code where possible

- **Testing:** Boot tested, regression testing

- **Documentation:** arch-specific docs in `Documentation/*/`

### Configuration Examples

#### Build for x86-64

```bash
make x86_64_defconfig
make menuconfig  # Optional customization
make -j$(nproc)
```

#### Cross-Compile for ARM64

```bash
make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- defconfig
make ARCH=arm64 CROSS_COMPILE=aarch64-linux-gnu- -j$(nproc)
```

#### List Available Architectures

```bash
ls arch/
```

### Summary Statistics

- **Total Architectures:** 21

- **Active Development:** 6-7 (x86, arm64, riscv, powerpc, s390, arm, loongarch)

- **Maintenance Mode:** ~10 (legacy architectures)

- **Special Purpose:** 1 (um - User-Mode Linux)

- **Dead/Removed:** Many (ia64, tile, blackfin, etc.)

#### Lines of Code (Approximate)

- **x86:** ~250,000 lines (largest)

- **arm:** ~150,000 lines (many SoCs)

- **arm64:** ~80,000 lines

- **powerpc:** ~150,000 lines

- **riscv:** ~30,000 lines (newest, simplest)

### Future Trends

#### Growing

- **RISC-V:** Open ISA, academic and commercial adoption

- **ARM64:** Server and desktop expansion

- **LoongArch:** Chinese domestic market

#### Stable

- **x86-64:** Continues to dominate servers/desktops

- **s390:** Stable niche in mainframes

#### Declining

- **ARM 32-bit:** Being replaced by ARM64

- **MIPS:** Lost to RISC-V

- **PowerPC embedded:** Lost to ARM

- **SPARC:** Oracle ended development

- **Legacy architectures:** Maintenance only

### Further Reading

#### Documentation

- `Documentation/arch/` - Per-architecture docs

- `Documentation/process/adding-syscalls.rst` - Syscall guidelines

- `Documentation/core-api/` - Arch interface requirements

#### Key Files to Study

- `arch/x86/kernel/process_64.c` - Process management

- `arch/x86/mm/fault.c` - Page fault handling

- `arch/arm64/kernel/entry.S` - Exception handling

- `arch/*/include/asm/` - Architecture interfaces

#### Books

- “Understanding the Linux Kernel” - x86 focused

- “Linux Kernel Development” - Generic with arch notes

- Architecture manuals (Intel SDM, ARM ARM, RISC-V Spec)

### Conclusion

The `arch/` directory is where **hardware meets software**. It isolates the architecture-specific complexity, allowing the rest of the kernel to be portable. Each architecture implements a well-defined interface that the generic kernel relies upon.

While x86 and ARM64 dominate today, the architecture landscape continues to evolve. RISC-V represents the future of open hardware, while legacy architectures slowly fade away. Understanding `arch/` is essential for:

- **Kernel developers:** Porting to new hardware

- **System programmers:** Understanding low-level behavior

- **Performance engineers:** Leveraging architecture-specific features

- **Security researchers:** Understanding attack surfaces

The beauty of Linux is that despite supporting 21+ architectures, the core kernel code remains largely architecture-independent - a testament to good abstraction and interface design.

### バイトオーダー(silver-lake/tech/`[processor.md:720](http://processor.md:720/)`-755 から移行)
### biteOrder
- Byte order(endianness)
the sequence in which bytes are arranged(to form larger values in computer memory or when transmitting data)
- Big-endian
The most significant byte is stored first (at the lowest memory address) with decreasing significance in subsequent bytes. This is often called "network byte order" as it's commonly used in network protocols.
- Big-endian is often considered more intuitive for humans to read, as it aligns with how we typically write numbers.
- Network protocols often specify a standard byte order (usually big-endian) to ensure consistency across different systems.
- Little-endia
The least significant byte is stored first (at the lowest memory address) with increasing significance in subsequent bytes. This is the dominant ordering for many processor architectures, including x86 and most ARM implementations.
Key points about byte order:
- Little-endian can be more efficient for some low-level operations in computing
- It's important for data interchange between different systems, especially in networking and file formats.
- bi-endian
Some architectures, like ARM and PowerPC, support both orders and are called "bi-endian."
- When working with multi-byte data across different systems, it's crucial to account for potential byte order differences to ensure correct interpretation of data
- Programming languages and APIs often provide functions to convert between host byte order and network byte order (to handle these differences transparently).
Understanding byte order is essential for
- low-level programming
- network protocol implementation
- working with binary file formats

## linux-kernel/block/

ブロックデバイスI/Oレイヤーの実装。個々のデバイスドライバ（`drivers/`側）とファイルシステム（`fs/`側）の間に位置し、I/Oスケジューリング・バイオ（bio）管理・マルチキューI/O等を担当する。

**兄弟との棲み分け**: `block/`はデバイスに依存しないI/O抽象化層。`drivers/block/`は特定のブロックデバイスドライバ（virtio-blk等）。`fs/`はブロック層の上に乗るファイルシステム。3者で「デバイス」→「I/O抽象化」→「ファイル抽象化」の階層を形成する。

| ディレクトリ | 役割 |
| --- | --- |
| `partitions/` | ディスクパーティションテーブルパーサ群（MBR・GPT・BSD disklabel・Macintosh等多数の形式に対応）。 |

#### パーティションは物理的か論理的か

パーティションは**論理的（ソフトウェア的）な区切り**であり、物理的に何かが分割されるわけではない。

- ディスク（HDD/SSD）の先頭付近に**パーティションテーブル**（MBR や GPT）という小さなメタデータ領域があり、そこに「LBA 2048〜1050623 は第1パーティション、それ以降は第2パーティション…」といった**開始セクタ・終了セクタの一覧**が記録されているだけ。物理的なプラッタや NAND セルが仕切られるわけではない。

- `fdisk` / `parted` でパーティションを切る作業は、この**テーブルに境界情報を書き込むだけ**で、データ本体は1バイトも動かない。

- カーネルは起動時にこのテーブルを `block/partitions/` のパーサ群で読み取り、物理ディスク全体のデバイス（`/dev/sda`）に対して**論理的な子デバイス**（`/dev/sda1`, `/dev/sda2` …）を生成する。`sda` の `a` がディスク、末尾の数字がパーティションを表す。

- 対比すると、**物理的**な単位はセクタ（512B、または Advanced Format の 4KiB 物理セクタ）やディスクそのもの。**論理的**な単位がパーティション・ボリューム・ファイルシステムである。

#### なぜパーティションが必要なのか

技術的には「1ディスク=1パーティション」でも動作するが、以下の理由で領域を分ける。

1. **役割・OSの分離** — `/boot`（EFI System Partition）・`/`(root)・`swap`・`/home` の分離や、デュアルブート時の OS ごとの領域分け。ESP は UEFI が必ず読める FAT32 である必要があり、root の ext4/btrfs とは別パーティションにせざるを得ない。

1. **複数ファイルシステムの共存** — 1パーティション上には原則1つのファイルシステムしか作れないため、ext4・FAT32・swap を同居させるには領域＝パーティションを分ける。

1. **障害・容量の隔離** — `/home` が溢れても root は無事、といった容量枯渇の閉じ込め。FS 破損の波及も抑えられる。

1. **swap 領域の確保** — スワップ専用パーティションはファイルシステムを持たず、カーネルがページ退避に直接使う特殊領域。

1. **セキュリティ／マウントオプションの分離** — パーティション単位で `noexec`・`nosuid`・`nodev`・`ro` 等を付与できる（例: `/tmp` を `noexec`）。

#### 論理区切りの階層

「論理的な区切り」は階層化されており、下に行くほど柔軟になる。

```
物理ディスク (/dev/sda)                       ← 物理
  └ パーティション (/dev/sda1)                ← パーティションテーブルによる論理区切り（固定的・連続領域）
      └ LVM / dm / RAID (/dev/mapper/...)      ← より柔軟な論理ボリューム（リサイズ・複数ディスク跨ぎ可）
          └ ファイルシステム (ext4 / xfs / btrfs)  ← ファイル抽象
```

パーティションは「ディスク先頭のテーブルで境界を固定する素朴で連続的な論理区切り」。**LVM**（`drivers/md/` の device-mapper 系）は同じ論理区切りでも後からのサイズ変更や複数ディスク跨ぎが可能な高度なレイヤー。近年は「1つの大きなパーティション＋LVM や btrfs サブボリュームで論理分割する」スタイルも一般的。

#### ディスク操作の基本コマンド

上記の階層（物理ディスク → パーティション → ファイルシステム）を実際に扱うときの、最小限の4コマンドの流れ。

```
fdisk /dev/sda
    ↓ 区画を定義する（設計図）

mount /dev/sda1 /mnt/...
    ↓ 区画をツリーに接続する（入口を開ける）

df -h .
    ↓ 今いる場所の使用状況を確認する（現在地の把握）

dd if=/dev/sda of=backup.img
    ↓ 設計図ごと丸ごと複製する（完全バックアップ）
```

| コマンド | 役割 | カーネル側の対応 |
| --- | --- | --- |
| `fdisk /dev/sda` | **区画を定義する（設計図）**。ディスク先頭のパーティションテーブルに境界情報を書き込み、`/dev/sda1` 等の論理区切りを定義する。データ本体は動かさない。 | `block/partitions/` のパーサ群がこのテーブルを読み取り、子デバイスを生成する。 |
| `mount /dev/sda1 /mnt/...` | **区画をツリーに接続する（入口を開ける）**。パーティション上のファイルシステムを、ディレクトリツリーの任意の位置（マウントポイント）に接続し、ファイルとしてアクセス可能にする。 | `fs/` のVFS層がファイルシステムドライバを呼び出し、名前空間にマウントする。 |
| `df -h .` | **今いる場所の使用状況を確認する（現在地の把握）**。カレントディレクトリ（`.`）が属するファイルシステムの総容量・使用量・空き容量を人間可読（`-h`）で表示する。 | `fs/` の `statfs(2)` 系システムコールでマウント済みファイルシステムの統計を取得する。 |
| `dd if=/dev/sda of=backup.img` | **設計図ごと丸ごと複製する（完全バックアップ）**。`/dev/sda` をパーティションテーブルを含めてセクタ単位でそのまま読み出し、イメージファイルに書き出す。パーティション構成ごとの完全バックアップ。 | `block/` のブロックI/O層を介してデバイス全体を生の連続バイト列として読み出す。 |

- `fdisk`（設計図）と `dd`（複製）はどちらも**ディスク全体（****`/dev/sda`****）**を対象とし、パーティションテーブルそのものを扱う。

- `mount`（接続）と `df`（確認）は**パーティション上のファイルシステム**を対象とし、ツリーに接続された後の論理的な使用状況を扱う。

### 補助記憶装置(silver-lake/tech/`[memory.md:575](http://memory.md:575/)`-946 から移行)
### storage memory
**Fixed disc device**
- Hard disc
ハードディスクは、高速回転しているディスクに磁気ヘッドを使って情報を読み書きする。
  - 構造
    - 特徴
      大容量で安価、比較的高速。ほぼ全てのパソコンに搭載されている。
    - フォーマットと領域、データサイズ
      - フォーマット（初期化）
        この作業でプラッタの上にデータを記録するために領域が分割される。
      - HDDの領域
        最小単位をセクタ、セクタを一周分繋げたものをトラックと呼ぶ。
        中心からの距離が等しい複数のトラックを縦にまとめてシリンダという。
      - ハードディスクのデータサイズ
        Data size = Number of cylinders × Number of tracks per cylinder × number of sectors per track × number of bytes per sector
      - OSとクラスタ
        OSにとっては、１セクタは小さすぎる。
        そこで、いくつかのセクタを「クラスタ」
        という最小単位にして扱う。
    - 構成要素
      - ディスク（プラッタ）
        容量に応じて1枚以上入っている。
        金属やガラスでできてる硬い円盤。表面に磁性体が塗布もしくは蒸着されている。磁化することで、情報を記録する。
      - アクセスアーム
        先端に磁気ヘッドが付いている。
        磁気ヘッドをディスク上の目的地まで運ぶ。
      - 磁気ヘッド
        アクセスアームの先端に付いている微小な電磁コイル。ディスク表面の磁性体をじかさせたり、読み取ったりする。
  - 読み書き手順
    1. 目的位置の同心炎上へと磁気ヘッドを運ぶ。
    1. プラッタはぐるぐる回っている。
---
    1. Seek: アクセスアームが目的位置までくること。アクセスアームを動かして、磁気ヘッドを目的のデータが書かれているトラック位置運び、磁気ヘッドの真下にくる。トラックが決定。
      1. これには1秒もかからないと仮定。アームの振れ幅が小さいからね。
    1. Search（目的位置）まで。トラックは決まったが、そこからディスクが回転してきて読み書きしたいセクタまで回ってくる時間。セクタが決定（完了）。
    1. Data transferation: トラックが決まって、セクタが決まったら、そこで読み書きする。読み書きは、磁気ヘッドがプラッタの磁性体を通過するだけで読み書きができる。プラッタの磁性体を磁気ヘッドで磁化させることでデータの読み書きを行う。
      1. １トラックのデータを転送するのに必要な時間：ディスクがぐるりと一回転する時間と同じ。
    - Access time (the time it takes to access data)
      - スペック例
| **項目** | **値** |
| --- | --- |
| 回転速度 | 5,000回転/分 |
| 平均シーク時間 | 20ミリ秒 |
| 1トラックあたりの記憶容量 | 15,000バイト |
      HDDのスペックと読み書きするデータのサイズが与えられたらアクセス時間が決まる。
      ちなみにそれを色んな確率を考慮すると、理論的には1/2週分の時間
      1. 最短0秒：磁気ヘッドのすぐ下にセクタがあった場合
      1. 最長1周分：ちょうど通り過ぎてしまった場合
      - seek time
        平均値を用いる
      - search time
        平均値を用いる
      - data transfer time
        １トラック読み書きするのに1周分
  - Defragmentation
    - Fragmentation
      As reading, writing, and deleting operations are repeated, free space on the platter becomes increasingly scattered (fragmentation), leading to decreased speed.
    Defragmentation is the process of reorganizing fragmented data into one place.⁠
  - RAID
    複数のHDDを組み合わせることで、速度や信頼性を向上させる。
    ディスクアレイ（一つの仮想的なHDDにして運用する技術）
    7種類に分かれていて、求める速度と信頼性に応じて各種類を組み合わせて使える。
    一般的に使われているのは、RAID0(高速化)RAID1(信頼性)RAID5(信頼性)
|  | RAID0 | RAID1 | RAID2 | RAID3 | RAID4 | RAID5 | RAID6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **ストライピング（データを複数のハードディスクに分散して書き込むこと）** | する | しない | する | する | する | する | する |
| **ミラーリング（全く同じ情報を二つのハードディスクに記録する）** | しない | する | しない | しない | しない | しない | しない |
| **ストライピングの単位** | ブロック | - | ビット | ブロック | ブロック | ブロック | ブロック |
| **データ訂正符号** | - | - | ハミング | パリティ | パリティ | パリティ | パリティ |
| **冗長ディスクの構成** | - | - | 固定 | 固定 | 固定 | 分散 | 分散 |
    RAIDはその代表的な実装手段の一つ
    ストライピング、その単位
    ミラーリング
    データ訂正符号
    冗長ディスクの構成
    - RAID 0 (Striping)
      Improves performance by spreading data across multiple disks, but offers no redundancy.
      複数のディスクに分散させて書く。高速だが信頼性が低い（一個のディスクが壊れたらデータが壊れる）。
    - RAID 1 (Mirroring)
      2台以上のディスクに対し常に同じデータを書き込む。使える容量は半分だが、信頼性は高い
      Provides data redundancy by duplicating data across two or more disks.
    ↓
    - RAID 10 (1+0)
      細かいことはよくわからんけど、とにかくRAID0とRAID1を組み合わせている。
      Combines mirroring and striping for both redundancy and performance improvement.
---
    - RAID 2 (実用的ではない)
      分散させて書き込む元データと別に、メモリなどで使用される誤り訂正符号（ECC: Error Correction Code）を冗長コードとして専用のディスクに書き込む。ディスクの利用効率が低く、代表的なECCであるハミング符号の計算も複雑で時間がかかる。
      - 冗長コードとは？
        冗長コード（Redundant Code）とは、データに余分な情報を付加することで、データ伝送や記憶媒体でのデータ保持中に発生するエラーを検出・訂正するためのコードです。これにより、元のデータが壊れてしまっても、冗長コードを利用して元の正しいデータを復元することが可能です。
      - ECC（Error Correction Code）とは？
        ECCはError Correction Codeの略で、データに発生したエラーを検出し、自動的に修正するために使用される技術です。一般的に、メモリやストレージデバイスで使用され、データの信頼性を高めます。代表的なECCの一つがハミング符号で、これはデータのビットに冗長なビットを追加して、エラーが発生した際にどのビットが誤っているかを特定し、訂正するための方法です。
      - 冗長コードを専用のディスクに書き込む理由
        1. **データ保護と復元性の強化**: 元のデータと冗長コードを別のディスクに保存することで、万が一、元のデータが保存されているディスクに障害が発生しても、冗長コードを使用してデータを復元することができます。
        1. **エラー分離**: 冗長コードを別のディスクに保存することで、元データと冗長コードの両方が同時に破損するリスクを減らします。これにより、データの整合性をより確実に保つことができます。
        1. **効率性の向上**: 専用ディスクを使うことで、冗長コードの計算やアクセスを効率化し、データアクセス速度を最適化することが可能です。
        冗長コードを専用のディスクに保存することにはデータの信頼性と保護を向上させるという重要な利点がありますが、その反面、ディスクの利用効率が低くなるというデメリットもあります。
      - ハミング符号とは？
        ハミング符号（Hamming Code）は、1950年にリチャード・ハミングによって発明された、誤り検出および訂正を行うための符号化技術です。データに冗長ビット（パリティビット）を追加することで、1ビットのエラーを自動的に検出し、訂正することができます。また、2ビットのエラーも検出可能です（ただし、訂正はできません）。
      - ハミング符号の仕組み
        ハミング符号では、データビットに加えて、いくつかのパリティビット（冗長ビット）が追加されます。これらのパリティビットは、特定のデータビットの集合に対して偶数パリティ（または奇数パリティ）を計算するために使われます。データが保存または伝送されると、受信側で同じパリティチェックが行われ、もしエラーが検出された場合、エラービットの位置が特定され、修正されます。
      - ハミング符号の基本的な構成:
        - **データビット (kビット)**: 元のデータを構成するビット。
        - **パリティビット (rビット)**: エラーチェックのために追加されるビット。通常、2^r >= k + r + 1 の条件を満たすように r の値が決定されます。
        例えば、4ビットのデータ（k=4）に対して、3つのパリティビット（r=3）を追加する場合、合計7ビットのハミング符号が得られます。
        - 例：7ビットのハミング符号
          元データ: `1011`（4ビット）
          このデータに対して、パリティビットを配置します:
          位置: `P1 P2 D1 P3 D2 D3 D4`
          符号: `P1 P2 1 P3 0 1 1`
          ここで、P1, P2, P3はパリティビットで、D1, D2, D3, D4はデータビットです。パリティビットはそれぞれの場所に応じて特定のデータビットをカバーし、値が設定されます。
      - ハミング符号の利点
        - **1ビットエラーの訂正**: ハミング符号は1ビットのエラーを検出し、修正することができます。
        - **2ビットエラーの検出**: 2ビットのエラーは検出可能ですが、訂正はできません。
      - ハミング符号の制約
        - **計算の複雑さ**: パリティビットの計算やエラーチェックには少し複雑な手順が必要です。
        - **冗長性**: パリティビットを追加することで、データサイズが大きくなります。
        ハミング符号は、データ通信やメモリシステムにおいて、データの信頼性を向上させるためによく使われます。
    ↓
    - RAID3, 4 (実用的ではない)
      3台以上のディスクを使う。
      - 2台でストラピングをする。
      - もう1台でパリティ（誤り訂正符号）を記録する
      RAID3とRAID4の違いは、書き込み単位の違い。
      RAID3: ビット単位
      RAID4: ブロック単位
    ↓
    - RAID 5
      3台以上のディスクを使って、データと同時にパリティも分散させて書き込む。
      全てのディスクにストライピングもパリティ情報も保存する。そのため、信頼性が非常に高い（いずれか一台が故障しても、他のディスクにあるパリティ情報を使ってデータを復元できる。）
      Offers a balance of performance and redundancy by striping data and parity information across at least three disks.
    ↓
    - RAID 6
      RAID5を拡張して信頼性を高めたもの。
      パリティを2種類にし、それらを分散させて書き込む
      Similar to RAID 5 but with additional parity for improved fault tolerance.
- SSD(Solid State Drive)
  HDDの代替として近年注目度を増している。
  フラッシュメモリを記憶媒体として内蔵する。
  - 高速な読み書き
    機械的な駆動部分がないため、省電力・衝撃に強い。シークやサーチといった待ち時間もない
  - 完全な置き換えには至っていない
    ただ、書き込み回数に上限がある。また、HDDより高い
**Removable media**
Backup purposes and software distribution media
- フロッピーディスク
  記憶容量が1MB程度。
  ペラペラで耐久性も今ひとつ。
  世間で扱われるデータが大きくなるにつれて廃れていった。
↓
- 光磁気ディスクMagneto Optical Disk
  ほとんど見られなくなった。
  レーザ光線と磁気によってデータの読み書きを行う。
  フロッピーディスクの後継として一時は広く使われる。
  光ディスクの大容量低価格化の波に押され、見られなくなる。
  書く時：レーザ光線で記録面を熱してから、磁気を使って記録する。
  読む時：レーザ光線を使って読み取る。
↓
- 光ディスク
  セクタが螺旋状に並んでいる。ハードディスクとは異なる。
  レーザ光線でデータの読み書きを行う。
  **CD(Compact Disc)**
  - 音楽用のCDと同じディスクを、コンピュータの記憶媒体として利用したもの。
    - 直径12cm
    - 記憶容量650MB or 700MB
    - 安価で大容量
  - 再生産専用型
    - CD-ROM
      - CDビットいう微小な凹みが無数にあり、ここに製造段階でデータを記録。レーザ光線を照射すると、凹みのあるなしによって反射率が異なり、その作用でデータを読み込む。
  - 追記型
    - CD-R
      - 一度だけ書き込める。ディスクの記録層に有機色素が塗られており、これをレーザ光線で焦がしてビットを作ることで、データを記録する。
  - 書き換え可能型
    - CD-RW:
      - ディスクの記録層に相変化金属という材料を用い、これをレーザ光線の照射で結晶化・非結晶化させ、その違いによってデータを記録する。
  **DVD(Diigital Versatile Disc)**
  - 映像用のDVDと同じディスクを、コンピュータの記憶媒体として利用したもの。
    - 基本的な特徴はCDと同じ光ディスク。
    - 直径12cm
    - 記憶容量
|  | 片面 | 両面 |
| --- | --- | --- |
| １層 | 4.7GB | 9.4GB |
| ２層 | 8.5GB | 17GB |
  CDよりも波長の短い赤いレーザで記録するため、ビットの高密度化で可能
  - 再生専用型: 読むだけ
    - DVD-ROM
  - 追記型: 一回だけ記録できる
    - DVD-R
  - 書き換え可能型: 書き直しができる
    - DVD-RW:
    - DVD-RAM:
- 磁気テープ
  磁性体が塗布されたテープ状のフィルムに、磁気を使って読み書きを行うカセット型の記憶媒体が磁気テープ装置。
  アクセス速度は遅いが、容量が大きくて安価なので、バックアップ用途に使う。
  - ストリーマ
    ブロックごとにスタート・ストップせず、連続してデータの読み書きを行うもの。
  - Dat(Digital Audio Tape)
- メモリカード `PROM`
  `PROM`の一種を、補助記憶媒体に転用したもの。コンパクトかつ低価格。
  デジタルカメラ・携帯電話・データの持ち歩きに利用。
  - メモリカード
    SDカード
    メモリースティック
  - USBメモリ
    簡単便利
lsblk idblk
sudo dd if=alpine-auto.iso of=/dev/sdX bs=4M status=progress && sync

## linux-kernel/crypto/

カーネル暗号APIフレームワークと暗号アルゴリズムの実装。AES・SHA・RSA等の暗号プリミティブをソフトウェアおよびハードウェアアクセラレーションで提供する。

**兄弟との棲み分け**: `crypto/`は暗号プリミティブの実装（何を計算するか）。`security/`は暗号を利用したアクセス制御ポリシー（誰が何をできるか）。`drivers/crypto/`はハードウェア暗号アクセラレータのドライバ。`crypto/`はそれらの上位APIを定義する。

**サブディレクトリのMECE性**: 暗号の「鍵の種別（対称/非対称）」「処理方式（同期/非同期）」「プロトコル（Kerberos）」で排他的に分類。

| ディレクトリ | 役割 |
| --- | --- |
| `asymmetric_keys/` | 非対称暗号（RSA・EC等）の鍵管理フレームワーク。X.509証明書のパースと鍵オブジェクト管理を実装。 |
| `async_tx/` | 非同期暗号変換フレームワーク。DMAエンジンを活用した非同期XOR・暗号化処理（RAIDやdm-crypt等で使用）。 |
| `krb5/` | Kerberos 5認証プロトコルで使用する暗号プリミティブの実装（SUNRPC/NFS認証基盤）。 |

## linux-kernel/drivers/

Linuxカーネルのデバイスドライバ全体を収録する最大のディレクトリ。`sound/`に含まれるオーディオ関連以外の、すべてのハードウェアペリフェラルドライバをデバイスカテゴリ別に整理する。

**兄弟との棲み分け**: `arch/`はCPU固有コード。`drivers/`はそれ以外のすべてのハードウェアインターフェース。`sound/`はALSAスタック全体（コア＋ドライバ）を担当するため`drivers/`から分離。

**サブディレクトリのMECE性**: 「デバイスの機能カテゴリ」を軸に分類。バス系（pci/・i2c/・usb/等）、機能系（gpio/・hwmon/・rtc/等）、デバイス種別系（net/・scsi/・gpu/等）が相互に排他的な領域を担当する。

| ディレクトリ | 役割 |
| --- | --- |
| `accel/` | AI/ML向け演算アクセラレータ（NPU・AI専用チップ等）の汎用フレームワーク。 |
| `accessibility/` | 視覚障害者向けアクセシビリティデバイス（点字ディスプレイ等）のドライバ。 |
| `acpi/` | ACPI（Advanced Configuration and Power Interface）サブシステム。電源管理・ハードウェア設定・ホットプラグ等を実装。 |
| `amba/` | ARM AMBA（Advanced Microcontroller Bus Architecture）バスドライバ。ARM SoCのオンチップバス接続デバイス向け。 |
| `android/` | Androidカーネル固有ドライバ（Binder IPC・Android共有メモリ等）。 |
| `ata/` | ATA/SATA/PATAディスクインターフェースドライバ（libataフレームワーク）。 |
| `atm/` | ATM（Asynchronous Transfer Mode）ネットワークアダプタドライバ。 |
| `auxdisplay/` | 補助ディスプレイ（キャラクタLCD・HD44780互換等）ドライバ。 |
| `base/` | デバイスモデルコア（デバイス/バス/ドライバの登録・プローブ）、sysfs連携、ファームウェアローダ等のカーネルデバイスインフラ。 |
| `bcma/` | Broadcom BCMA（Bus）バスドライバ。Broadcom WiFiチップセット向け。 |
| `block/` | ブロックデバイスドライバ（loop・NBD・RAM disk・virtio-blk等）。`block/`（ルートの方）のI/O抽象化層とは別物。 |
| `bluetooth/` | Bluetoothプロトコルスタックのドライバ（HCIドライバ・各種Bluetoothアダプタ対応）。 |
| `bus/` | 汎用バスドライバ（SIMPLE-BUS・SUNXI RSB等の各種バスフレームワーク）。 |
| `cache/` | キャッシュコントローラドライバ（L2/L3キャッシュ管理）。 |
| `cdrom/` | CD-ROMドライブの共通インターフェース層。 |
| `cdx/` | CDX（AMD Composable DMA交換）バスドライバ。 |
| `char/` | キャラクタデバイスドライバ群（ランダムデバイス・TPM・IPMI・各種特殊デバイス等）。 |
| `clk/` | クロックフレームワーク（CCF: Common Clock Framework）。SoC上のクロック・PLL管理。 |
| `clocksource/` | クロックソースドライバ（タイムカウンタ・タイマーデバイス）。カーネルのシステムクロック基盤。 |
| `comedi/` | COMEDI（Control and Measurement Device Interface）データ収集ドライバ（計測機器・DAQ）。 |
| `connector/` | カーネル↔︎ユーザー空間の非同期イベント通知（Netlink利用）フレームワーク。 |
| `counter/` | カウンタデバイス（エンコーダ・タイマーカウンタ等）の汎用フレームワーク。 |
| `cpufreq/` | CPU周波数スケーリング（DVFSドライバ）。intel_pstate・acpi-cpufreq等を収録。 |
| `cpuidle/` | CPUアイドル状態管理ドライバ（C-state選択フレームワーク）。 |
| `crypto/` | ハードウェア暗号アクセラレータドライバ（QATチップ・ARM CE・Intel QuickAssist等）。 |
| `cxl/` | CXL（Compute Express Link）バスドライバ。PCIe上の高帯域メモリ・アクセラレータ接続。 |
| `dax/` | DAX（Direct Access）フレームワーク。PMEM・NVDIMMへのページキャッシュ経由なし直接アクセス。 |
| `dca/` | DCA（Direct Cache Access）ドライバ。IntelネットワークカードによるCPUキャッシュへの直接データ挿入。 |
| `devfreq/` | デバイス周波数スケーリング（CPUFreqのデバイス版）。GPU・メモリコントローラ等の動的周波数制御。 |
| `dibs/` | DIBS（新規追加バスサブシステム）関連ドライバ。 |
| `dio/` | DIO（Digital I/O）ドライバ。Hewlett-Packard DIO/98バス向け。 |
| `dma/` | DMAエンジンフレームワーク（dmaengine）。メモリコピー・暗号化・圧縮等の非同期DMAトランザクション管理。 |
| `dma-buf/` | DMA-BUF（共有バッファフレームワーク）。GPU・カメラ・コーデック間のゼロコピーバッファ共有。 |
| `dpll/` | DPLL（Digital Phase-Locked Loop）デバイス管理フレームワーク。ネットワーク機器の精密クロック同期。 |
| `edac/` | EDAC（Error Detection And Correction）フレームワーク。メモリECCエラー・CPU内部エラーの検出・報告。 |
| `eisa/` | EISA（Extended ISA）バスドライバ。レガシーPCバス規格。 |
| `extcon/` | Extcon（External Connector）フレームワーク。USBケーブル・ヘッドホン接続等の外部コネクタ状態管理。 |
| `firewire/` | IEEE 1394（FireWire）バスドライバスタック。 |
| `firmware/` | ファームウェアインターフェースドライバ（EFI・DMI・PSCI等）。ハードウェアファームウェアとの通信。 |
| `fpga/` | FPGAマネージャーフレームワーク。FPGAビットストリームのロードと部分再構成を管理。 |
| `fsi/` | FSI（Field Service Interface）バスドライバ。IBMサーバー向けボード管理バス。 |
| `fwctl/` | fwctlフレームワーク。ファームウェアとユーザー空間の間の汎用制御インターフェース。 |
| `gnss/` | GNSS（GPS/GLONASS等全地球航法衛星システム）レシーバードライバ。 |
| `gpio/` | GPIO（General Purpose I/O）ピン制御フレームワーク。SoC・IOエクスパンダのGPIOドライバ群。 |
| `gpib/` | GPIB（General Purpose Interface Bus / IEEE-488）ドライバ。計測機器バス。 |
| `gpu/` | GPU・ディスプレイドライバフレームワーク（DRM/KMS）。Intel・AMD・NVIDIA・ARM Mali等のドライバを収録。 |
| `greybus/` | Greybus（Project Ara向けモジュール接続プロトコル）ドライバ。 |
| `hid/` | HID（Human Interface Device）フレームワーク。USB/Bluetooth接続のキーボード・マウス・ゲームパッド等。 |
| `hsi/` | HSI（High Speed Synchronous Interface）バスドライバ。スマートフォンのアプリケーションプロセッサ↔︎モデム通信。 |
| `hte/` | HTE（Hardware Timestamping Engine）フレームワーク。イベントの高精度ハードウェアタイムスタンプ取得。 |
| `hv/` | Hyper-V（Microsoft）ゲストドライバ。仮想マシン統合サービスコンポーネント。 |
| `hwmon/` | ハードウェアモニタリングドライバ。温度センサー・ファンコントローラ・電圧モニター等。 |
| `hwspinlock/` | ハードウェアスピンロックフレームワーク。マルチプロセッサSoCでのプロセッサ間排他制御。 |
| `hwtracing/` | ハードウェアトレースドライバ（Intel PT・CoreSight・STM等）。CPUレベルの実行トレース取得。 |
| `i2c/` | I²C（Inter-Integrated Circuit）バスフレームワークとアダプタドライバ。センサー・EEPROM等の低速シリアルバス。 |
| `i3c/` | I3C（Improved Inter Integrated Circuit）バスフレームワーク。I²Cの後継規格。 |
| `idle/` | CPUアイドルドライバ（intel_idle等）。プロセッサ固有の省電力アイドル状態実装。 |
| `iio/` | IIO（Industrial I/O）フレームワーク。ADC・DAC・加速度センサー・ジャイロ・磁気センサー等。 |
| `infiniband/` | InfiniBand・RDMAサブシステム。高性能クラスター向け高帯域低遅延ネットワーク。 |
| `input/` | 入力デバイスフレームワーク。キーボード・マウス・タッチスクリーン・ジョイスティック等。 |
| `interconnect/` | オンチップインターコネクトフレームワーク。SoC内部バスの帯域・レイテンシ制御。 |
| `iommu/` | IOMMUドライバ（Intel VT-d・AMD-Vi・ARM SMMU等）。デバイスDMAのメモリ保護と仮想化。 |
| `ipack/` | IndustryPack（IPAC）バスドライバ。産業用コンピュータ向けモジュールバス。 |
| `irqchip/` | 割り込みコントローラドライバ（GIC・APIC・PLIC等）。 |
| `leds/` | LEDサブシステムドライバ。LED制御・トリガー（ハートビート・ディスクアクティビティ等）。 |
| `macintosh/` | Apple Macintosh固有ドライバ（ADB・NuBus・PMU等）。旧PowerPC Mac向け。 |
| `mailbox/` | Mailbox（プロセッサ間メッセージパッシング）フレームワーク。SoC内の異なるコア間通信。 |
| `mcb/` | MCB（MEN Carrier Bus）ドライバ。MEN Mikro Elektronik社のFPGAバスモジュール向け。 |
| `md/` | MD（Multiple Devices）ソフトウェアRAIDドライバ（RAID 0/1/5/6/10等）。 |
| `media/` | V4L2（Video4Linux2）・DVBメディアフレームワーク。カメラ・チューナー・デコーダ等の映像デバイス。 |
| `memory/` | メモリコントローラドライバ（DDR/LPDDR PHY・メモリECC設定等）。 |
| `memstick/` | Memory Stick（ソニー製フラッシュメモリカード）ドライバ。 |
| `message/` | メッセージパッシングI/Oドライバ（Fusion MPT SAS/RAID等）。 |
| `mfd/` | MFD（Multi-Function Device）フレームワーク。PMICや多機能チップの複数機能をサブドライバとして管理。 |
| `misc/` | 他カテゴリに分類できない雑多なデバイスドライバ（EEPROM・RTC・各種センサー等）。 |
| `mmc/` | MMC/SD/SDIOカードフレームワークとホストコントローラドライバ。 |
| `most/` | MOST（Media Oriented Systems Transport）バスドライバ。車載マルチメディアバス。 |
| `mtd/` | MTD（Memory Technology Device）フレームワーク。フラッシュメモリ（NOR/NAND）とその上のファイルシステム。 |
| `mux/` | Mux（マルチプレクサ）フレームワーク。I²C/SPIバスの接続先切り替えデバイス管理。 |
| `net/` | ネットワークデバイスドライバ（Ethernet NIC・WiFiアダプタ等）。上位の`net/`（プロトコルスタック）とは別物。 |
| `nfc/` | NFC（Near Field Communication）デバイスドライバフレームワーク。 |
| `ntb/` | NTB（Non-Transparent Bridge）ドライバ。PCIeバスを介したサーバー間直結インターフェース。 |
| `nubus/` | NuBus（旧Apple Macintosh拡張バス）ドライバ。 |
| `nvdimm/` | NVDIMM（不揮発性DIMM）フレームワーク。Optane/3D XPointメモリ等のPMEM管理。 |
| `nvme/` | NVMe（PCIe接続SSD）ドライバ。NVMe over PCIe・over Fabrics（TCP/FC/RDMA）対応。 |
| `nvmem/` | NVMEM（不揮発性メモリ）フレームワーク。EEPROM・OTP・フューズ等の少量不揮発メモリ管理。 |
| `of/` | OF（Open Firmware / Device Tree）ドライバサポート。Device Treeとドライバのバインド機構。 |
| `opp/` | OPP（Operating Performance Points）フレームワーク。デバイスの電圧・周波数動作点テーブル管理。 |
| `parisc/` | PA-RISC（HP）アーキテクチャ固有のペリフェラルドライバ。 |
| `parport/` | パラレルポート（LPT）ドライバフレームワーク。プリンター・スキャナー等の旧式インターフェース。 |
| `pci/` | PCIおよびPCIeバスサブシステム。バス列挙・コンフィギュレーション・電源管理・MSI割り込み管理等。 |
| `pcmcia/` | PCMCIAカードサービスフレームワーク。ノートPC向け旧式カードスロット。 |
| `peci/` | PECI（Platform Environment Control Interface）ドライバ。Intel CPUの温度・電力情報取得バス。 |
| `perf/` | パフォーマンスカウンタドライバ。CPUのPMU（Performance Monitoring Unit）ハードウェアアクセス。 |
| `phy/` | PHY（物理層トランシーバ）フレームワーク。USB/PCIe/SATA等のPHYチップドライバ。 |
| `pinctrl/` | ピンコントロールフレームワーク。SoC上のGPIOピンのMUX設定・プルアップ/ダウン等の物理特性制御。 |
| `platform/` | プラットフォームデバイスドライバ（ACPI/DT等で列挙されるオンボードデバイス）汎用フレームワーク。 |
| `pmdomain/` | 電源ドメインフレームワーク。SoC上の電源アイランド（サブシステム単位の電源オン/オフ）管理。 |
| `pnp/` | PnP（Plug and Play）ISAデバイスドライバフレームワーク。レガシーPCハードウェア。 |
| `power/` | 電源管理ドライバ（バッテリー・充電器・電源スイッチ等）。 |
| `powercap/` | PowerCap（電力上限設定）フレームワーク。Intel RAPL等の電力制御インターフェース。 |
| `pps/` | PPS（Pulse Per Second）タイムスタンプフレームワーク。GPS等の時刻同期パルス信号入力。 |
| `ptp/` | PTP（Precision Time Protocol / IEEE 1588）ハードウェアクロックドライバ。高精度ネットワーク時刻同期。 |
| `pwm/` | PWM（Pulse Width Modulation）フレームワーク。ファン速度・バックライト輝度・モーター制御等。 |
| `rapidio/` | RapidIO（組み込みシステム向け高速シリアルバス）ドライバ。 |
| `ras/` | RAS（Reliability, Availability, Serviceability）フレームワーク。ハードウェアエラー報告・訂正イベント処理。 |
| `regulator/` | 電源レギュレータフレームワーク。PMICやDC-DCコンバータの電圧・電流制御。 |
| `remoteproc/` | リモートプロセッサフレームワーク。SoC上のサブプロセッサ（DSP・M4コア等）の起動・通信制御。 |
| `reset/` | リセットコントローラフレームワーク。SoC上のデバイスブロックのソフトウェアリセット制御。 |
| `rpmsg/` | RPMsg（Remote Processor Messaging）フレームワーク。マルチコアSoCでのコア間メッセージング。 |
| `rtc/` | RTC（Real Time Clock）ドライバ。ハードウェアリアルタイムクロックチップ管理。 |
| `s390/` | IBM System z（s390）固有のデバイスドライバ（チャネルI/O等）。 |
| `scsi/` | SCSIサブシステム。HBA（Host Bus Adapter）ドライバ・SASコントローラ・SCSI上位レイヤー等。 |
| `sh/` | SuperH固有のペリフェラルドライバ（旧ルネサスSoC向け）。 |
| `siox/` | SIOX（Simple I/O Expander）バスドライバ。工場オートメーション向けシリアルI/Oバス。 |
| `slimbus/` | SLIMbus（Serial Low-power Inter-chip Media Bus）ドライバ。スマートフォンのオーディオコーデック接続。 |
| `soc/` | SoC固有ドライバ（Qualcomm・Mediatek・Samsung等各社SoCのシステムコントローラ）。 |
| `soundwire/` | SoundWire（MIPI Alliance定義のオーディオバス）ドライバ。 |
| `spi/` | SPI（Serial Peripheral Interface）バスフレームワークとコントローラドライバ。 |
| `spmi/` | SPMI（System Power Management Interface）バスドライバ。Qualcomm PMICとの通信バス。 |
| `ssb/` | SSB（Sonics Silicon Backplane）バスドライバ。旧Broadcom WiFiチップセット向け。 |
| `staging/` | メインラインへの取り込みが未完了なドライバの一時置き場。品質が不安定なため通常は別扱い。 |
| `target/` | LIO（Linux I/O）ターゲットフレームワーク。iSCSI・SRP・FCP等のストレージターゲット実装。 |
| `tc/` | TC（TURBOchannel）バスドライバ。DECワークステーション向けレガシーバス。 |
| `tee/` | TEE（Trusted Execution Environment）フレームワーク。OP-TEE等の信頼実行環境ドライバ。 |
| `thermal/` | 熱管理フレームワーク。CPUサーマルゾーン・冷却デバイス・スロットリング制御。 |
| `thunderbolt/` | Thunderbolt（Intel高速外部接続バス）ドライバ。デイジーチェーン接続・PCIeトンネリング対応。 |
| `tty/` | TTYサブシステム。シリアルポート・UARTドライバ・擬似TTY（pty）・ラインディシプリン。 |
| `ufs/` | UFS（Universal Flash Storage）ドライバ。スマートフォン向け高速組み込みフラッシュストレージ。 |
| `uio/` | UIO（Userspace I/O）フレームワーク。デバイスドライバをユーザー空間で実装するための基盤。 |
| `usb/` | USBサブシステム。ホストコントローラ（xHCI・EHCI等）・USBデバイスドライバ・Gadgetフレームワーク。 |
| `vdpa/` | vDPA（Virtual Data Path Acceleration）フレームワーク。virtioインターフェースをハードウェアオフロード。 |
| `vfio/` | VFIO（Virtual Function I/O）フレームワーク。ユーザー空間からのデバイス直接アクセス（VFIOパススルー）。 |
| `vhost/` | vhostフレームワーク。KVM仮想マシン向けのカーネル内virtioバックエンド実装。 |
| `video/` | フレームバッファドライバ・ビデオキャプチャデバイス等の映像関連ドライバ（V4L2以外）。 |
| `virtio/` | virtioフレームワーク。仮想マシン向け準仮想化デバイスドライバの共通基盤。 |
| `vme/` | VMEbus（Versa Module Eurocard）ドライバ。科学計測・産業用組み込みバス規格。 |
| `w1/` | 1-Wire（Dallas/Maxim社のシリアルバスプロトコル）フレームワーク。温度センサー・iButtonデバイス等。 |
| `watchdog/` | ウォッチドッグタイマードライバ。システムハングを検出して自動リブートするハードウェアタイマー。 |
| `xen/` | Xenハイパーバイザーゲストドライバ（xenbus・balloon・netfront等のPV driver）。 |
| `zorro/` | Zorro（Amiga拡張バス）ドライバ。Commodore Amiga向けレガシーバス。 |

### デバイス管理、デバイスファイル、デバイスドライバ(silver-lake/tech/`[os-concepts-ja.md:16](http://os-concepts-ja.md:16/)`-47 から移行)
### デバイス管理
プロセスがハードウェアにアクセスする時、カーネルの中の「デバイスドライバ」というソフトウェアが、ユーザの代わりにハードウェアを操作する。
デバイス固有の操作には `ioctl()` というsystem-callを使う。Rootのみがdevice fileにアクセスできる。
#### device file
デバイスファイルに保存されている情報:
- Type of file
- Major number/Minor number of device
**`c`****: Character device**
- 読み出し: 端末からデータを出力 `read()`
- 書き出し: 端末にデータを入力 `write()`
- 端末の例: Keyboard, Mouse
**`b`****: Block device**
- HDD, SSD などの Storage（所定の位置にあるデータにアクセス）
- ユーザがブロックデバイスを直接操作することは稀。通常はファイルシステム経由でデータを読み書きする。
#### device driver (Kernel Functionality)
プロセスがデバイスファイルにアクセスした際に動作するのがデバイスドライバ。デバイスを直接操作するためには、各デバイスに内蔵されているレジスタという領域を読み書きする。デバイスのレジスタは、CPUのレジスタと名前は同じだが別物である。
- **MMIO (Memory-mapped I/O)**: `x86_64` architecture においては、Linuxカーネルは自身の仮想アドレス空間の一部をデバイスのレジスタにマッピングする。
複数プロセスが同時にデバイス操作すると問題が発生する。

### デバイスドライバと NIC(silver-lake/tech/`[os-concepts-ja.md:101](http://os-concepts-ja.md:101/)`-108 から移行)
### デバイスドライバとNIC
ハードウェアリソースを抽象化することで、アプリケーションがこれらを利用できるように管理する。ハードウェアの管理はカーネル自身にはそのようなプログラムは含まれていない（このプログラムをカーネルに入れると、新規デバイスが追加されるたびにカーネルを作り直す必要があるから）。デバイスドライバは機器固有の動作を吸収し、管理・制御を行う。
- NIC(Network Interface Card): device file を使わない
- Memory hierarchy（記憶階層、データ組織）
  - Block / ブロック層

## linux-kernel/fs/

すべてのファイルシステム実装と共通VFS（Virtual File System）インフラを収録する。`fs/`直下のファイル群がVFSコアを構成し、各サブディレクトリが個別のファイルシステムまたは関連サービスを実装する。

**兄弟との棲み分け**: `fs/`はファイルシステムの論理層。`block/`はその下のブロックI/O抽象化層。`drivers/block/`はさらに下のデバイスドライバ。`mm/`はページキャッシュ経由でfsと連携するが、メモリ管理が主責務。

**サブディレクトリのMECE性**: 「実ファイルシステム種別」「ネットワークファイルシステム」「仮想/擬似ファイルシステム」「共通基盤サービス」の4軸で分類され、各サブシステムは独立したマウントポイントで識別される。

| ディレクトリ | 役割 |
| --- | --- |
| `9p/` | Plan 9 ファイルシステムプロトコル（9P/9P2000）クライアント。仮想マシンのホスト↔︎ゲストファイル共有等で使用。 |
| `adfs/` | ADFS（Acorn Disk Filing System）。Acorn/RISCOSのディスクフォーマット（読み取り専用対応）。 |
| `affs/` | AFFS（Amiga Fast File System）。Commodore Amiga向けファイルシステム。 |
| `afs/` | AFS（Andrew File System）ネットワークファイルシステムクライアント。分散ファイルシステム。 |
| `autofs/` | autofs（自動マウント）ファイルシステム。アクセス時に自動マウント・未使用時に自動アンマウント。 |
| `befs/` | BeFS（Be File System）。BeOSのファイルシステム（読み取り専用）。 |
| `bfs/` | BFS（SCO Boot File System）。SCO UnixのブートファイルシステムおよびUnixWare BFS。 |
| `btrfs/` | Btrfs（B-tree FS）。コピーオンライト・スナップショット・透過圧縮・RAID機能を持つ次世代Linuxファイルシステム。 |
| `cachefiles/` | CacheFiles。ローカルディスクをネットワークファイルシステム（NFS・AFS等）のキャッシュとして使うバックエンド。 |
| `ceph/` | CephFSクライアント。分散ストレージシステムCephのファイルシステムインターフェース。 |
| `coda/` | Coda分散ファイルシステムクライアント。Carnegie Mellon大学開発の分散FSで切断操作対応。 |
| `configfs/` | ConfigFS。カーネルオブジェクトをユーザー空間からファイル操作で設定するラムベース仮想FS。 |
| `cramfs/` | CramFS（Compressed ROM File System）。圧縮された読み取り専用ファイルシステム。組み込み向け。 |
| `crypto/` | fscrypt（ファイルシステムレベル暗号化）フレームワーク。ext4/F2FS/UBIFSのディレクトリ・ファイル単位暗号化。 |
| `debugfs/` | DebugFS。カーネルデバッグ情報をファイルとして公開するメモリ上仮想ファイルシステム（`/sys/kernel/debug`）。 |
| `devpts/` | DevPTS。擬似端末（pty）のスレーブデバイスファイルを管理する仮想ファイルシステム（`/dev/pts`）。 |
| `dlm/` | DLM（Distributed Lock Manager）。GFS2・OCFSで使用するクラスター向け分散ロック管理。 |
| `ecryptfs/` | eCryptfs（Enterprise Cryptographic Filesystem）。VFSレイヤーに重ねるスタッカブル暗号化ファイルシステム。 |
| `efivarfs/` | EFIVarFS。UEFI変数をファイルとして読み書きする仮想ファイルシステム（`/sys/firmware/efi/efivars`）。 |
| `efs/` | EFS（Extent File System）。Silicon Graphics IRIX向けファイルシステム（読み取り専用）。 |
| `erofs/` | EROFS（Enhanced Read-Only File System）。圧縮・高速マウント対応の読み取り専用FS。Androidで広く使用。 |
| `exfat/` | exFAT（Extended File AllocationTable）。大容量SDカード・USBメモリ向けMicrosoft規格ファイルシステム。 |
| `exportfs/` | exportfs共通インフラ。NFS/Samba等がファイルシステムオブジェクトをネットワーク越しに公開する際のハンドル変換。 |
| `ext2/` | ext2（Second Extended Filesystem）。古典的なLinux標準ファイルシステム。ジャーナリングなし。 |
| `ext4/` | ext4（Fourth Extended Filesystem）。現在のLinuxデスクトップ/サーバーで最も広く使われるジャーナリングFS。 |
| `f2fs/` | F2FS（Flash-Friendly File System）。フラッシュメモリの特性に最適化したファイルシステム。Android/SSDで使用。 |
| `fat/` | FAT（File AllocationTable）共通コード。FAT12・FAT16・FAT32をサポートする基盤実装。 |
| `freevxfs/` | VxFS（Veritas Filesystem）。HP-UXで使われたVxFS形式（読み取り専用）。 |
| `fuse/` | FUSE（Filesystem in Userspace）。ファイルシステムドライバをユーザー空間で実装するフレームワーク。 |
| `gfs2/` | GFS2（Global File System 2）。Red Hatのクラスター共有ファイルシステム。DLMで複数ノードが同時マウント可能。 |
| `hfs/` | HFS（Hierarchical File System）。旧Apple Mac OS（HFS/HFS+の前身）のファイルシステム。 |
| `hfsplus/` | HFS+（HFS Plus）。Apple Mac OS X以前のファイルシステム（読み書き対応）。 |
| `hostfs/` | HostFS。User Mode Linux（UML）がホストのディレクトリをゲスト内にマウントするための仮想FS。 |
| `hpfs/` | HPFS（High Performance File System）。IBM OS/2のファイルシステム（読み書き対応）。 |
| `hugetlbfs/` | HugeTLBFS。ラージページ（HugePage）をファイルとしてアクセスする仮想FS（`/dev/hugepages`）。 |
| `iomap/` | iomap基盤。ext4・XFS・btrfs等が共用するブロックマッピング抽象化レイヤー。ダイレクトI/O・リフレクション等を統一実装。 |
| `isofs/` | ISO 9660（CD-ROMファイルシステム）実装。Rock Ridge・Joliet拡張対応。 |
| `jbd2/` | JBD2（Journal Block Device 2）。ext4のジャーナリングレイヤー。トランザクション管理と障害復旧。 |
| `jffs2/` | JFFS2（Journalling Flash File System v2）。フラッシュメモリ向けジャーナリングFS。MTD上で動作。 |
| `jfs/` | JFS（Journaled File System）。IBM AIX/OS/2由来のジャーナリングファイルシステム。 |
| `kernfs/` | KernFS。sysfs・cgroupfsの基盤となる汎用カーネル仮想ファイルシステムフレームワーク。 |
| `lockd/` | NLM（Network Lock Manager）クライアント/サーバー。NFSv3のファイルロック（フロッキング）を実装。 |
| `minix/` | Minix FSファイルシステム。Minix OSのファイルシステム形式（Linus最初のLinux開発で使われた）。 |
| `netfs/` | netfs共通ライブラリ。NFS・Ceph・AFS等ネットワークFSが共用するページキャッシュ・readahead・fscache連携基盤。 |
| `nfs/` | NFSクライアント（NFSv2/v3/v4/v4.1/v4.2）。Linux標準のネットワークファイルシステムクライアント。 |
| `nfs_common/` | NFS/lockd共通コード（XDRルーティン・ACL処理等）。NFSクライアントとサーバーが共用する実装。 |
| `nfsd/` | NFSサーバー（NFSv2/v3/v4）。LinuxカーネルをNFSサーバーとして動作させる実装。 |
| `nilfs2/` | NILFS2（New Implementation of a Log-structured File System）。継続スナップショット対応のログ構造FS。 |
| `nls/` | NLS（Native Language Support）。ファイルシステムの文字コード変換ライブラリ（UTF-8↔︎各種エンコーディング）。 |
| `notify/` | ファイルシステム通知フレームワーク（inotify・fanotify・dnotify）。ファイル変更イベントの監視。 |
| `ntfs/` | NTFS（旧実装）。Windows NTFSの読み書き対応実装（旧来版、ntfs3に置き換え中）。 |
| `ntfs3/` | NTFS3（新実装）。Paragon Software提供のフル機能NTFS実装。読み書き・ジャーナリング対応。 |
| `ocfs2/` | OCFS2（Oracle Cluster File System 2）。Oracle RAC向けのクラスター共有ファイルシステム。 |
| `omfs/` | OMFS（Optimized MPEG File System）。Rio Karma音楽プレーヤー向けファイルシステム。 |
| `openpromfs/` | OpenPROMFS。SPARC等のOpen Firmware（OpenBoot PROM）デバイスツリーを仮想FSとして公開。 |
| `orangefs/` | OrangeFS（旧PVFS2）。高性能並列ファイルシステムのクライアント。HPC向け分散ストレージ。 |
| `overlayfs/` | OverlayFS。2つのディレクトリを重ねて1つに見せるユニオンマウントFS。Dockerコンテナイメージレイヤーで使用。 |
| `proc/` | ProcFS（`/proc`）仮想ファイルシステム実装。プロセス情報・カーネルパラメータをファイルツリーで公開。 |
| `pstore/` | PStore（Persistent Storage）。カーネルパニック時のダンプをNVRAM・EFI変数等の永続ストレージに保存。 |
| `qnx4/` | QNX4ファイルシステム。QNX RTPOSのファイルシステム形式（読み取り専用）。 |
| `qnx6/` | QNX6ファイルシステム。QNX Neutrinoのファイルシステム形式（読み取り専用）。 |
| `quota/` | ディスククォータ管理フレームワーク。ユーザー・グループ・プロジェクト単位の容量制限。 |
| `ramfs/` | RamFS。メモリ上の最小構成ファイルシステム。tmpfsの前身で上限なし（OOMに注意）。 |
| `resctrl/` | ResCtrl（Resource Control）FS。Intel RDT・AMD MBAQ技術によるCPUキャッシュ・メモリ帯域の制御インターフェース（`/sys/fs/resctrl`）。 |
| `romfs/` | RomFS（ROM File System）。組み込み向け超軽量読み取り専用ファイルシステム。 |
| `smb/` | SMB/CIFS（Server Message Block）クライアント。Windowsファイル共有へのアクセス（cifsの新実装）。 |
| `squashfs/` | SquashFS。高圧縮の読み取り専用ファイルシステム。LiveCD・組み込みLinux・Dockerイメージで広く使用。 |
| `sysfs/` | SysFS（`/sys`）仮想ファイルシステム実装。カーネルオブジェクト（デバイス・ドライバ・バス）をファイルツリーで公開。 |
| `tests/` | fsサブシステムのKUnitユニットテスト。 |
| `tracefs/` | TraceFS（`/sys/kernel/tracing`）仮想ファイルシステム。ftraceトレーシング機能のユーザーインターフェース。 |
| `ubifs/` | UBIFS（Unsorted Block Images File System）。UBIレイヤー上で動作するフラッシュ向けジャーナリングFS。 |
| `udf/` | UDF（Universal Disk Format）。DVD・ブルーレイ・CD-RWの標準ファイルシステム。 |
| `ufs/` | UFS（Unix File System）。BSD Unix由来のファイルシステム（Solaris・FreeBSD等と互換）。 |
| `unicode/` | Unicodeサポートライブラリ。casefold（大文字小文字同一視）機能をext4・F2FS等に提供。 |
| `vboxsf/` | VBoxSF（VirtualBox Shared Folders）。VirtualBoxゲストとホスト間のファイル共有FS。 |
| `verity/` | fs-verity。ファイルの改ざん検知（Merkleツリーによるハッシュ検証）フレームワーク。Androidで使用。 |
| `xfs/` | XFS。Silicon Graphics由来の高性能64bitジャーナリングFS。大容量ストレージで優秀。RedHatのデフォルトFS。 |
| `zonefs/` | ZoneFS。Zoned Block Device（SMR HDD・ZNS SSD）の各ゾーンをファイルとして公開する特化型FS。 |

## the way an operating system **organizes, stores, and manages files and directories on a storage device**

> storage devices

- Hard disk

- SSD

- USB stick

- even virtual storage

#### In more detail:

- A **file system** defines:
  - **How data is stored** on the physical device.
  - **How files and directories are named, stored, and accessed.**
  - The structure of files and folders (hierarchy).
  - Metadata management (file permissions, timestamps, ownership).
  - Methods to keep track of free and used space.

- Without a file system, a storage device is just a collection of raw data with no order or way to find files.

#### Examples of file systems:

> Linux

- **ext4**— Common on Linux.

- **XFS**

- **Btrfs**

- **ZFS**

> Mac

- **APFS** — Used on modern Apple devices.

> Windows

- **NTFS** — Used by Windows.

> USB

- **exFAT** — For larger files, used on USB drives.

> Widely compatible

- **FAT32** — Old but widely compatible.

#### Analogy:

Think of a file system like a **library catalog system** for books:

- The storage device = the library building.

- The file system = the catalog system and shelving rules.

- Files/folders = books and shelves.

- The OS uses the file system to find the exact shelf and book you want.

If you want, I can also explain how file systems differ in their structures or what makes one better suited for certain tasks!

## file system

inode

### examples

### overview

These are all modern, advanced **file systems** designed for use in Unix-like operating systems. Here's a concise comparison of **XFS**, **Btrfs**, and **ZFS**:

#### 🔷 **XFS** (by SGI, now maintained by `[X.Org](http://x.org/)` and kernel developers)

- **Best for**: High-performance workloads, especially large files and parallel I/O.

- **Strengths**:
  - Extremely fast for **sequential write** and **large file operations**.
  - Scales well on **multi-threaded and multi-core systems**.
  - Robust journaling system.

- **Weaknesses**:
  - No native **checksumming** of data.
  - No built-in **RAID**, **snapshot**, or **compression** support.
  - Not as feature-rich as Btrfs or ZFS in terms of data integrity tools.

#### 🔷 **Btrfs** (by Oracle)

- **Best for**: Advanced Linux users seeking features like snapshots and RAID.

- **Strengths**:
  - **Copy-on-write (CoW)**: great for versioning and snapshots.
  - **Checksumming** of both metadata and data.
  - **Built-in RAID**, compression, deduplication, and subvolumes.
  - Easy to manage and extend.

- **Weaknesses**:
  - **Stability issues** in some configurations (especially RAID 5/6).
  - Performance overhead due to CoW.
  - Still considered less mature than ZFS in some areas.

#### 🔷 **ZFS** (by Sun Microsystems, now OpenZFS)

- **Best for**: Enterprise-level storage, data integrity, and archival use cases.

- **Strengths**:
  - **End-to-end checksumming** for data and metadata.
  - **Self-healing** from bit rot.
  - Advanced **snapshot and clone** support.
  - Built-in **RAID-Z**, compression, deduplication.
  - Highly reliable and mature.

- **Weaknesses**:
  - **Memory-intensive** (requires lots of RAM; e.g., 1GB per 1TB recommended).
  - Not in the **Linux kernel mainline** (requires DKMS module or ZFS on Linux).
  - More complex to administer.

#### ✅ **Summary Table**

| Feature | XFS | Btrfs | ZFS |
| --- | --- | --- | --- |
| CoW | ❌ | ✅ | ✅ |
| Snapshots | ❌ | ✅ | ✅ |
| Checksumming | ❌ | ✅ | ✅ (end-to-end) |
| Built-in RAID | ❌ | ✅ (RAID 0/1/10) | ✅ (RAID-Z) |
| Compression | ❌ | ✅ | ✅ |
| Performance | 🔥 Fast | ⚖️ Balanced | ⚙️ Good w/ RAM |
| RAM Usage | 🟢 Low | 🟡 Moderate | 🔴 High |
| Maturity | ✅ Stable | ⚠️ Mixed | ✅ Very mature |

Let me know if you'd like a visual chart or advice on which to choose for a specific use case (e.g., NAS, server, database, etc.).

### inode

### Hardware

### Linux

### lsblk idblk

sudo dd if=alpine-auto.iso of=/dev/sdX bs=4M status=progress && sync

### mount

### Steps to `mount`

```shell
sudo mkdir /mnt/<target-dir>
sudo mount /dev/<dev-name> /mnt/<target-dir>
```

`mount $1 $2` をすると、 `$1` を `$2` につなげられる。

> ソフトリンクとの違い

- `Softlink`: 参照を作る

- `Mount`: カーネルレベルで接続する

### `mount`されたファイルを確認する方法

#### `mv`との違い

Suppose we start with this structure:

```bash
$ tree
.
├── folder1
│   └── file.txt
└── folder2
```

#### 📦 Result:

```bash
$ tree
.
├── folder1
└── folder2
    └── file.txt
```

**Explanation**:

- `file.txt` was physically **moved** from `folder1` to `folder2`.

- This is a **permanent change** in the file system.

`mount` – Mounting a filesystem at a directory

Suppose we have:

```bash
$ tree
.
├── mymount/
└── somefile.txt
```

And we have a USB device (e.g., `/dev/sdb1`) that contains this:

```bash
# Contents of /dev/sdb1 when mounted elsewhere:
USB
├── fileA.txt
└── dirA/
    └── fileB.txt
```

#### 📂 Result (after mounting):

```bash
$ tree
.
├── mymount
│   ├── fileA.txt
│   └── dirA
│       └── fileB.txt
└── somefile.txt
```

**Explanation**:

- The directory `mymount/` now shows the contents of the **USB device**.

- Nothing was copied or moved — you're just **viewing** another filesystem **through** `mymount/`.

- If you `umount mymount`, the contents disappear from `tree` view:
```bash
sudo umount mymount
$ tree
.
├── mymount/
└── somefile.txt
```

### overview

the way an operating system
**organizes, stores, and manages files and directories on a storage device**

> storage devices

- Hard disk

- SSD

- USB stick

- even virtual storage

#### In more detail:

- A **file system** defines:
  - **How data is stored** on the physical device.
  - **How files and directories are named, stored, and accessed.**
  - The structure of files and folders (hierarchy).
  - Metadata management (file permissions, timestamps, ownership).
  - Methods to keep track of free and used space.

- Without a file system, a storage device is just a collection of raw data with no order or way to find files.

#### Examples of file systems:

> Linux

- **ext4**— Common on Linux.

- **XFS**

- **Btrfs**

- **ZFS**

> Mac

- **APFS** — Used on modern Apple devices.

> Windows

- **NTFS** — Used by Windows.

> USB

- **exFAT** — For larger files, used on USB drives.

> Widely compatible

- **FAT32** — Old but widely compatible.

#### Analogy:

Think of a file system like a **library catalog system** for books:

- The storage device = the library building.

- The file system = the catalog system and shelving rules.

- Files/folders = books and shelves.

- The OS uses the file system to find the exact shelf and book you want.

If you want, I can also explain how file systems differ in their structures or what makes one better suited for certain tasks!

### udf

## **"UDF"** typically stands for **Universal Disk Format**.

**UDF** is a file system standard developed by the Optical Storage Technology Association (OSTA) primarily for optical media like **CDs, DVDs, and Blu-ray discs**, though it can also be used on other types of storage devices.

So, **"udftool"** is likely a tool designed to **create, manipulate, or inspect UDF file systems**. It might allow users to:

- Create UDF-formatted images

- Extract or insert files

- Modify UDF metadata

- Inspect UDF structures for debugging or forensic purposes

If you need specifics about what a particular `udftool` does (since the name could be reused in different software contexts), I can look it up for you. Just let me know what operating system or project you're referring to.

## examples

### overview

These are all modern, advanced **file systems** designed for use in Unix-like operating systems. Here's a concise comparison of **XFS**, **Btrfs**, and **ZFS**:

#### 🔷 **XFS** (by SGI, now maintained by `[X.Org](http://x.org/)` and kernel developers)

- **Best for**: High-performance workloads, especially large files and parallel I/O.

- **Strengths**:
  - Extremely fast for **sequential write** and **large file operations**.
  - Scales well on **multi-threaded and multi-core systems**.
  - Robust journaling system.

- **Weaknesses**:
  - No native **checksumming** of data.
  - No built-in **RAID**, **snapshot**, or **compression** support.
  - Not as feature-rich as Btrfs or ZFS in terms of data integrity tools.

#### 🔷 **Btrfs** (by Oracle)

- **Best for**: Advanced Linux users seeking features like snapshots and RAID.

- **Strengths**:
  - **Copy-on-write (CoW)**: great for versioning and snapshots.
  - **Checksumming** of both metadata and data.
  - **Built-in RAID**, compression, deduplication, and subvolumes.
  - Easy to manage and extend.

- **Weaknesses**:
  - **Stability issues** in some configurations (especially RAID 5/6).
  - Performance overhead due to CoW.
  - Still considered less mature than ZFS in some areas.

#### 🔷 **ZFS** (by Sun Microsystems, now OpenZFS)

- **Best for**: Enterprise-level storage, data integrity, and archival use cases.

- **Strengths**:
  - **End-to-end checksumming** for data and metadata.
  - **Self-healing** from bit rot.
  - Advanced **snapshot and clone** support.
  - Built-in **RAID-Z**, compression, deduplication.
  - Highly reliable and mature.

- **Weaknesses**:
  - **Memory-intensive** (requires lots of RAM; e.g., 1GB per 1TB recommended).
  - Not in the **Linux kernel mainline** (requires DKMS module or ZFS on Linux).
  - More complex to administer.

#### ✅ **Summary Table**

| Feature | XFS | Btrfs | ZFS |
| --- | --- | --- | --- |
| CoW | ❌ | ✅ | ✅ |
| Snapshots | ❌ | ✅ | ✅ |
| Checksumming | ❌ | ✅ | ✅ (end-to-end) |
| Built-in RAID | ❌ | ✅ (RAID 0/1/10) | ✅ (RAID-Z) |
| Compression | ❌ | ✅ | ✅ |
| Performance | 🔥 Fast | ⚖️ Balanced | ⚙️ Good w/ RAM |
| RAM Usage | 🟢 Low | 🟡 Moderate | 🔴 High |
| Maturity | ✅ Stable | ⚠️ Mixed | ✅ Very mature |

Let me know if you'd like a visual chart or advice on which to choose for a specific use case (e.g., NAS, server, database, etc.).

## overview

These are all modern, advanced **file systems** designed for use in Unix-like operating systems. Here's a concise comparison of **XFS**, **Btrfs**, and **ZFS**:

#### 🔷 **XFS** (by SGI, now maintained by `[X.Org](http://x.org/)` and kernel developers)

- **Best for**: High-performance workloads, especially large files and parallel I/O.

- **Strengths**:
  - Extremely fast for **sequential write** and **large file operations**.
  - Scales well on **multi-threaded and multi-core systems**.
  - Robust journaling system.

- **Weaknesses**:
  - No native **checksumming** of data.
  - No built-in **RAID**, **snapshot**, or **compression** support.
  - Not as feature-rich as Btrfs or ZFS in terms of data integrity tools.

#### 🔷 **Btrfs** (by Oracle)

- **Best for**: Advanced Linux users seeking features like snapshots and RAID.

- **Strengths**:
  - **Copy-on-write (CoW)**: great for versioning and snapshots.
  - **Checksumming** of both metadata and data.
  - **Built-in RAID**, compression, deduplication, and subvolumes.
  - Easy to manage and extend.

- **Weaknesses**:
  - **Stability issues** in some configurations (especially RAID 5/6).
  - Performance overhead due to CoW.
  - Still considered less mature than ZFS in some areas.

#### 🔷 **ZFS** (by Sun Microsystems, now OpenZFS)

- **Best for**: Enterprise-level storage, data integrity, and archival use cases.

- **Strengths**:
  - **End-to-end checksumming** for data and metadata.
  - **Self-healing** from bit rot.
  - Advanced **snapshot and clone** support.
  - Built-in **RAID-Z**, compression, deduplication.
  - Highly reliable and mature.

- **Weaknesses**:
  - **Memory-intensive** (requires lots of RAM; e.g., 1GB per 1TB recommended).
  - Not in the **Linux kernel mainline** (requires DKMS module or ZFS on Linux).
  - More complex to administer.

#### ✅ **Summary Table**

| Feature | XFS | Btrfs | ZFS |
| --- | --- | --- | --- |
| CoW | ❌ | ✅ | ✅ |
| Snapshots | ❌ | ✅ | ✅ |
| Checksumming | ❌ | ✅ | ✅ (end-to-end) |
| Built-in RAID | ❌ | ✅ (RAID 0/1/10) | ✅ (RAID-Z) |
| Compression | ❌ | ✅ | ✅ |
| Performance | 🔥 Fast | ⚖️ Balanced | ⚙️ Good w/ RAM |
| RAM Usage | 🟢 Low | 🟡 Moderate | 🔴 High |
| Maturity | ✅ Stable | ⚠️ Mixed | ✅ Very mature |

Let me know if you'd like a visual chart or advice on which to choose for a specific use case (e.g., NAS, server, database, etc.).

### ISO 9660(silver-lake/tech/`[iso9660.md](http://iso9660.md/)` から移行)
## iso9660
```
ISOファイル
├── System Area ← 最初の32KB（セクタ16まで）
├── PVD ← セクタ16 meta
├── Path Table ← dir structure list
├── dir record
├── file data
└── Terminator
```
#### 確認方法
```shell
isoinfo -i <*.iso> -l
```

### 他の mount(silver-lake/tech/`[memory.md:947](http://memory.md:947/)`-960 から移行)
### Hardware
### Linux
## 他の`mount`
```bash
mount A B
# AというファイルシステムをBというディレクトリパスに接続する
```
> ソフトリンクとの違い
- `Softlink`: 参照を作る
- `Mount`: カーネルレベルで接続する

## linux-kernel/include/

カーネル全体で共有されるヘッダファイルを収録する。各サブディレクトリは利用者（サブシステム）ごとに整理されており、`linux/`が全カーネルコードの中核ヘッダ群を提供する。

**兄弟との棲み分け**: `include/`はインターフェース宣言のみ（`.h`ファイル）。実装は各サブシステムの`.c`ファイルに存在する。`lib/`は実装コードを持つ点で異なる。

**サブディレクトリのMECE性**: 「どのサブシステム・ハードウェアの公開API定義か」を軸に排他的に分類。

#### `acpi/`

ACPI（電源管理・ハードウェア構成）関連ヘッダ。ACPI仕様のデータ構造・インターフェース定義。

#### `asm-generic/`

アーキテクチャ非依存の汎用アセンブラ・ABI定義。各`arch/`ディレクトリが選択的に使用する共通テンプレート。

#### `clocksource/`

クロックソース・タイムカウンタ抽象化ヘッダ。

#### `crypto/`

カーネル暗号API公開インターフェース。アルゴリズム登録・変換操作の定義。

#### `cxl/`

CXL（Compute Express Link）デバイスドライバ向けヘッダ。

#### `drm/`

DRM（Direct Rendering Manager）グラフィクスフレームワークの公開ヘッダ。GPU・KMSドライバが使用。

#### `dt-bindings/`

Device Tree バインディング定義ヘッダ。YAML形式のバインディング仕様をCヘッダに変換したもの。

#### `hyperv/`

Hyper-V（Microsoft仮想化）ゲスト向けインターフェース定義ヘッダ。

#### `keys/`

カーネルキー管理サービス（keyrings）の公開APIヘッダ。

#### `kunit/`

KUnit（カーネルユニットテストフレームワーク）のAPIヘッダ。

#### `kvm/`

KVM（Kernel-based Virtual Machine）公開APIヘッダ。ゲストOS・VMM（QEMU等）向け。

#### `linux/`

カーネル全体で使われる最重要ヘッダ群。`list.h`・`slab.h`・`sched.h`・`fs.h`等、カーネルコードが最も頻繁にインクルードするヘッダを収録。

#### `math-emu/`

ソフトウェア浮動小数点演算エミュレーション用ヘッダ（FPUを持たないアーキテクチャ向け）。

#### `media/`

V4L2（Video4Linux2）・DVBメディアフレームワークの公開ヘッダ。カメラ・チューナーAPIの定義。

#### `memory/`

メモリコントローラドライバ向けヘッダ。

#### `misc/`

他カテゴリに分類しにくい雑多なヘッダ。

#### `net/`

ネットワークプロトコルスタック向けヘッダ。スケジューラ・フィルタ・各プロトコルのデータ構造定義。

#### `pcmcia/`

PCMCIAカードサービスの公開APIヘッダ。

#### `ras/`

RAS（Reliability, Availability, Serviceability）エラー報告フレームワークヘッダ。

#### `rdma/`

RDMA（Remote DMA）/ InfiniBandユーザー空間APIヘッダ。

#### `rv/`

RV（Runtime Verification）実行時検証フレームワークヘッダ。

#### `scsi/`

SCSIサブシステムの公開ヘッダ。HBAドライバが使用するデータ構造定義。

#### `soc/`

SoC固有ドライバで使用するヘッダ（各社SoCシステムコントローラ向け）。

#### `sound/`

ALSAサウンドフレームワークの公開ヘッダ。コーデックドライバ・SoCオーディオドライバが使用。

#### `target/`

LIO（Linux I/O Target）フレームワークの公開ヘッダ。

#### `trace/`

ftrace・トレーシングフレームワークのAPIヘッダ。

#### `uapi/`

ユーザー空間公開APIヘッダ。カーネル↔︎ユーザー空間ABIを定義する唯一のヘッダ置き場。`uapi/linux/`以下のヘッダのみユーザー空間プログラムからも直接インクルード可能。

#### `ufs/`

UFS（Universal Flash Storage）ドライバ向けヘッダ。

#### `vdso/`

VDSO（Virtual Dynamic Shared Object）ヘッダ。カーネルがユーザー空間にマップする高速syscall実装で使用。

#### `video/`

フレームバッファ・ビデオデバイスドライバ向けヘッダ。

#### `xen/`

Xenハイパーバイザー関連ヘッダ。ゲスト↔︎ハイパーバイザーインターフェース定義。

- **`include/`**** (347 directories, 6,753 files)**
```
include/
├── acpi/
│   └── platform/
├── asm-generic/
│   ├── bitops/
│   └── vdso/
├── clocksource/
├── crypto/
│   └── internal/
├── cxl/
├── drm/
│   ├── amd/
│   ├── bridge/
│   ├── clients/
│   ├── display/
│   ├── intel/
│   └── ttm/
├── dt-bindings/
│   ├── arm/
│   ├── ata/
│   ├── bus/
│   ├── clock/
│   ├── display/
│   ├── dma/
│   ├── firmware/
│   │   └── imx/
│   ├── gce/
│   ├── gpio/
│   ├── i2c/
│   ├── i3c/
│   ├── iio/
│   │   ├── adc/
│   │   ├── addac/
│   │   └── temperature/
│   ├── input/
│   ├── interconnect/
│   ├── interrupt-controller/
│   ├── leds/
│   ├── mailbox/
│   ├── media/
│   ├── memory/
│   ├── mfd/
│   ├── mips/
│   ├── mux/
│   ├── net/
│   ├── nvmem/
│   ├── phy/
│   ├── pinctrl/
│   ├── pmu/
│   ├── power/
│   ├── pwm/
│   ├── regulator/
│   ├── reset/
│   ├── soc/
│   ├── sound/
│   ├── spmi/
│   ├── thermal/
│   ├── usb/
│   └── watchdog/
├── hyperv/
├── keys/
├── kunit/
├── kvm/
├── linux/
│   ├── amba/
│   ├── atomic/
│   ├── bcma/
│   ├── bnge/
│   ├── bnxt/
│   ├── bus/
│   ├── byteorder/
│   ├── can/
│   │   ├── dev/
│   │   └── platform/
│   ├── cdx/
│   ├── ceph/
│   ├── clk/
│   ├── comedi/
│   ├── crush/
│   ├── decompress/
│   ├── device/
│   ├── device-id/
│   ├── dma/
│   ├── dsa/
│   ├── extcon/
│   ├── firmware/
│   │   ├── broadcom/
│   │   ├── cirrus/
│   │   ├── imx/
│   │   │   └── svc/
│   │   ├── intel/
│   │   ├── mediatek/
│   │   ├── meson/
│   │   ├── qcom/
│   │   ├── samsung/
│   │   └── thead/
│   ├── fpga/
│   ├── framer/
│   ├── fs/
│   ├── fsl/
│   │   └── bestcomm/
│   ├── generic_pt/
│   ├── gpio/
│   ├── greybus/
│   ├── habanalabs/
│   ├── hsi/
│   ├── i3c/
│   ├── iio/
│   │   ├── accel/
│   │   ├── adc/
│   │   ├── afe/
│   │   ├── common/
│   │   ├── dac/
│   │   ├── frequency/
│   │   ├── gyro/
│   │   ├── imu/
│   │   └── timer/
│   ├── input/
│   ├── io_uring/
│   ├── irqchip/
│   ├── kho/
│   │   └── abi/
│   ├── lockd/
│   ├── lsm/
│   ├── mailbox/
│   ├── mdio/
│   ├── memory/
│   ├── mfd/
│   │   ├── abx500/
│   │   ├── arizona/
│   │   ├── atc260x/
│   │   ├── da9052/
│   │   ├── da9055/
│   │   ├── da9062/
│   │   ├── da9063/
│   │   ├── da9150/
│   │   ├── madera/
│   │   ├── mt6323/
│   │   ├── mt6328/
│   │   ├── mt6331/
│   │   ├── mt6332/
│   │   ├── mt6357/
│   │   ├── mt6358/
│   │   ├── mt6359/
│   │   ├── mt6359p/
│   │   ├── mt6397/
│   │   ├── samsung/
│   │   ├── syscon/
│   │   ├── wcd934x/
│   │   ├── wm831x/
│   │   ├── wm8350/
│   │   └── wm8994/
│   ├── misc/
│   ├── mlx4/
│   ├── mlx5/
│   ├── mmc/
│   ├── mtd/
│   ├── mux/
│   ├── net/
│   │   └── intel/
│   │       └── libie/
│   ├── netfilter/
│   │   └── ipset/
│   ├── netfilter_arp/
│   ├── netfilter_bridge/
│   ├── netfilter_ipv4/
│   ├── netfilter_ipv6/
│   ├── ns/
│   ├── pcs/
│   ├── pds/
│   ├── perf/
│   ├── phy/
│   │   └── tegra/
│   ├── pinctrl/
│   ├── platform_data/
│   │   ├── gpio/
│   │   ├── media/
│   │   ├── txx9/
│   │   └── x86/
│   ├── power/
│   ├── pse-pd/
│   ├── pwrseq/
│   ├── qat/
│   ├── qed/
│   ├── raid/
│   ├── raspberrypi/
│   ├── regulator/
│   ├── remoteproc/
│   ├── reset/
│   ├── rpmsg/
│   ├── rtc/
│   ├── sched/
│   ├── soc/
│   │   ├── actions/
│   │   ├── airoha/
│   │   ├── amd/
│   │   ├── amlogic/
│   │   ├── andes/
│   │   ├── apple/
│   │   ├── brcmstb/
│   │   ├── cirrus/
│   │   ├── dove/
│   │   ├── ixp4xx/
│   │   ├── marvell/
│   │   │   └── octeontx2/
│   │   ├── mediatek/
│   │   ├── mmp/
│   │   ├── nxp/
│   │   ├── pxa/
│   │   ├── qcom/
│   │   ├── renesas/
│   │   ├── samsung/
│   │   ├── sunxi/
│   │   └── ti/
│   ├── soundwire/
│   ├── spi/
│   │   └── offload/
│   ├── ssb/
│   ├── sunrpc/
│   │   └── xdrgen/
│   ├── surface_aggregator/
│   ├── ulpi/
│   ├── unaligned/
│   └── usb/
├── math-emu/
├── media/
│   ├── cadence/
│   ├── davinci/
│   ├── drv-intf/
│   ├── i2c/
│   └── tpg/
├── memory/
├── misc/
├── net/
│   ├── 9p/
│   ├── bluetooth/
│   ├── iucv/
│   ├── libeth/
│   ├── mana/
│   ├── netfilter/
│   │   ├── ipv4/
│   │   └── ipv6/
│   ├── netns/
│   ├── nfc/
│   ├── page_pool/
│   ├── phonet/
│   ├── psp/
│   ├── sctp/
│   └── tc_act/
├── pcmcia/
├── ras/
├── rdma/
├── rv/
├── scsi/
│   └── fc/
├── soc/
│   ├── amlogic/
│   ├── arc/
│   ├── at91/
│   ├── bcm2835/
│   ├── canaan/
│   ├── fsl/
│   │   └── qe/
│   ├── imx/
│   ├── mediatek/
│   ├── microchip/
│   ├── mscc/
│   ├── nuvoton/
│   ├── qcom/
│   ├── rockchip/
│   ├── sa1100/
│   ├── sifive/
│   ├── spacemit/
│   ├── starfive/
│   └── tegra/
├── sound/
│   ├── ac97/
│   └── sof/
│       └── ipc4/
├── target/
│   └── iscsi/
├── trace/
│   ├── events/
│   ├── misc/
│   └── stages/
├── uapi/
│   ├── asm-generic/
│   ├── cxl/
│   ├── drm/
│   ├── fwctl/
│   ├── linux/
│   │   ├── android/
│   │   ├── byteorder/
│   │   ├── can/
│   │   ├── cifs/
│   │   ├── counter/
│   │   ├── dvb/
│   │   ├── genwqe/
│   │   ├── hdlc/
│   │   ├── hsi/
│   │   ├── iio/
│   │   ├── io_uring/
│   │   ├── media/
│   │   │   ├── amlogic/
│   │   │   ├── arm/
│   │   │   ├── dreamchip/
│   │   │   ├── raspberrypi/
│   │   │   └── st/
│   │   ├── misc/
│   │   ├── mmc/
│   │   ├── netfilter/
│   │   │   └── ipset/
│   │   ├── netfilter_arp/
│   │   ├── netfilter_bridge/
│   │   ├── netfilter_ipv4/
│   │   ├── netfilter_ipv6/
│   │   ├── nfsd/
│   │   ├── raid/
│   │   ├── sched/
│   │   ├── spi/
│   │   ├── sunrpc/
│   │   ├── surface_aggregator/
│   │   ├── tc_act/
│   │   ├── tc_ematch/
│   │   └── usb/
│   ├── misc/
│   │   └── uacce/
│   ├── mtd/
│   ├── rdma/
│   │   └── hfi/
│   ├── regulator/
│   ├── scsi/
│   │   └── fc/
│   ├── sound/
│   │   ├── intel/
│   │   │   └── avs/
│   │   └── sof/
│   ├── video/
│   └── xen/
├── ufs/
├── vdso/
├── video/
└── xen/
    ├── arm/
    └── interface/
        ├── hvm/
        └── io/
```

## linux-kernel/init/

カーネルの起動エントリポイント。`start_kernel()`を含む`main.c`をはじめとする初期化コードを収録する。CPUがブートローダーからカーネルへ制御を渡した後の最初のC言語コードがここにある。

**兄弟との棲み分け**: `init/`はカーネル初期化の「司令塔」で1回しか実行されない。`kernel/`は起動後に継続して動作するOSコア機能。`usr/`はinitramfsの生成のみ担当。

（サブディレクトリなし）

The `init/` directory contains the kernel initialization subsystem - the critical code that bootstraps the Linux kernel from the moment control is handed over from the bootloader until the first user-space process is started.

### File Organization (MECE Framework)

#### 1. Core Kernel Initialization

The main entry point and fundamental task structures for kernel boot.

##### 1.1 `main.c`

**Purpose:** Primary kernel initialization orchestrator

**Key Functions:**

- `start_kernel()` (line 910) - Main entry point after architecture-specific boot

- Coordinates the entire boot sequence in a specific order:
  - Memory management initialization
  - Interrupt controller setup
  - Scheduler initialization
  - Device driver initialization
  - Filesystem registration
  - User-space transition

**Flow:** Architecture boot → `start_kernel()` → subsystem initialization → first user process

##### 1.2 `init_task.c`

**Purpose:** Defines the initial task (PID 0, the “swapper” process)

**Key Components:**

- `init_task` - The very first task_struct in the system

- `init_signals` - Signal handling structure for init task

- Provides the foundation that all other processes descend from

**Note:** This is not the user-space `init` process (PID 1), but the kernel’s initial task structure

---

#### 2. Root Filesystem Mounting

Code responsible for locating and mounting the root filesystem, which is essential for the system to find and execute user-space programs.

##### 2.1 `do_mounts.c`

**Purpose:** Core root filesystem mounting logic

**Responsibilities:**

- Parse root device specifications (e.g., `/dev/sda1`, `root=UUID=...`)

- Handle various root filesystem types (ext4, NFS, etc.)

- Mount the root filesystem with appropriate flags

- Pivot to the new root

**Key Variables:**

- `ROOT_DEV` - The device number of the root filesystem

- `root_mountflags` - Mount flags (read-only, etc.)

##### 2.2 `do_mounts_rd.c`

**Purpose:** RAM disk support

**Functionality:**

- Loads and manages traditional RAM disks (legacy `/dev/ram`)

- `rd_load_disk()` - Loads image into RAM disk

- `rd_load_image()` - Creates block device from RAM disk image

**Note:** Different from initramfs; this is the older RAM disk mechanism

##### 2.3 `do_mounts_initrd.c`

**Purpose:** Initial RAM disk (initrd) support

**Functionality:**

- Handles initrd-style initial RAM disks

- `initrd_load()` - Loads and prepares initrd

- Allows two-stage boot: temporary initrd root → final root filesystem

- Supports legacy initrd format (compressed filesystem image)

**Use Case:** Systems that need drivers loaded before mounting the real root (e.g., RAID, encrypted disks)

##### 2.4 `do_mounts.h`

**Purpose:** Header file for root mounting subsystem

**Contents:**

- Function declarations for mount operations

- Helper macros (`create_dev()`, `init_flush_fput()`)

- Conditional compilation for RAM disk and initrd features

- Shared definitions across do_mounts*.c files

---

#### 3. Initial RAM Filesystem (initramfs)

Modern initial filesystem implementation - a cpio archive unpacked into a tmpfs.

##### 3.1 `initramfs.c`

**Purpose:** Unpack and populate initramfs

**Functionality:**

- Parses cpio archive format embedded in kernel or loaded by bootloader

- Creates files, directories, device nodes, and symlinks

- Supports compression (gzip, bzip2, lzma, xz, lzo, lz4, zstd)

- `xwrite()` - Write extracted files to tmpfs

- Checksum verification for data integrity

**Process Flow:**

1. Locate initramfs archive

1. Decompress if needed

1. Parse cpio format

1. Create filesystem entries

1. Verify checksum (if present)

##### 3.2 `noinitramfs.c`

**Purpose:** Minimal default rootfs when no initramfs is configured

**Functionality:**

- `default_rootfs()` - Creates a bare-minimum root filesystem:
  - `/dev` directory
  - `/dev/console` character device
  - `/root` directory

- Used when kernel is built without CONFIG_BLK_DEV_INITRD

- Ensures system has basic filesystem structure to boot

##### 3.3 `initramfs_internal.h`

**Purpose:** Internal header for initramfs implementation

**Contents:**

- Private data structures for cpio parsing

- Internal function declarations

- Constants for archive format handling

- Shared between initramfs.c and initramfs_test.c

##### 3.4 `initramfs_test.c`

**Purpose:** Unit tests for initramfs functionality

**Functionality:**

- Kernel self-tests (kunit framework)

- Validates cpio parsing logic

- Tests decompression algorithms

- Ensures initramfs unpacking correctness

**Usage:** Enabled with CONFIG_INITRAMFS_TEST

---

#### 4. System Calibration & Timing

##### 4.1 `calibrate.c`

**Purpose:** Delay loop calibration

**Functionality:**

- Calculates “loops per jiffy” (lpj) - timing calibration for busy-wait loops

- `calibrate_delay_direct()` - Measures CPU speed for accurate delays

- Handles timer-based calibration with retry logic for accuracy

- Critical for `udelay()`, `mdelay()` and other timing functions

**Why Needed:** Different CPUs run at different speeds; kernel needs to know how many loop iterations = 1 jiffy

**Boot Parameter:** `lpj=` can override automatic calibration

---

#### 5. Build Information & Versioning

Metadata about the kernel build for identification and debugging.

##### 5.1 `version.c`

**Purpose:** Kernel version and build information

**Provides:**

- `linux_banner` - Kernel version string printed at boot

- `linux_proc_banner` - Format for `/proc/version`

- `init_uts_ns` - UTS namespace with hostname, kernel version, etc.

- Hostname early parameter parsing

- Build salt and LTO information

**Visible At:**

- Boot messages: “Linux version 6.x.x …”

- `/proc/version`

- `uname -a` command

##### 5.2 `version-timestamp.c`

**Purpose:** Build timestamp information

**Note:**

- Generated during build process

- Contains exact compilation date/time

- Included by version.c

- Rebuilt at the final stage to capture actual build time

---

#### 6. Build System Configuration

Files that control how the init subsystem is compiled and configured.

##### 6.1 `Kconfig`

**Purpose:** Kernel configuration options for initialization

**Configuration Areas:**

- Compiler detection (GCC vs Clang versions)

- Assembler and linker tool detection

- Build tool capability testing

- Init subsystem feature flags

- Dependencies and conditional compilation

**Used By:** `make menuconfig`, `make config`, etc.

##### 6.2 `Makefile`

**Purpose:** Build instructions for init/ directory

**Responsibilities:**

- Defines which source files to compile

- Conditional compilation based on .config

- Links object files into built-in.a

- Special handling for version-timestamp.c rebuild

- Dependencies and build order

---

### Boot Sequence Flow

```
Bootloader (GRUB/U-Boot/etc.)
    ↓
Architecture-specific setup (arch/*/kernel/head.S)
    ↓
start_kernel() [main.c]
    ↓
    ├─→ Early initialization (memory, interrupts)
    ├─→ Calibrate delays [calibrate.c]
    ├─→ Initialize subsystems (VFS, drivers, etc.)
    ├─→ Unpack initramfs [initramfs.c or noinitramfs.c]
    ├─→ Mount root filesystem [do_mounts*.c]
    └─→ Start init process (PID 1) - typically /sbin/init or systemd
```

---

### Key Concepts

#### initramfs vs initrd

- **initramfs**: Modern approach - cpio archive unpacked to tmpfs (initramfs.c)

- **initrd**: Legacy approach - block device with filesystem (do_mounts_initrd.c)

- Most modern systems use initramfs

#### Root Mounting Strategies

1. **Direct mount**: Kernel has built-in drivers for root device

1. **initramfs**: Two-stage boot with temporary filesystem

1. **NFS root**: Network-based root filesystem

1. **RAM disk**: Entire root in RAM

#### The init Task (PID 0) vs init Process (PID 1)

- **PID 0** (init_task.c): Kernel’s initial task structure, becomes “swapper/idle”

- **PID 1** (launched by main.c): First user-space process (systemd/init)

---

### Dependencies

The init subsystem depends on:

- Architecture-specific boot code (arch/*/kernel/)

- Memory management (mm/)

- Virtual filesystem layer (fs/)

- Device drivers (drivers/)

- Core kernel utilities (kernel/, lib/)

And is required by:

- All user-space programs (nothing runs without init completing)

- Filesystem mounting (root must be mounted)

- Device initialization (needs init complete)

---

### Debugging Boot Issues

When troubleshooting boot problems, these files are key:

| Issue | Relevant Files | Debug Parameters |
| --- | --- | --- |
| Kernel doesn’t start | main.c | `debug`, `initcall_debug` |
| Root mount fails | do_mounts*.c | `root=`, `rootdelay=` |
| initramfs issues | initramfs.c | `initramfs_async=0` |
| Timing problems | calibrate.c | `lpj=` |
| Can’t find init | main.c | `init=`, `rdinit=` |

---

### Summary Statistics

- **Total Files**: 15

- **Source Files (.c)**: 10

- **Header Files (.h)**: 2

- **Build Files**: 2 (Makefile, Kconfig)

- **Test Files**: 1 (initramfs_test.c)

- **Primary Entry Point**: `start_kernel()` in main.c:910

- **Primary Purpose**: Bootstrap kernel from hardware handoff to user-space execution

### From Power-On to Linux Kernel(silver-lake/tech/`[power-on.md:494](http://power-on.md:494/)`-636 から移行)
## From Power-On to Linux Kernel — Study Notes
---
### Core Insight
> The CPU cannot run the kernel immediately after power-on because the kernel's prerequisites — RAM, clocks, and peripheral controllers — do not yet exist in a usable state. The boot process is the structured solution to this physical constraint.
---
### The Fundamental Paradox
```javascript
To run any program, you need RAM.
To initialize RAM, you need to run a program.
→ Someone has to go first — that is Firmware.
```
---
### Boot Stages
#### Stage 0 — Reset Vector (Hardware-Wired)
- On x86, the CPU's first fetch is hardwired to address `0xFFFFFFF0`
- This address is physically mapped to the **SPI Flash chip** on the motherboard
- There is no software decision here — it is determined by circuit design
- The SPI Flash is the **only readable memory** at this moment
```javascript
Power ON → CPU fetches 0xFFFFFFF0 → SPI Flash → Firmware begins
```
#### Stage 1 — Firmware (UEFI / coreboot)
**Problem to solve:** Hardware is in an undefined, unusable state.
| Task | Detail |
| --- | --- |
| Memory Training | Negotiate voltage and timing with RAM modules |
| Cache-as-RAM (CAR) | Use CPU L2/L3 cache as temporary RAM before real RAM is ready |
| Clock initialization | Bring CPU and bus frequencies to rated speeds |
| PCIe / USB / NVMe init | Make storage and peripherals accessible |
| Boot device selection | Identify where the bootloader lives |
> **Key concept — Cache-as-RAM (CAR):** Before RAM is initialized, firmware uses the CPU's own cache as a temporary execution environment. This is how coreboot executes Memory Training code — a necessary bootstrapping trick.
**Why not skip this with the kernel?**
The kernel is a large program (several MB) that assumes RAM already exists. It cannot initialize the very RAM it depends on.
#### Stage 2 — Bootloader (GRUB, systemd-boot)
**Problem to solve:** The kernel image lives on a filesystem; someone must retrieve it.
- Reads the filesystem (ext4, btrfs, FAT32 on EFI partition — the Linux kernel driver/format name for this is `vfat`, e.g. `mkfs.vfat -F32` when creating the ESP)
- Loads `/boot/vmlinuz` (kernel) and `initramfs` into RAM
- Passes boot parameters to the kernel
- Transfers control
> The bootloader is not strictly mandatory — projects like **LinuxBoot** and **coreboot + Linux payload** eliminate it by handing control directly from firmware to the kernel.
#### Stage 3 — Linux Kernel
**Problem to solve:** Manage hardware resources and provide abstractions for user programs.
- Assumes RAM is available and initialized ← *this is why it cannot come first*
- Initializes drivers, memory management, process scheduler
- Mounts the root filesystem
- Launches `systemd` (PID 1) → user space begins
---
### "Why Not Stream Binary Directly to the CPU?"
This is actually correct thinking — and it is exactly what happens.
**Firmware is that binary.**
| Method | What it is |
| --- | --- |
| SPI Flash | The standard path — firmware binary written to Flash, CPU reads it |
| JTAG | Debug pins; allows injecting instructions directly into CPU — used by hardware engineers and repair technicians |
| SPI Flasher (CH341A etc.) | External programmer that writes binary directly to the Flash chip |
The constraint is not about *whether* to stream a binary — it is about *where the CPU can read from* at power-on. That location is always SPI Flash, because it is the only non-volatile, immediately accessible memory in the system.
---
### Full Picture
```javascript
Power ON
   │
   ▼
SPI Flash → CPU Reset Vector (0xFFFFFFF0)
   │
   ▼
① Firmware (UEFI / coreboot)
   │  · Cache-as-RAM (CAR)
   │  · Memory Training → RAM becomes available
   │  · Hardware initialization
   │
   ▼
② Bootloader (GRUB) — optional in modern designs
   │  · Reads filesystem
   │  · Loads kernel into RAM
   │
   ▼
③ Linux Kernel
   │  · Drivers, scheduler, memory management
   │
   ▼
④ User Space (systemd → applications)
```
---
### Key Projects
| Project | Role |
| --- | --- |
| [coreboot](https://www.coreboot.org/) | Open-source firmware; minimal, fast; uses CAR |
| [EDK2 / tianocore](https://github.com/tianocore/edk2) | Reference UEFI implementation by Intel |
| LinuxBoot | Uses Linux kernel as firmware payload — eliminates GRUB |
| U-Boot | Dominant bootloader in embedded/ARM systems (Raspberry Pi, routers) |
---
### One-Line Summary per Stage
| Stage | One Line |
| --- | --- |
| Reset Vector | CPU is hardwired to read SPI Flash first |
| Firmware | Builds the environment that all subsequent software assumes |
| Bootloader | Finds and delivers the kernel |
| Kernel | Manages everything once the foundation exists |
---
*Notes compiled from self-study session on firmware, SPI, and the x86 boot process.*

### 電源を押してから Linux が立ち上がるまで(silver-lake/tech/`[power-on.md:1](http://power-on.md:1/)`-94 から移行)
## 電源を押してから、Linuxが立ち上がるまで
### 電源を押すと、マザーボードに保管されているファームウェアが立ち上がる。
### ファームウェア(firmware)を起動する
Performs POST (Power-On Self Test): Checks RAM, CPU, keyboard, etc.
Then it looks for a bootable device (like your internal SSD/HDD). -> Once found, it loads the bootloader from that device.
### bootloaderが実行される
> Dual-boot
It decides which OS to load
> Clean-install
load the Linux kernel and initramfs into memory and start it.
It loads the operating system kernel into memory.
Jump to the kernel's entry point — this starts the Linux OS boot process.
### OSが始まる
Windows, macOS, or Linux starts.
OS initializes drivers, system services, and eventually the user interface (e.g., desktop environment or login screen).
(UEFI-based System)
```
1. Power-On and Firmware Initialization (UEFI or BIOS)
When you press the power button, the firmware (UEFI) is the first code that runs. It's stored in non-volatile memory (like flash ROM) on the motherboard.
UEFI performs:
CPU and chipset initialization
DRAM controller setup
Peripheral detection (keyboard, GPU, storage)
POST (Power-On Self-Test)

UEFI scans storage devices for a bootloader (e.g., EFI/BOOT/BOOTX64.EFI).
2. Bootloader Phase (GRUB or systemd-boot)
UEFI loads the first-stage bootloader from the EFI System Partition (ESP).
For GRUB, this means executing grubx64.efi located in /boot/EFI/ or /boot/grub/.
GRUB does:
Reads its config file: /boot/grub/grub.cfg
Lists boot entries (menu interface)
Loads:
vmlinuz-*: the Linux kernel
initramfs-*: the initial RAM-based root filesystem
3. **Kernel Execution**
GRUB places the kernel and initramfs into memory and jumps to the kernel’s entry point.
The kernel decompresses itself and takes over:
Initializes memory management
Enumerates CPUs
Sets up the initial root filesystem from initramfs
Loads essential kernel modules (drivers)
Starts init (PID 1) — the first userspace process
4. initramfs Phase
initramfs is a temporary minimal root filesystem bundled into memory.
Its job:
Detect the root storage device (e.g., /dev/nvme0n1p3)
Mount the real root filesystem (/)
Load storage drivers (e.g., NVMe, LVM, Btrfs)
Handoff to the real root with switch_root
5. Userspace Initialization
After the real root is mounted, the kernel executes /sbin/init (or /lib/systemd/systemd on systemd systems).
This begins:
Mounting other filesystems (/home, /boot, etc.)
Starting services (sshd, NetworkManager, etc.)
Setting up networking
Displaying login screen or GUI

Diagram Summary (UEFI + GRUB + systemd)
[ Power Button ]      ↓[ UEFI Firmware ]      ↓[ /boot/EFI/grubx64.efi ]      ↓[ GRUB loads vmlinuz + initramfs ]      ↓[ Kernel (vmlinuz) executes ]      ↓[ initramfs → detect root FS ]      ↓[ switch_root to real / ]      ↓[ /sbin/init or systemd ]      ↓[ OS boots to login or desktop ]
```

### bootloader(silver-lake/tech/`[bootloader.md](http://bootloader.md/)` から移行)
## bootloader
### (物理的に)どこにあるの？
SSDかUSBのどちらか、が多い。
### どんなプログラムなの？
What the bootloader does after clean install of Arch:
Bootloader (usually GRUB or systemd-boot) is installed on the EFI partition (if you use UEFI).
When you power on:
Firmware (UEFI) loads the bootloader from the EFI partition.
Bootloader loads:
The Linux kernel image (vmlinuz-linux).
The initramfs/initrd image (initramfs-linux.img), which contains essential drivers and tools needed to start up the system before the real root filesystem is mounted.
Bootloader passes control to the kernel, along with kernel parameters.
What happens after the kernel starts:
Kernel initializes hardware and mounts the root filesystem.
Starts the init system (usually systemd on Arch).
The init system continues to boot user-space services and eventually brings you to a login screen or shell.
### どんな種類があるの?
- GRUB (Linux)
- Windows Boot Manager
- rEFInd.
- LILO

### Firmware(silver-lake/tech/`[firmware.md](http://firmware.md/)` から移行)
## Firmware
### Definition
Software that provides low-level control of hardware.
### Phisically where is it?
### What does it look like?
[https://www.coreboot.org/](https://www.coreboot.org/)
[https://github.com/tianocore/edk2](https://github.com/tianocore/edk2)
### What types do it have?
#### UEFI new
#### BIOS old

## linux-kernel/io_uring/

**「I/O」＋「uring」**で、uring は「user-space ring」（ユーザー空間リング） の意味です。ユーザー空間とカーネルが共有するリングバッファを使う、という設計をそのまま名前にしたものです。

io_uring非同期I/Oインターフェースの実装全体。リングバッファを介したシステムコール非同期実行フレームワーク。2019年のLinux 5.1で導入され、現代の高性能I/O基盤となっている。

**兄弟との棲み分け**: `ipc/`はプロセス間通信（SysV IPC）。`io_uring/`はユーザー空間とカーネルの非同期I/O通信。`net/`はネットワーク通信。それぞれ独立したI/Oチャネル。

（サブディレクトリなし）

## linux-kernel/ipc/

System V IPC（プロセス間通信）の実装。共有メモリ（shm）・セマフォ（sem）・メッセージキュー（msg）を3機能とPOSIX MQをここで実装する。

**兄弟との棲み分け**: `ipc/`はSysV/POSIX IPC API（shmget・semop等）。`kernel/`の`futex/`はユーザー空間向けの高速ミューテックス。`net/`はネットワーク越しの通信。役割が異なる。

The `ipc/` (Inter-Process Communication) directory implements mechanisms that allow processes to communicate and synchronize with each other. It provides both **System V IPC** (the traditional Unix IPC mechanisms) and **POSIX message queues** (the more modern standard).

**Total Files:** 13
**Primary Responsibilities:**

- System V message queues (msgget, msgsnd, msgrcv)

- System V semaphores (semget, semop, semctl)

- System V shared memory (shmget, shmat, shmdt)

- POSIX message queues (mq_open, mq_send, mq_receive)

- IPC namespaces for containerization

- Permission and resource limit management

---

### File Organization (MECE Framework)

#### 1. System V IPC Mechanisms

The three classic System V IPC primitives, standardized in the 1980s.

##### 1.1 Message Queues (System V)

**`msg.c`**

- **Purpose:** System V message queue implementation

- **Key Syscalls:**
  - `msgget()` - Create or access a message queue
  - `msgsnd()` - Send message to queue
  - `msgrcv()` - Receive message from queue
  - `msgctl()` - Control operations (IPC_STAT, IPC_SET, IPC_RMID)

- **Features:**
  - FIFO ordering with type-based selection
  - Wake-one semantics for receiving processes
  - Per-namespace limits (MSGMNI, MSGMAX, MSGMNB)

- **Interface:** `/proc/sysvipc/msg`

- **Historical:** Original implementation by Krishna Balasubramanian (1992)

**`msgutil.c`**

- **Purpose:** Message queue utility functions

- **Responsibilities:**
  - Message segment allocation/deallocation
  - Message copying between kernel and user space
  - `init_ipc_ns` initialization (global IPC namespace)
  - Shared utilities for both System V and POSIX message queues

- **Key Data Structures:** `msg_msgseg` - message segment chaining

##### 1.2 Semaphores (System V)

**`sem.c`**

- **Purpose:** System V semaphore arrays implementation

- **Key Syscalls:**
  - `semget()` - Create or access semaphore set
  - `semop()` - Perform operations on semaphores
  - `semtimedop()` - Semaphore operations with timeout
  - `semctl()` - Control operations (GETVAL, SETVAL, IPC_RMID, etc.)

- **Features:**
  - Multiple semaphores per array (semaphore sets)
  - Atomic multi-semaphore operations
  - SEM_UNDO for automatic rollback on process exit
  - Lockless wakeup optimization
  - FIFO ordering for fairness

- **Scalability:** Per-semaphore array locks for SMP performance

- **Limits:** SEMMSL (sems per array), SEMMNS (total sems), SEMOPM (ops per call)

- **Interface:** `/proc/sysvipc/sem`, `/proc/sys/kernel/sem`

- **Historic Notes:** Lockless wakeup added by Manfred Spraul (2003, 2016)

##### 1.3 Shared Memory (System V)

**`shm.c`**

- **Purpose:** System V shared memory implementation

- **Key Syscalls:**
  - `shmget()` - Create or access shared memory segment
  - `shmat()` - Attach shared memory to address space
  - `shmdt()` - Detach shared memory
  - `shmctl()` - Control operations (IPC_STAT, IPC_SET, IPC_RMID, etc.)

- **Implementation:**
  - Uses tmpfs (shmem filesystem) under the hood
  - Memory can be swapped (unlike mmap MAP_LOCKED)
  - Supports huge pages (SHM_HUGETLB flag)

- **Features:**
  - Persistent until explicitly removed (survives process exit)
  - Multiple processes can attach to same segment
  - Copy-on-write not used (true shared memory)

- **Limits:** SHMMAX (max segment size), SHMALL (total pages), SHMMNI (max segments)

- **Interface:** `/proc/sysvipc/shm`, `/proc/sys/kernel/shm*`

- **Historic Notes:** mm functionality moved to mm/shmem.c by Christoph Rohland

---

#### 2. POSIX Message Queues

Modern message queue implementation following POSIX.1-2001 standard.

##### 2.1 POSIX Message Queue Core

**`mqueue.c`**

- **Purpose:** POSIX message queue implementation

- **Key Syscalls:**
  - `mq_open()` - Open/create message queue
  - `mq_send()` - Send message with priority
  - `mq_receive()` - Receive highest priority message
  - `mq_notify()` - Register for asynchronous notification
  - `mq_getsetattr()` - Get/set queue attributes
  - `mq_unlink()` - Remove message queue

- **Differences from System V:**
  - Named queues (filesystem-based, under `/dev/mqueue`)
  - Priority-based ordering (not FIFO)
  - Notification support (signals, threads)
  - Better POSIX compliance
  - File descriptor-based API

- **Implementation:**
  - Virtual filesystem (mqueuefs)
  - Uses kernel timers for timeouts
  - Netlink for async notification

- **Limits:** queues_max, msg_max, msgsize_max (per namespace)

- **Interface:** `/dev/mqueue/`, `/proc/sys/fs/mqueue/*`

**`mq_sysctl.c`**

- **Purpose:** Sysctl interface for POSIX message queues

- **Controls:**
  - `/proc/sys/fs/mqueue/queues_max` - Max number of queues
  - `/proc/sys/fs/mqueue/msg_max` - Max messages per queue
  - `/proc/sys/fs/mqueue/msgsize_max` - Max message size

- **Features:** Per-namespace limits with validation

---

#### 3. Common Infrastructure

Shared code used by all IPC mechanisms.

##### 3.1 Core Utilities

**`util.c`**

- **Purpose:** Common IPC infrastructure and helper functions

- **Key Responsibilities:**
  - IPC ID allocation and management (IDR trees)
  - Permission checking (`ipcperms()`)
  - Locking infrastructure (`ipc_lock_object()`, `ipc_unlock_object()`)
  - IPC object creation and deletion
  - `/proc/sysvipc/*` file operations
  - Auditing support

- **Data Structures:**
  - `kern_ipc_perm` - Common IPC permissions structure
  - `ipc_ids` - ID management per IPC type

- **Locking Scheme:**
  - RCU for lookup
  - Per-object spinlocks for modifications
  - Read-write semaphore for namespace operations

- **Historic Notes:** Contains detailed locking documentation (lines 19-44)

**`util.h`**

- **Purpose:** Internal header for IPC subsystem

- **Contents:**
  - IPC ID composition (index + sequence number)
  - IPCMNI limits and extension mode
  - Helper macros and inline functions
  - Function prototypes for IPC operations

- **IPC ID Format:**
  - Default: 15-bit index + 16-bit sequence (32K objects)
  - Extended: 24-bit index + 7-bit sequence (16M objects)

---

#### 4. Namespace Support

IPC namespaces enable container isolation - each namespace has its own IPC objects.

##### 4.1 Namespace Management

**`namespace.c`**

- **Purpose:** IPC namespace lifecycle management

- **Key Functions:**
  - `create_ipc_ns()` - Create new IPC namespace
  - `free_ipc_ns()` - Destroy IPC namespace
  - `copy_ipcs()` - Copy namespace on clone(CLONE_NEWIPC)

- **Responsibilities:**
  - Initialize per-namespace IPC resources
  - Clean up all IPC objects when namespace destroyed
  - User namespace integration
  - Resource counting (ucounts)

- **Use Cases:**
  - Containers (Docker, LXC, etc.)
  - Sandboxing
  - Multi-tenancy

- **Interface:** `/proc/<pid>/ns/ipc`

---

#### 5. System Call Interface

Entry points for IPC system calls.

##### 5.1 Multiplexed System Call

**`syscall.c`**

- **Purpose:** Legacy multiplexed `ipc()` system call

- **Background:** Old interface that routes all IPC syscalls through one entry point

- **Supported Calls:**
  - SEMOP, SEMGET, SEMCTL, SEMTIMEDOP
  - MSGSND, MSGRCV, MSGGET, MSGCTL
  - SHMAT, SHMDT, SHMGET, SHMCTL

- **Modern Approach:** New architectures use individual syscalls instead

- **Note:** Described as “horribly ugly” in source comments

- **Compatibility:** Required for older userspace (glibc < 2.21)

- **Config:** `__ARCH_WANT_SYS_IPC`

---

#### 6. Compatibility Layer

Support for 32-bit applications on 64-bit kernels.

##### 6.1 32/64-bit Compatibility

**`compat.c`**

- **Purpose:** 32-bit compatibility for System V IPC on 64-bit kernels

- **Challenges:**
  - Structure size differences (padding, alignment)
  - Pointer size differences (4 bytes vs 8 bytes)
  - Time_t size differences (y2038 problem)

- **Key Functions:**
  - `compat_ksys_msgctl()` - 32-bit msgctl
  - `compat_ksys_semctl()` - 32-bit semctl
  - `compat_ksys_shmctl()` - 32-bit shmctl
  - Data structure conversion (ipc64_perm, msqid64_ds, etc.)

- **Architectures:** x86-64, ARM64, PowerPC64, etc.

- **Historical:** Consolidated from multiple arch-specific implementations

---

#### 7. Configuration & Tuning

Runtime configuration and system limits.

##### 7.1 System V IPC Sysctl

**`ipc_sysctl.c`**

- **Purpose:** Sysctl interface for System V IPC

- **Controls:**
  - `/proc/sys/kernel/sem` - Semaphore limits (SEMMSL, SEMMNS, SEMOPM, SEMMNI)
  - `/proc/sys/kernel/msgmni` - Max message queues
  - `/proc/sys/kernel/msgmax` - Max message size
  - `/proc/sys/kernel/msgmnb` - Max bytes in queue
  - `/proc/sys/kernel/shmmni` - Max shared memory segments
  - `/proc/sys/kernel/shmmax` - Max shared memory segment size
  - `/proc/sys/kernel/shmall` - Total shared memory pages
  - `/proc/sys/kernel/shm_rmid_forced` - Force removal of orphaned segments

- **Namespace Aware:** Different limits per IPC namespace

- **Dynamic Tuning:** Auto-scaling for msgmni based on available memory

##### 7.2 POSIX MQ Sysctl

**`mq_sysctl.c`**

- **Purpose:** Sysctl for POSIX message queues (covered in section 2.1)

---

#### 8. Build System

**`Makefile`**

- **Purpose:** Build rules for IPC subsystem

- **Conditional Compilation:**
  - `CONFIG_SYSVIPC` - System V IPC mechanisms
  - `CONFIG_POSIX_MQUEUE` - POSIX message queues
  - `CONFIG_SYSVIPC_SYSCTL` - Sysctl interface
  - `CONFIG_COMPAT` - 32/64-bit compatibility
  - `CONFIG_IPC_NS` - IPC namespaces

- **Objects:** Compiles only enabled features

---

### IPC Mechanism Comparison

#### System V vs POSIX Message Queues

| Feature | System V (msg.c) | POSIX (mqueue.c) |
| --- | --- | --- |
| **Identification** | Numeric key (ftok) | Named path (/dev/mqueue) |
| **API Style** | syscall(msgget, msgsnd, …) | File descriptor (mq_open, mq_send) |
| **Message Order** | FIFO with type selection | Priority-based |
| **Notification** | None (poll/block only) | Signals, threads (mq_notify) |
| **Persistence** | Until IPC_RMID | Until mq_unlink |
| **Standard** | System V (1983) | POSIX.1-2001 |
| **Use in Modern Code** | Legacy, databases | Recommended for new code |

---

### Architecture & Data Flow

#### System V IPC ID Management

```
User Space
    ↓
  key_t (from ftok or IPC_PRIVATE)
    ↓
[Kernel: ipc/util.c]
    ↓
IDR tree lookup/allocation
    ↓
IPC ID (index + sequence number)
    ↓
kern_ipc_perm structure
    ↓
Specific IPC object (msg_queue, sem_array, shmid_kernel)
```

#### Locking Hierarchy (from util.c:19-44)

```
Level 1: rcu_read_lock()
    ↓
Level 2: Lookup IPC object in IDR tree
    ↓
Level 3: Permission checks, auditing
    ↓
Level 4: ipc_lock_object() - per-object spinlock
    ↓
Level 5: Perform operations (send, receive, modify)
    ↓
Level 4: ipc_unlock_object()
    ↓
Level 1: rcu_read_unlock()

Note: ids->rwsem taken for creation, removal, iteration
```

#### Namespace Isolation

```
┌─────────────────────────────────────────┐
│ Host IPC Namespace (init_ipc_ns)       │
│  - System V: msg, sem, shm              │
│  - POSIX: /dev/mqueue                   │
└─────────────────────────────────────────┘
           ↓ unshare(CLONE_NEWIPC)
┌─────────────────────────────────────────┐
│ Container IPC Namespace                 │
│  - Separate IPC objects                 │
│  - Independent limits                   │
│  - Cannot see parent's IPC              │
└─────────────────────────────────────────┘
```

---

### Key Concepts

#### IPC Identifiers

**System V:**

- **key_t:** User-space identifier (from `ftok()` or `IPC_PRIVATE`)

- **IPC ID:** Kernel identifier (returned by msgget/semget/shmget)
  - Combines index (position in array) + sequence number (for reuse detection)
  - Example: ID 32769 = index 1 + sequence 1

**POSIX:**

- **Name:** String path (e.g., `/myqueue`)

- **File Descriptor:** Standard Unix FD interface

#### Permission Model

Both use `struct ipc64_perm`:

- Owner UID/GID

- Creator UID/GID

- Mode bits (rwx for owner/group/other)

- Key value

- Sequence number

#### Resource Limits

**Per-Namespace Limits:**

- Prevent resource exhaustion

- Tunable via sysctl

- Enforced at creation time

**Common Limits:**

- Maximum number of objects (MSGMNI, SEMMNI, SHMMNI)

- Maximum object size (MSGMAX, SHMMAX)

- Total system resources (MSGMNB, SEMMNS, SHMALL)

---

### Common Use Cases

#### System V Shared Memory

- **Databases:** PostgreSQL uses SysV shm for buffer cache

- **Scientific Computing:** Large datasets shared between processes

- **Legacy Applications:** X Window System, older Unix software

#### System V Semaphores

- **Databases:** PostgreSQL, Oracle use semaphores for locking

- **Producer-Consumer:** Classical synchronization problems

- **Resource Pools:** Limit concurrent access to resources

#### System V Message Queues

- **Less Common Today:** Replaced by sockets, pipes, POSIX mq

- **Legacy Systems:** Older Unix daemons and services

#### POSIX Message Queues

- **Real-Time Systems:** Priority-based message delivery

- **Modern IPC:** Preferred over System V for new code

- **Notification:** Async notification via signals

- **Embedded Systems:** Lightweight, standardized

---

### Performance Considerations

#### Optimization Techniques

**Semaphores (sem.c):**

- Per-array locking (not global lock)

- Lockless wakeup path

- RCU for lookup operations

- Cache-line optimization

**Message Queues:**

- Wake-one semantics (prevent thundering herd)

- Per-CPU caching for small messages

- Direct copy avoids extra buffering

**Shared Memory:**

- Zero-copy (direct memory access)

- Can use huge pages for reduced TLB pressure

- Fastest IPC mechanism (no kernel involvement after setup)

#### Performance Comparison

**Fastest to Slowest:**

1. **Shared Memory** - No syscalls after initial setup, direct memory access

1. **Unix Sockets** - Efficient for stream data

1. **Pipes** - Simple, kernel-buffered

1. **Message Queues** - Message boundaries preserved, more overhead

1. **Semaphores** - Synchronization only, not data transfer

---

### Security Considerations

#### Permission Checks

- All operations check IPC permissions

- Uses `ipcperms()` in util.c

- Respects user namespaces

#### Auditing

- IPC operations can be audited (SELinux, AppArmor)

- Audit log includes: operation, object, user, result

#### Namespace Isolation

- Containers cannot access parent’s IPC

- Prevents cross-container interference

- Security boundary for multi-tenancy

#### Vulnerabilities

- **Historic:** Several CVEs related to integer overflows, race conditions

- **Mitigation:** Extensive validation, locking discipline, fuzzing

---

### Debugging & Monitoring

#### Interfaces

**System V:**

- `/proc/sysvipc/msg` - List all message queues

- `/proc/sysvipc/sem` - List all semaphore sets

- `/proc/sysvipc/shm` - List all shared memory segments

- `/proc/sys/kernel/...` - Current limits and settings

**POSIX:**

- `/dev/mqueue/` - Mounted mqueuefs

- `/proc/sys/fs/mqueue/...` - Limits

**Namespace:**

- `/proc/<pid>/ns/ipc` - IPC namespace link

- `lsns -t ipc` - List IPC namespaces

#### Common Issues

| Issue | Diagnosis | Solution |
| --- | --- | --- |
| “No space left on device” | Hit MSGMNI/SEMMNI limit | Increase limit or remove unused objects |
| “Invalid argument” EINVAL | Wrong size, flags, or params | Check syscall arguments |
| “Permission denied” EACCES | Wrong permissions | Check IPC object mode bits |
| Orphaned objects | Process crash without cleanup | Use `ipcs`  • `ipcrm` to clean up |
| Namespace isolation | Container can’t see IPC | Different namespace, by design |

#### Tools

- `ipcs` - Display IPC objects

- `ipcrm` - Remove IPC objects

- `lsipc` - List IPC facilities (modern)

- `strace` - Trace IPC syscalls

- `perf` - Performance analysis of IPC operations

---

### Historical Notes

#### Timeline

- **1983:** System V IPC introduced in Unix System V

- **1992:** Krishna Balasubramanian’s implementation for Linux

- **1999:** Manfred Spraul’s SMP optimizations

- **2001:** POSIX message queues standardized (POSIX.1-2001)

- **2003:** Lockless wakeup for semaphores

- **2006:** IPC namespace support (OpenVZ/Pavel Emelianov)

- **2013:** Better locking (Davidlohr Bueso)

- **2016:** Further wakeup optimizations

#### Evolution

The IPC subsystem has evolved from simple global locks to:

- RCU-based lookups

- Per-object locking

- Lockless fast paths

- Namespace awareness

- NUMA optimizations

Despite being “legacy,” System V IPC is still heavily used by major databases and remains performance-critical code.

---

### Relationship with Other Subsystems

#### Dependencies

- **mm/** - Shared memory uses tmpfs (mm/shmem.c)

- **fs/** - POSIX mq uses virtual filesystem

- **kernel/sysctl.c** - Configuration interface

- **security/** - LSM hooks for access control

- **kernel/nsproxy.c** - Namespace management

- **kernel/audit.c** - IPC operation auditing

#### Alternatives

Modern alternatives to System V IPC:

- **Unix domain sockets** - Stream/datagram communication

- **Pipes/FIFOs** - Simple one-way communication

- **Shared memory (mmap)** - Modern shared memory via `mmap(MAP_SHARED)`

- **Futexes** - Fast user-space locking (for semaphore use cases)

- **eventfd** - Lightweight notification mechanism

---

### Summary Statistics

- **Total Files:** 13

- **Lines of Code:** ~10,000+ (estimated)

- **System Calls Implemented:**
  - System V: 12 syscalls (3 mechanisms × 3-4 calls each)
  - POSIX: 6 syscalls

- **Primary Contributors:**
  - Krishna Balasubramanian (original)
  - Manfred Spraul (optimizations)
  - Pavel Emelianov (namespaces)
  - Davidlohr Bueso (locking improvements)

---

### Further Reading

#### Standards

- **System V IPC:** SVID (System V Interface Definition)

- **POSIX Message Queues:** POSIX.1-2001, IEEE Std 1003.1-2001

#### Man Pages

- `msgget(2)`, `msgsnd(2)`, `msgrcv(2)`, `msgctl(2)`

- `semget(2)`, `semop(2)`, `semctl(2)`

- `shmget(2)`, `shmat(2)`, `shmdt(2)`, `shmctl(2)`

- `mq_open(3)`, `mq_send(3)`, `mq_receive(3)`, `mq_notify(3)`

- `ipcs(1)`, `ipcrm(1)`

#### Kernel Documentation

- `Documentation/admin-guide/sysctl/kernel.rst` - IPC limits

- `Documentation/filesystems/tmpfs.rst` - Shared memory backing store

- Comments in `ipc/util.c` - Locking documentation

---

### Configuration Examples

#### Increase System V Limits

```bash
# Semaphores: SEMMSL SEMMNS SEMOPM SEMMNI
echo "250 32000 100 128" > /proc/sys/kernel/sem

# Message Queues
echo 16 > /proc/sys/kernel/msgmni        # max queues
echo 8192 > /proc/sys/kernel/msgmax      # max msg size
echo 16384 > /proc/sys/kernel/msgmnb     # max bytes per queue

# Shared Memory
echo 18446744073692774399 > /proc/sys/kernel/shmmax  # max segment
echo 4294967296 > /proc/sys/kernel/shmall            # total pages
echo 4096 > /proc/sys/kernel/shmmni                  # max segments
```

#### POSIX Message Queue Limits

```bash
echo 256 > /proc/sys/fs/mqueue/queues_max    # max queues
echo 10 > /proc/sys/fs/mqueue/msg_max        # msgs per queue
echo 8192 > /proc/sys/fs/mqueue/msgsize_max  # max msg size
```

---

### Conclusion

The `ipc/` directory implements critical inter-process communication primitives that have been part of Unix for decades. While System V IPC is considered “legacy,” it remains essential for major applications (especially databases). POSIX message queues provide a more modern, standardized alternative. The subsystem is highly optimized for performance, supports containerization via namespaces, and continues to be actively maintained despite its age.

（サブディレクトリなし）

## linux-kernel/kernel/

---

### Overview

The `kernel/` directory contains the **core kernel functionality** - the fundamental building blocks that make Linux work. This is the heart of the operating system, implementing process management, scheduling, signals, system calls, locking, timers, and much more.

**Total Root-Level Files:** 116 (C and H files)
**Subdirectories:** 21 major subsystems


**Primary Responsibilities:**

- Process lifecycle (creation, execution, termination)

- Signal handling

- System call infrastructure

- Scheduling and task management (sched/)

- Time management (time/)

- Interrupt handling (irq/)

- Locking primitives (locking/)

- Resource management and accounting

- Namespace and container support

- Security and capabilities

- Debugging and tracing infrastructure

### File Organization (MECE Framework)

#### 1. Process & Task Management

The fundamental operations for creating, managing, and terminating processes.

##### 1.1 Process Lifecycle
**`fork.c`**

- **Purpose:** Process creation via fork(), vfork(), clone()

- **Key Functions:**
  - `_do_fork()` / `kernel_clone()` - Create new process
  - `copy_process()` - Duplicate task_struct and resources
  - `copy_mm()`, `copy_files()`, `copy_sighand()` - Resource duplication

- **Features:**
  - Copy-on-write for memory efficiency
  - Clone flags for fine-grained control (CLONE_VM, CLONE_FILES, etc.)
  - Thread creation support
  - Namespace duplication/sharing

- **Historic:** Original by Linus Torvalds (1991-1992)

**`exit.c`**

- **Purpose:** Process termination

- **Key Functions:**
  - `do_exit()` - Main exit path
  - `do_group_exit()` - Exit entire thread group
  - `release_task()` - Final cleanup after exit
  - `wait_task_zombie()` - Parent reaping child

- **Responsibilities:**
  - Resource cleanup (files, memory, signals)
  - Notify parent (SIGCHLD)
  - Reparent children to init
  - Accounting and statistics collection

- **Exit Codes:** Normal exit, signals, core dumps

**`exit.h`**

- **Purpose:** Internal header for exit path

**`exec_domain.c`**

- **Purpose:** Execution domain support (personality)

- **Use Case:** Binary compatibility (run different Unix binaries)

- **Note:** Mostly obsolete, personalities handled differently now

##### 1.2 Process Identifiers

**`pid.c`**

- **Purpose:** Process ID (PID) allocation and management

- **Data Structures:**
  - `struct pid` - Kernel PID structure
  - `struct upid` - Per-namespace PID
  - PID hash table for fast lookup

- **Features:**
  - PID namespaces support
  - PID types: PIDTYPE_PID, PIDTYPE_TGID, PIDTYPE_PGID, PIDTYPE_SID
  - Efficient PID allocation(IDR-based)

**`pid_namespace.c`**

- **Purpose:** PID namespace implementation

- **Features:**
  - Isolated PID spaces for containers
  - Each namespace has its own init (PID 1)
  - Hierarchical structure
  - Prevent PID visibility across containers

**`pid_sysctl.h`**

- **Purpose:** Sysctl interface for PID limits

##### 1.3 Kernel Threads

**`kthread.c`**

- **Purpose:** Kernel thread creation and management

- **Functions:**
  - `kthread_create()` - Create kernel thread
  - `kthread_run()` - Create and wake kernel thread
  - `kthread_stop()` - Stop kernel thread
  - `kthread_bind()` - Bind to specific CPU

- **Use Cases:** Background kernel work (kswapd, ksoftirqd, kworker, etc.)

**`vhost_task.c`**

- **Purpose:** Special tasks for vhost (virtio host) drivers

- **Use Case:** Virtualization I/O processing

#### 2. Signal Handling

POSIX and Unix signal implementation.
**`signal.c`**

- **Purpose:** Signal delivery and handling

- **Key Functions:**
  - `send_signal()` - Send signal to process
  - `do_signal()` - Handle pending signals
  - `get_signal()` - Dequeue signal for handling
  - `sigqueue()`, `kill()`, `tkill()` syscalls

- **Features:**
  - Real-time signals (SIGRTMIN-SIGRTMAX)
  - Signal queuing for reliable delivery
  - Sigaction, sigprocmask, sigsuspend
  - Coredump on fatal signals

- **Standards:** POSIX.1-2001 signals

#### 3. System Call Infrastructure

Entry points and system call handling.

**`sys.c`**

- **Purpose:** Miscellaneous system calls

- **Syscalls Implemented:**
  - `getpid()`, `getppid()`, `getuid()`, `getgid()`
  - `setuid()`, `setgid()`, `setgroups()`
  - `setsid()`, `setpgid()`
  - `prctl()` - Process control
  - `reboot()` - System reboot/shutdown
  - `sethostname()`, `setdomainname()`
  - Resource limits (`getrlimit()`, `setrlimit()`)

- **Note:** Collection of fundamental but diverse syscalls

**`sys_ni.c`**

- **Purpose:** Not-implemented syscall stubs

- **Function:** Returns -ENOSYS for disabled/unimplemented syscalls

- **Use Case:** CONFIG options can disable syscalls at compile time

**`compat.c`**

- **Purpose:** 32-bit compatibility for core syscalls

- **Support:** Running 32-bit apps on 64-bit kernels

**`uid16.c`**** / ****`uid16.h`**

- **Purpose:** Legacy 16-bit UID/GID syscalls

- **Background:** Old Unix used 16-bit UIDs (0-65535)

- **Modern:** Now uses 32-bit UIDs

#### 4. Credentials & Capabilities

Security credentials and privilege management.

##### 4.1 Credentials

**`cred.c`**

- **Purpose:** Credential management (UIDs, GIDs, capabilities)

- **Data Structure:** `struct cred`

- **Functions:**
  - `prepare_creds()` - Prepare new credentials
  - `commit_creds()` - Atomically switch credentials
  - `override_creds()` - Temporarily change credentials

- **Use Cases:** setuid executables, capability changes, namespace operations

**`groups.c`**

- **Purpose:** Supplementary group management

- **Syscalls:** `getgroups()`, `setgroups()`

- **Limits:** NGROUPS_MAX (65536)

**`user.c`**

- **Purpose:** Per-user resource accounting

- **Tracks:** Process limits, file limits per UID

- **Data Structure:** `struct user_struct`

##### 4.2 Capabilities

**`capability.c`**

- **Purpose:** POSIX capabilities implementation

- **Capabilities:** Fine-grained privileges (CAP_NET_ADMIN, CAP_SYS_ADMIN, etc.)

- **Syscalls:** `capget()`, `capset()`

- **Security:** Replace all-or-nothing root privilege model
#### 5. Namespaces & Containers

Isolation primitives for containers.

**`nsproxy.c`**

- **Purpose:** Namespace proxy structure

- **Data Structure:** `struct nsproxy` - holds pointers to all namespaces

- **Namespaces:**
  - UTS (hostname)
  - IPC (System V IPC, POSIX mq)
  - MNT (mount points)
  - PID (process IDs)
  - NET (network stack)
  - USER (UIDs/GIDs)
  - CGROUP (cgroup hierarchies)
  - TIME (clocks)

- **Functions:** `create_new_namespaces()`, `copy_namespaces()`

**`nscommon.c`**

- **Purpose:** Common namespace operations

- **Interface:** `/proc/<pid>/ns/*` files

**`nstree.c`**

- **Purpose:** Namespace tree management

- **Feature:** Hierarchical namespace relationships

**`user_namespace.c`**

- **Purpose:** User namespace implementation

- **Features:**
  - UID/GID remapping
  - Nested user namespaces
  - Capability isolation

- **Security:** Allows unprivileged containers

**`utsname.c`**

- **Purpose:** UTS namespace (hostname, domain name)

- **Syscalls:** `uname()`, `sethostname()`, `setdomainname()`

- **Data:** kernel version, hostname, OS release

**`utsname_sysctl.c`**

- **Purpose:** Sysctl interface for UTS namespace

**`ucount.c`**

- **Purpose:** Per-namespace resource limits

- **Counts:** Processes, files, namespaces per user namespace

#### 6. Workqueues & Async Execution

Deferred work execution infrastructure.

**`workqueue.c`**

- **Purpose:** Workqueue implementation

- **Key Concepts:**
  - Work items: tasks to be executed
  - Worker threads: kworker threads
  - Worker pools: per-CPU and unbound

- **Functions:**
  - `queue_work()` - Schedule work
  - `flush_work()` - Wait for work completion
  - `create_workqueue()` - Create dedicated workqueue

- **Use Cases:** Device drivers, filesystem writeback, network stack

- **Optimization:** CPU-local and NUMA-aware work distribution

**`workqueue_internal.h`**

- **Purpose:** Internal workqueue definitions

**`async.c`**

- **Purpose:** Asynchronous function call framework

- **Use Case:** Parallel device probing during boot

- **Functions:** `async_schedule()`, `async_synchronize_full()`

**`task_work.c`**

- **Purpose:** Execute work in task context before returning to userspace

- **Use Cases:** File cleanup, signal handling, io_uring

#### 7. SMP & CPU Management

Multi-processor support and CPU hotplug.

##### 7.1 SMP Core

**`smp.c`**

- **Purpose:** Symmetric Multi-Processing core functions

- **Key Functions:**
  - `smp_call_function()` - Execute function on all CPUs
  - `smp_call_function_single()` - Execute on one CPU
  - `on_each_cpu()` - Run function on each CPU

- **Use Cases:** TLB flushes, cache operations, cross-CPU notifications

- **Mechanism:** Inter-Processor Interrupts (IPIs)

**`smpboot.c`**** / ****`smpboot.h`**

- **Purpose:** SMP boot infrastructure

- **Functions:** Bring up secondary CPUs during boot

- **Responsibilities:** Per-CPU thread management (ksoftirqd, kworker, etc.)

**`up.c`**

- **Purpose:** Uniprocessor (single CPU) stubs

- **Note:** Provides no-op versions of SMP functions for UP builds

**`stop_machine.c`**

- **Purpose:** Stop all CPUs for critical operations

- **Use Cases:** Live kernel patching, module loading, CPU hotplug

- **Mechanism:** Stops all CPUs in known state for safe updates

##### 7.2 CPU Hotplug

**`cpu.c`**

- **Purpose:** CPU hotplug and CPU state management

- **Operations:**
  - `cpu_up()` - Bring CPU online
  - `cpu_down()` - Take CPU offline
  - CPU state machine

- **Use Cases:** Power management, virtualization, server maintenance

- **Interface:** `/sys/devices/system/cpu/cpu*/online`

**`cpu_pm.c`**

- **Purpose:** CPU power management notifiers

- **Use Case:** Notify drivers before/after CPU suspend/resume

#### 8. Soft IRQs & Deferred Work

Bottom-half interrupt handling.

**`softirq.c`**

- **Purpose:** Software interrupt (softirq) mechanism

- **Softirqs:**
  - HI_SOFTIRQ, TIMER_SOFTIRQ - High priority timer
  - NET_TX_SOFTIRQ, NET_RX_SOFTIRQ - Networking
  - BLOCK_SOFTIRQ - Block layer
  - TASKLET_SOFTIRQ - Tasklets
  - SCHED_SOFTIRQ - Scheduler
  - RCU_SOFTIRQ - RCU callbacks

- **Functions:**
  - `raise_softirq()` - Trigger softirq
  - `ksoftirqd` - Kernel thread for servicing softirqs

- **Purpose:** Defer work from hard IRQ context

**`irq_work.c`**

- **Purpose:** Execute work in hard IRQ context

- **Use Cases:** NMI-safe work queuing, perf events

- **Difference from softirq:** Can be called from NMI context

#### 9. Debugging & Diagnostics

##### 9.1 Kernel Symbols

**`kallsyms.c`**

- **Purpose:** Kernel symbol table for debugging

- **Provides:** Symbol name ↔︎ address mapping

- **Functions:**
  - `kallsyms_lookup_name()` - Get address from name
  - `kallsyms_lookup()` - Get name from address

- **Users:** Oops reports, stack traces, kprobes, BPF

- **Interface:** `/proc/kallsyms`

**`kallsyms_internal.h`**** / ****`kallsyms_selftest.c`**** / ****`kallsyms_selftest.h`**

- **Purpose:** Internal kallsyms infrastructure and self-tests

**`ksyms_common.c`**

- **Purpose:** Common symbol export code

##### 9.2 Stack Traces

**`stacktrace.c`**

- **Purpose:** Stack trace capture and printing

- **Functions:**
  - `dump_stack()` - Print current stack
  - `save_stack_trace()` - Capture stack trace

- **Users:** Lockdep, memory leak detection, debugging

**`backtracetest.c`**

- **Purpose:** Self-test for stack unwinding

##### 9.3 Dynamic Instrumentation

**`kprobes.c`**

- **Purpose:** Kernel probes - dynamic instrumentation

- **Features:**
  - Insert breakpoints at any kernel instruction
  - Pre/post handlers for instrumentation
  - No recompilation needed

- **Use Cases:** Debugging, tracing (ftrace, SystemTap, BPF)

**`jump_label.c`**

- **Purpose:** Static key / jump label optimization

- **Benefit:** Zero-cost disabled tracepoints

- **Mechanism:** Runtime code patching

**`static_call.c`**** / ****`static_call_inline.c`**

- **Purpose:** Static call optimization

- **Benefit:** Indirect calls replaced with direct calls via patching

##### 9.4 Code Coverage

**`kcov.c`**

- **Purpose:** Kernel code coverage for fuzzing

- **Use Case:** Syzkaller fuzzer, test coverage analysis

- **Mechanism:** Compiler instrumentation

##### 9.5 Watchdogs

**`watchdog.c`**

- **Purpose:** Softlockup and hardlockup detector

- **Detects:**
  - Softlockup: CPU stuck with preemption disabled
  - Hardlockup: CPU stuck with interrupts disabled

- **Action:** Prints stack trace, optionally panics

**`watchdog_buddy.c`**

- **Purpose:** Buddy watchdog support

**`watchdog_perf.c`**

- **Purpose:** Perf-based hardlockup detector

**`hung_task.c`**

- **Purpose:** Detect tasks stuck in D state (uninterruptible sleep)

- **Timeout:** Default 120 seconds

- **Output:** Stack trace of hung task

#### 10. Crash Handling & Core Dumps

##### 10.1 Panic & Reboot

**`panic.c`**

- **Purpose:** Kernel panic handler

- **Functions:**
  - `panic()` - Fatal kernel error
  - `oops_enter()` / `oops_exit()` - Oops handling

- **Actions:**
  - Print panic message
  - Call notifier chain
  - Sync disks
  - Reboot/halt system

**`reboot.c`**

- **Purpose:** System reboot and shutdown

- **Syscalls:** `reboot()` with various commands

- **Methods:**
  - RESTART, HALT, POWER_OFF
  - Emergency sync and remount
  - Notifier chain for drivers

##### 10.2 Kexec (Fast Reboot)

**`kexec.c`**

- **Purpose:** Kexec syscall interface

**`kexec_core.c`**

- **Purpose:** Core kexec functionality

- **Feature:** Load and boot new kernel without BIOS/firmware

- **Use Cases:** Fast reboot, kdump crash kernel

**`kexec_file.c`**

- **Purpose:** File-based kexec (load kernel from file descriptor)

**`kexec_elf.c`**

- **Purpose:** ELF kernel image support for kexec

**`kexec_internal.h`**

- **Purpose:** Internal kexec definitions

**`kexec_handover.c`**

- **Purpose:** Handover protocol between kernels

##### 10.3 Crash Dumps

**`crash_core.c`**

- **Purpose:** Core crash dump functionality

- **Feature:** Capture kernel state on crash

**`crash_reserve.c`**

- **Purpose:** Reserve memory for crash kernel

**`crash_dump_dm_crypt.c`**

- **Purpose:** dm-crypt support in crash dumps

**`crash_core_test.c`**

- **Purpose:** Crash core self-tests

**`elfcorehdr.c`**

- **Purpose:** ELF core header for crash dumps

**`vmcore_info.c`**

- **Purpose:** Export kernel structures to crash dump tools

- **Use Case:** Allows crash(8) and makedumpfile to parse dumps

#### 11. Profiling & Performance

**`profile.c`**

- **Purpose:** Simple kernel profiling

- **Mechanism:** Timer-based sampling

- **Interface:** `/proc/profile`

- **Note:** Largely superseded by perf

**`latencytop.c`**

- **Purpose:** Latency tracking for applications

- **Shows:** What causes delays in applications

- **Interface:** `/proc/<pid>/latency`

**`relay.c`**

- **Purpose:** Relay filesystem for high-speed data relay

- **Use Cases:** Tracing, logging from kernel to userspace

- **Features:** Efficient per-CPU buffers, zero-copy

**`taskstats.c`**

- **Purpose:** Export per-task statistics

- **Interface:** Netlink socket

- **Metrics:** CPU time, I/O delays, page faults

- **Users:** `iotop`, delay accounting tools

**`tsacct.c`**

- **Purpose:** Task accounting (time, memory usage)

**`delayacct.c`**

- **Purpose:** Delay accounting

- **Tracks:** Time waiting for CPU, I/O, memory, swap

#### 12. Accounting & Resource Limits

**`acct.c`**

- **Purpose:** Process accounting (BSD-style)

- **Feature:** Log process exit statistics to file

- **Syscall:** `acct()`

- **Output:** Binary accounting file

- **Users:** Billing, auditing systems

**`resource.c`**

- **Purpose:** Resource limit management

- **Syscalls:** `getrlimit()`, `setrlimit()`, `prlimit()`

- **Limits:** RLIMIT_CPU, RLIMIT_DATA, RLIMIT_NOFILE, etc.

- **Enforcement:** Per-process limits

**`resource_kunit.c`**

- **Purpose:** Resource management unit tests

#### 13. Auditing

Security auditing framework.

**`audit.c`**

- **Purpose:** Core audit framework

- **Features:**
  - Log security-relevant events
  - Syscall auditing
  - SELinux integration

- **Interface:** Netlink socket to auditd

**`auditsc.c`**

- **Purpose:** Syscall auditing

- **Logs:** Syscall arguments, return values, context

**`auditfilter.c`**

- **Purpose:** Audit rule filtering

**`audit_tree.c`**

- **Purpose:** Filesystem tree watch support

- **Feature:** Audit events on filesystem subtrees

**`audit_watch.c`**

- **Purpose:** Watch individual files/directories

**`audit_fsnotify.c`**

- **Purpose:** fsnotify backend for audit

**`audit.h`**

- **Purpose:** Internal audit definitions

#### 14. Tracing Infrastructure

**`tracepoint.c`**

- **Purpose:** Tracepoint infrastructure

- **Feature:** Static instrumentation points in kernel

- **Users:** ftrace, perf, eBPF, LTTng

- **Benefits:** Low overhead when disabled

**`watch_queue.c`**

- **Purpose:** Watch queue for notifications

- **Use Cases:** Keyrings, mount topology changes

#### 15. Locking & Synchronization Helpers

**`freezer.c`**

- **Purpose:** Process freezer for suspend/hibernate

- **Functions:**
  - `freeze_processes()` - Freeze all user processes
  - `thaw_processes()` - Resume frozen processes

- **Use Cases:** Suspend, container checkpoint/restore

#### 16. Ptrace & Debugging

**`ptrace.c`**

- **Purpose:** Process tracing and debugging

- **Syscall:** `ptrace()`

- **Features:**
  - Read/write process memory and registers
  - Single-step execution
  - Syscall tracing
  - Signal injection

- **Users:** gdb, strace, debuggers

**`regset.c`**

- **Purpose:** Register set handling for ptrace

- **Abstraction:** Architecture-independent register access

**`seccomp.c`**

- **Purpose:** Secure computing mode

- **Features:**
  - Syscall filtering (BPF-based)
  - Sandboxing applications
  - SECCOMP_MODE_STRICT, SECCOMP_MODE_FILTER

- **Users:** Chrome, systemd, container runtimes

#### 17. Parameters & Configuration

**`params.c`**

- **Purpose:** Module and kernel parameter parsing

- **Mechanism:** `__setup()`, `module_param()`

- **Interface:** `/sys/module/*/parameters/`

**`sysctl.c`**

- **Purpose:** Sysctl framework

- **Interface:** `/proc/sys/*`

- **Functions:** Register, unregister sysctl tables

- **Examples:** `vm.swappiness`, `kernel.pid_max`

**`sysctl-test.c`**

- **Purpose:** Sysctl unit tests

**`configs.c`**

- **Purpose:** Export kernel config via `/proc/config.gz`

- **Useful:** Verify running kernel configuration

**`kheaders.c`**

- **Purpose:** Export kernel headers via `/sys/kernel/kheaders.tar.xz`

- **Use Case:** Build kernel modules without separate headers package

#### 18. SysFS Interface

**`ksysfs.c`**

- **Purpose:** Core kernel sysfs files

- **Exports:** `/sys/kernel/*` entries

- **Examples:** `/sys/kernel/vmcoreinfo`, `/sys/kernel/kexec_*`

#### 19. User Mode Helpers

**`umh.c`**

- **Purpose:** User-mode helper execution

- **Functions:**
  - `call_usermodehelper()` - Execute userspace program from kernel

- **Use Cases:** Module loading (modprobe), coredump piping, hotplug events

- **Security:** Controlled execution of userspace from kernel

#### 20. Miscellaneous Core Functions

##### 20.1 Context Tracking

**`context_tracking.c`**

- **Purpose:** Track kernel/user context transitions

- **Use Cases:** RCU, full nohz (tickless kernel)

##### 20.2 Exception Tables

**`extable.c`**

- **Purpose:** Exception table management

- **Feature:** Safe kernel access to user memory

- **Mechanism:** Fixups for page faults during user access

##### 20.3 Comparison

**`kcmp.c`**

- **Purpose:** Compare kernel resources between processes

- **Syscall:** `kcmp()`

- **Use Cases:** CRIU (checkpoint/restore), container migration

- **Compares:** Files, VMs, file systems, sighand, io

##### 20.4 Restartable Sequences

**`rseq.c`**

- **Purpose:** Restartable sequences

- **Feature:** Per-CPU operations for userspace

- **Use Cases:** Fast userspace per-CPU data, locking

##### 20.5 Notifiers

**`notifier.c`**

- **Purpose:** Notifier chain infrastructure

- **Pattern:** Observer pattern for kernel events

- **Types:** Blocking, atomic, raw notifiers

- **Use Cases:** CPU hotplug, memory hotplug, panic notifiers

##### 20.6 Range Management

**`range.c`**

- **Purpose:** Integer range operations

- **Use Cases:** Resource allocation, MTRR management

##### 20.7 Parallel Algorithms

**`padata.c`**

- **Purpose:** Parallel algorithm framework

- **Use Cases:** IPsec packet encryption, padata_do_parallel()

##### 20.8 DMA

**`dma.c`**

- **Purpose:** Legacy ISA DMA support

- **Note:** For old hardware (8237 DMA controller)

##### 20.9 I/O Memory

**`iomem.c`**

- **Purpose:** I/O memory resource management

- **Interface:** `/proc/iomem`

##### 20.10 CFI

**`cfi.c`**

- **Purpose:** Control Flow Integrity support

- **Security:** Prevent control-flow hijacking attacks

##### 20.11 Shadow Call Stack

**`scs.c`**

- **Purpose:** Shadow call stack for ARM64

- **Security:** Protect return addresses from stack overflow

##### 20.12 Stack Erasing

**`kstack_erase.c`**

- **Purpose:** Erase kernel stack on syscall return

- **Security:** Prevent kernel stack leaks (Stackleak)

##### 20.13 User Return Notifier

**`user-return-notifier.c`**

- **Purpose:** Execute code when returning to userspace

- **Use Case:** KVM uses this for MSR switching

##### 20.14 Bounds

**`bounds.c`**

- **Purpose:** Generate header with structure size constants

- **Build:** Used to create `include/generated/bounds.h`

##### 20.15 Module Signature

**`module_signature.c`**

- **Purpose:** Module signature checking infrastructure

- **Security:** Verify cryptographic signatures on modules

#### 21. Testing & Fault Injection

**`fail_function.c`**

- **Purpose:** Function-level fault injection

- **Testing:** Simulate function failures for testing

**`torture.c`**

- **Purpose:** Torture test framework

- **Use Cases:** RCU torture test, lock torture test

**`scftorture.c`**

- **Purpose:** SMP call function torture test

- **Tests:** `smp_call_function()` reliability under stress

#### 22. Build System

**`Makefile`**

- **Purpose:** Build rules for kernel/ directory

- **Complex:** Conditional compilation for many features

- **Subdirectories:** Recursively builds sched/, time/, irq/, etc.

### Major Subdirectories (Brief Overview)

The kernel/ directory contains 21 major subsystems as subdirectories:

#### Core Subsystems

**`sched/`** - Process Scheduler

- CPU scheduling algorithms (CFS, RT, deadline)

- Load balancing

- Core scheduling

**`time/`** - Time Management

- Timers, clocksources, clockevents

- Timekeeping, tick handling

- NOHZ (tickless kernel)

**`locking/`** - Locking Primitives

- Mutexes, semaphores, spinlocks

- Lockdep (lock validator)

- Futexes, rwsems

**`irq/`** - Interrupt Management

- IRQ handling framework

- IRQ chips, domains

- MSI/MSI-X support

**`rcu/`** - Read-Copy-Update

- RCU synchronization primitive

- RCU variants (tree RCU, tiny RCU)

- RCU grace period management

#### Advanced Features

**`bpf/`** - Berkeley Packet Filter

- eBPF virtual machine

- BPF program loading and verification

- BPF maps, helpers

**`trace/`** - Tracing Framework

- Ftrace infrastructure

- Event tracing

- Function tracing, stack tracing

**`events/`** - Performance Events (perf)

- perf_event subsystem

- Hardware performance counters

- Software events

**`module/`** - Module Loading

- Dynamic module loading

- Symbol resolution

- Module signing

**`printk/`** - Kernel Logging

- Kernel message buffer (dmesg)

- Log levels

- Console drivers

**`power/`** - Power Management

- Suspend, hibernate

- CPU idle states

- Wake sources

**`cgroup/`** - Control Groups

- Resource controllers

- Cgroup v1 and v2

- CPU, memory, I/O controllers

**`futex/`** - Fast Userspace Mutexes

- Futex implementation

- PI (priority inheritance) futexes

- Robust futexes

**`livepatch/`** - Live Kernel Patching

- Apply patches without reboot

- Consistency model

- Transition states

**`dma/`** - DMA Mapping

- DMA API implementation

- Coherent DMA

- Contiguous memory allocation

#### Debugging & Testing

**`debug/`** - Kernel Debugger

- KGDB (kernel GDB)

- KDB (kernel debugger)

**`gcov/`** - Code Coverage

- GCC coverage support

- Coverage data export

**`kcsan/`** - Data Race Detector

- Kernel Concurrency Sanitizer

- Detect data races

**`unwind/`** - Stack Unwinding

- Architecture-independent unwinding

- DWARF unwinder

#### Configuration

**`entry/`** - Kernel Entry

- Common kernel entry code

- Syscall entry/exit

**`configs/`** - Kernel Configurations

- Tiny.config for minimal kernels

### Architecture Overview

#### Process Creation Flow

```
userspace: fork()
    ↓
[entry/syscalls.h] SYSCALL_DEFINE0(fork)
    ↓
[kernel/fork.c] kernel_clone()
    ↓
[kernel/fork.c] copy_process()
    ↓
├─ copy_mm() - Duplicate memory (COW)
├─ copy_files() - Duplicate file descriptors
├─ copy_fs() - Duplicate filesystem info
├─ copy_sighand() - Duplicate signal handlers
├─ copy_signal() - Duplicate signal state
├─ copy_io() - Duplicate I/O context
├─ copy_namespaces() - Clone/share namespaces
└─ sched_fork() - Initialize scheduling
    ↓
[sched/core.c] wake_up_new_task()
    ↓
Return PID to userspace
```

#### Signal Delivery Flow

```
[anywhere] send_signal() / kill()
    ↓
[kernel/signal.c] __send_signal()
    ↓
Add to signal queue (sigpending)
    ↓
Set TIF_SIGPENDING flag
    ↓
[entry/common.c] Exit to userspace
    ↓
Check TIF_SIGPENDING
    ↓
[kernel/signal.c] do_signal()
    ↓
[kernel/signal.c] get_signal()
    ↓
Dequeue signal
    ↓
[arch/*/signal.c] Handle signal
    ↓
Execute signal handler (userspace)
```

#### Workqueue Mechanism

```
Driver: queue_work(wq, &work)
    ↓
[kernel/workqueue.c] Add work to queue
    ↓
Wake worker thread (kworker)
    ↓
[kernel/workqueue.c] worker_thread()
    ↓
Dequeue work item
    ↓
Execute work->func()
```

---

### Key Concepts

#### Task States

- **TASK_RUNNING** - Executing or ready to execute

- **TASK_INTERRUPTIBLE** - Sleeping, woken by signals

- **TASK_UNINTERRUPTIBLE** - Sleeping, not woken by signals (D state)

- **TASK_STOPPED** - Stopped by job control

- **TASK_ZOMBIE** - Terminated, awaiting parent to reap

- **EXIT_DEAD** - Final state, being released

#### Clone Flags

- **CLONE_VM** - Share address space (threads)

- **CLONE_FS** - Share filesystem information

- **CLONE_FILES** - Share file descriptor table

- **CLONE_SIGHAND** - Share signal handlers

- **CLONE_THREAD** - Part of same thread group

- **CLONE_NEWNS** - Create new namespace

- **CLONE_NEWPID** - Create new PID namespace

#### Namespaces

- **UTS** - Hostname and domain name

- **IPC** - System V IPC, POSIX message queues

- **MNT** - Mount points

- **PID** - Process IDs

- **NET** - Network devices, stacks, ports

- **USER** - User and group IDs

- **CGROUP** - Cgroup root directory

- **TIME** - Boot time, monotonic time

#### Capabilities (Examples)

- **CAP_CHOWN** - Change file ownership

- **CAP_DAC_OVERRIDE** - Bypass file permissions

- **CAP_NET_ADMIN** - Network administration

- **CAP_SYS_ADMIN** - Catch-all admin capability

- **CAP_SYS_BOOT** - Reboot system

- **CAP_SYS_MODULE** - Load kernel modules

---

### Performance-Critical Paths

#### Hot Paths

1. **System call entry/exit** (entry/)

1. **Signal checking** (kernel/signal.c)

1. **Scheduler** (kernel/sched/)

1. **Timer interrupts** (kernel/time/)

1. **Softirq processing** (kernel/softirq.c)

#### Optimization Techniques

- **RCU** - Lock-free reads

- **Per-CPU variables** - Eliminate cache bouncing

- **Static branches** - Zero-cost disabled features (jump_label.c)

- **Lockless algorithms** - Atomic operations, compare-exchange

---

### Common Issues & Debugging

#### Kernel Panics

- **Check:** `dmesg` or console output

- **Tools:** `crash`, `gdb` on vmcore

- **Info:** Stack trace, register dump in panic message

#### Process Stuck in D State

- **Detector:** `hung_task.c`

- **Cause:** Usually I/O driver bug or filesystem issue

- **Check:** `/proc/<pid>/stack`, `/proc/<pid>/wchan`

#### Deadlocks

- **Detector:** Lockdep (kernel/locking/)

- **Output:** Circular dependency graph

- **Fix:** Reorder lock acquisition

#### Memory Leaks

- **Detectors:** kmemleak (mm/kmemleak.c), KASAN

- **Check:** `/sys/kernel/debug/kmemleak`

#### Performance Issues

- **Tools:** `perf`, ftrace, eBPF

- **Check:** CPU scheduler stats, interrupt stats

- **Command:** `perf top`, `perf record`

---

### Kernel Parameters (Examples)

| Parameter | File | Description |
| --- | --- | --- |
| `panic=` | panic.c | Seconds before auto-reboot on panic |
| `maxcpus=` | smp.c | Maximum CPUs to bring online |
| `init=` | init/main.c | Override init program path |
| `nohz=` | time/ | Tickless kernel config |
| `rcu_nocbs=` | rcu/ | RCU callback offloading |
| `audit=` | audit.c | Enable/disable auditing |

---

### Historical Notes

#### Evolution

- **1991:** Original process creation (fork.c, exit.c by Linus)

- **1997:** POSIX.1b signals (signal.c)

- **2002:** O(1) scheduler → sched/

- **2006:** Namespaces (container support)

- **2007:** CFS scheduler, cgroups

- **2013:** eBPF → bpf/

- **2014:** Live patching → livepatch/

- **2010s:** Spectre/Meltdown mitigations (entry/, seccomp.c)

#### Design Philosophy

- **Modularity:** Subsystems in subdirectories

- **Layering:** Core in kernel/, specifics in subsystems

- **Performance:** Hot paths optimized, cold paths acceptable

- **Safety:** Extensive locking, RCU, lockdep validation

---

### Relationship with Other Directories

#### Dependencies

- **arch/** - Architecture-specific implementations

- **mm/** - Memory management

- **fs/** - Filesystem operations

- **net/** - Networking

- **drivers/** - Device drivers

- **include/** - Header files

#### Provides To

- **Everything** - Core kernel services used by all

---

### Summary Statistics

- **Root-Level Files:** 116

- **Subdirectories:** 21 major subsystems

- **Lines of Code:** ~50,000+ (kernel/ root), ~500,000+ (including subdirs)

- **System Calls:** 100+ implemented across kernel/

- **Core Services:**
  - Process management (fork, exit, exec)
  - Signal handling
  - System calls
  - Workqueues
  - Namespaces
  - Capabilities
  - Auditing
  - Crash handling

---

### Further Reading

#### Essential Files to Study

1. **kernel/fork.c** - Process creation

1. **kernel/sched/core.c** - Scheduler core

1. **kernel/signal.c** - Signal handling

1. **kernel/locking/** - Locking primitives

1. **kernel/time/** - Time management

1. **kernel/irq/** - Interrupt handling

#### Documentation

- `Documentation/core-api/` - Core kernel APIs

- `Documentation/admin-guide/kernel-parameters.txt` - Boot parameters

- `Documentation/process/` - Kernel development process

#### Man Pages

- `fork(2)`, `clone(2)`, `execve(2)`, `exit(2)`

- `kill(2)`, `signal(7)`, `sigaction(2)`

- `capabilities(7)`, `namespaces(7)`

- `ptrace(2)`, `prctl(2)`

---

### Conclusion

The `kernel/` directory is the **core of the Linux kernel**. It implements fundamental operating system concepts that have been part of Unix since the 1970s while continuously evolving to support modern features like containers, eBPF, and live patching. Understanding this directory is essential for understanding how Linux works at the deepest level.

The code here is highly optimized (hot paths), extensively tested, and carefully reviewed. It represents decades of operating system research and engineering, from Linus’s original fork/exit code in 1991 to modern innovations like eBPF and live patching.
***

アーキテクチャ非依存のOSコア機能を実装する中心ディレクトリ。プロセス管理・スケジューリング・シグナル・システムコール・ロック・タイマー等のOS基本機能を収録する。

**兄弟との棲み分け**: `kernel/`はプロセス・CPU資源の管理。`mm/`はメモリ資源の管理。`fs/`はファイル資源の管理。`net/`はネットワーク資源の管理。これら4者でOSの主要資源管理を相互排他的に分担する。

**サブディレクトリのMECE性**: カーネルの「機能ドメイン」で分類。スケジューリング・割り込み・ロック・電源・デバッグ等が相互に独立した領域を担当する。

#### `bpf/`

BPF（Berkeley Packet Filter）カーネル内実行エンジン。検証器・JITコンパイラ・BPFマップ管理を実装。ネットワーク・セキュリティ・トレーシング等に利用される汎用プログラム実行基盤。

#### `cgroup/`

cgroup（Control Groups）フレームワーク。プロセスグループへのCPU・メモリ・I/O等の資源割り当て制御。Dockerコンテナ基盤の核心部分。

#### `configs/`

各種ディストリビューション・用途向けのカーネル設定ファイル（`.config`）サンプル集。

#### `debug/`

カーネルデバッグ基盤。KDB（カーネルデバッガ）・kprobes周辺・デバッグ補助機能を収録。

#### `dma/`

DMA（Direct Memory Access）エンジン抽象化。カーネル内のDMAマッピング・コヒーレンシ管理の共通層。

#### `entry/`

システムコール・例外・割り込みの共通エントリポイントコード。アーキテクチャ依存部分（`arch/`）から呼ばれる汎用エントリ処理。

#### `events/`

イベント通知フレームワーク。perfイベントサブシステムのコア実装。

#### `futex/`

Futex（Fast Userspace Mutex）実装。ユーザー空間ロックライブラリ（pthreadミューテックス等）の基盤となるカーネル側実装。

#### `gcov/`

GCOVカーネルコードカバレッジ計測サポート。テスト時にどのコードパスが実行されたか記録する。

#### `irq/`

割り込み管理フレームワーク。IRQディスクリプタ・割り込みハンドラ登録・割り込みスレッド化・IRQアフィニティ設定。

#### `kcsan/`

KCSAN（Kernel Concurrent Sanitizer）。カーネルコードのデータ競合を動的検出するツール。

#### `livepatch/`

ライブパッチ機構。実行中のカーネルを再起動せずにバグ修正パッチを適用する機能。

#### `liveupdate/`

カーネルライブアップデート機能。より大規模なカーネルコンポーネントの動的入れ替えを管理。

#### `locking/`

カーネルロックプリミティブ実装。mutex・rwsem・spinlock・lockdep（ロック依存検証ツール）等を収録。

#### `module/`

ローダブルカーネルモジュール管理。モジュールのロード・アンロード・依存解決・ELF検証・カーネルシンボル解決。

#### `power/`

システム電源管理。サスペンド（S3）・ハイバネート（S4）・ランタイムPM・wakeup管理。

#### `printk/`

カーネルログ出力基盤（`printk()`）。ログレベル・リングバッファ・syslog・コンソール出力の実装。

#### `rcu/`

RCU（Read-Copy-Update）同期機構実装。読み取り側をロックフリーにする高性能同期プリミティブ。LinuxカーネルのスケーラビリティのキーテクノロジーQ。

#### `sched/`

プロセススケジューラ。CFS（Completely Fair Scheduler）・デッドラインスケジューラ・RTスケジューラ・IDLE・負荷分散アルゴリズムを実装。

#### `time/`

時刻管理・タイマー基盤。hrtimer（高分解能タイマー）・clockevents・POSIX timer・timekeeper・NTP調整。

#### `trace/`

ftraceトレーシング基盤。関数トレーサー・イベントトレーシング・トレースポイント・ringbuffer実装。

#### `unwind/`

スタックアンワインダ。カーネルパニック・kprobes等でコールスタックを逆走してシンボルを特定する機能。

### SIGHUP(silver-lake/app/`[posix.md:7141](http://posix.md:7141/)`-7238 から移行)
## sighup
ChatGPT said:
SIGHUP is a signal in Unix-like operating systems. It stands for Signal Hang Up and is one of the original signals in the UNIX signal system.
🔍 What Is SIGHUP?
Originally, SIGHUP (signal number 1) was used to notify a process that the terminal it was connected to had been disconnected—i.e., the user hung up their modem session (hence "hang up").
Today, it’s still used to notify processes of a controlling terminal being closed, but it also has other uses.
🧠 When Is SIGHUP Sent?
A process receives SIGHUP when:
The controlling terminal is closed
e.g., You run a command in a shell and then close the terminal window.
All child processes still attached to the terminal will receive SIGHUP.
You explicitly send it:
bash
Copy
Edit
kill -HUP
🛠 What Happens When a Process Receives SIGHUP?
That depends on the process:
Default behavior:
→ Terminate the process.
Custom behavior:
→ A process can catch SIGHUP and perform cleanup or reload its config.
Example:
Many daemons (like nginx, sshd, etc.) interpret SIGHUP as:
"Reload your config without stopping."
bash
Copy
Edit
sudo kill -HUP $(pidof nginx)
💡 How Programs Handle SIGHUP
Ignore it:
c
Copy
Edit
signal(SIGHUP, SIG_IGN);
Catch it:
c
Copy
Edit
void handle_sighup(int sig) {
// Reload config or clean up
}
signal(SIGHUP, handle_sighup);
🧪 Example (Shell)
bash
Copy
Edit
## Start a long-running command
sleep 1000
## Then close the terminal
## The `sleep` process will get a SIGHUP and terminate
But if you do:
nohup sleep 1000 &
It will ignore SIGHUP and keep running even if you close the terminal.

### プロセス(ジョブ・タスク)管理(silver-lake/tech/`[process.md:1](http://process.md:1/)`-375 から移行)
## process
## Process(Job/Task) management
### Program & Process
- Generate **process**
- Check the state of **process**
- Kill the **process**
Process Scheduler
ジョブ（人間から見た処理）管理はカーネルの機能の一つ。
```
<aside>
💡 ジョブ管理は、概念の問題なので、簡単。
</aside>
- バッチ処理（至極当然の話）
    
    複数のジョブを登録しておく。空き時間をつくらず次々と働かせる
    
ファイルの中にコマンドを列挙しておき、そこに書かれた内容を順番に実行する。バッチファイルをたくさん追加しておいて、自動実行させていける仕組みがジョブ管理。
スプーリング
- マスタスケジューラ
    マスタスケジューラは、ジョブの実行をジョブスケジューラに依頼する。自身は実行状態の監視に努め、必要に応じて各種メッセージを利用者に届ける。
- ジョブスケジューラ
    依頼を受け取ったジョブスケジューラは、以下の流れでジョブを実行していく。
    - リーダ
        依頼されたジョブを入力して、ジョブ待ち列に登録する。
    - イニシエータ
        優先度の高いジョブを持ってきて、ジョブステップに分解する。CPUや主記憶装置など、ハードウェア資源が空くのを待って、ジョブステップを割り当て、その実行をタスク管理に依頼する。
    - ターミネータ
        実行を終えたジョブに割り当てられたハードウェア資源を解放する。
    - ライタ
        優先度の高いものから順に、ジブ結果を出力する。
    - スプーリング
        CPUとI/Oは、処理速度の差が大きい。よって、I/Oデータを一旦高速な磁気ディスクに蓄えるようにし、CPUが入出力装置を待たなくていいようにする。
        入力時：入力データを磁気diskに留めておいて、必要になったらCPUが取ってくる。
        出力時：出力データを一時的に磁気diskに蓄えておいて、後で出力させる
        - 磁気ディスクはどこに？
            　スプーリング（Spooling）において、情報を一時的に書いておく磁気ディスクは、**補助記憶装置**にあります。
            解説:
            - **スプーリング**は、ジョブやタスクを実行するために、データを一時的に保存しておく仕組みです。例えば、印刷ジョブを処理する際に、データが一度補助記憶装置（通常は磁気ディスク）に保存され、その後、プリンターがデータを処理できるときに取り出されます。
            - **補助記憶装置**は、主記憶装置（RAM）とは異なり、データを長期間保存するための記憶装置です。磁気ディスクやSSDなどが補助記憶装置に該当します。
            したがって、スプーリングで使用される磁気ディスクは補助記憶装置にあります。
```
↓分解
- タスク（OS/プロセッサからみた処理）処理
  - Task state transition
  - RUN
```mermaid
    graph TD
        CreateTask[Task Creation] --> ReadyState[Ready State: READY]
        ReadyState -- "Get CPU usage rights!" --> RunState[Run State: RUN]
        RunState -- "Lose CPU usage rights!" --> ReadyState
        RunState -- "I/O processing occurs!" --> WaitState[Wait State: WAIT]
        WaitState -- "I/O processing ends!" --> ReadyState
        RunState -- "Task termination" --> End[Task Termination]
```
- なぜ？
生成されたタスクは即座に実行されるわけではない。
プログラムの処理が実行されるためには、CPUの使用権が必要です。この使用権をタスク間で効率よく回すことができるように書く状態を行ったり来たりすることになる。
- READY
- いつでも実行が可能
- CPUの使用権が回ってくるのを待っている
- 生成直後のタスクはこの状態になってCPUの待ち行列
- RUN
- CPUの使用権が与えらる
- 実行中
- WAIT
- I/O処理が発生したので、その終了を待っている状態
- OS and memory
- Dispatcher
READYのタスクに、CPUの使用権を割り当てるプログラム
- Task scheduling
どのタスクに使用権を割り当てるかを決めるために、タスクの実行順序を定める必要あり
- 到着順方式
- 優先度順方式
- 動的優先順位方式
- ラウンドロビン方式
- 多重待ち行列方式
- 処理時間順方式
- イベントドリブン方式
- Multi-programming
遊休時間をなくして、CPUの有効活用をする。
I/O処理時間はCPUは何もできないため、
- 割り込み処理
実行中のタスクを中断して、別の処理に切り替え、そちらが終わるとまた元のタスクに復帰するという処理。
Classification of interrupt handling
#### Internal Interrupts
- **Program Interrupt**
- Generated when exceptions such as division by zero, overflow, or memory protection errors occur when writing to main memory.
- **SVC (Super Visor Call) Interrupt**
- Occurs when an input/output processing request or a kernel call (supervisor call) is issued.
- **Page Fault**
- Occurs when there is an access to a non-existent page in virtual memory (Page Fault).
#### External Interrupts
- **Input/Output Interrupt**
- Occurs when input/output device operations are completed or interrupted.
- **Machine Check Interrupt**
- Triggered during hardware abnormalities, such as power failure or memory failure.
- **Console Interrupt**
- Occurs when input from the operator (user) is detected.
#### Timer Interrupt
- **Timer Interrupt**
- Occurs when a predetermined time has elapsed.
- Situation1
- Situation2
- プロセス
  - 排他制御
  - 必要な理由
  - クリティカルセクション
  2つのタスクが同じ理由を奪い合って処理が滞る**箇所**のこと。
  - セマフォ
  Dijkstra によって発明された、排他制御のメカニズム。
  - セマフォ変数
  資源を使用できる残り数（資源の共有状態を記録するため）を記録する。
  セマフォ変数がゼロ、つまり空いてなければその資源を使いたいタスクは待ち行列に。
  Initial value is often 1. Of the resource can be accessed by more tasks, the number would differ.
  Binary semaphore (0 or 1)
  General semaphore(more numbers)
  - P操作
  資源を使う時。
  セマフォ変数$S$が1以上の時、$S$を1減らす。つまり、ロックする。
  - V操作
  資源を使い終わった時。
  Sを1増やす。つまり、アンロックする。
  クリティカルセクションの処理群に差し掛かる前にロック、クリティカルセクションが終わったらアンロック。
  - デッドロックと資源ロックの順番
  2つのタスク(A, B)がある。
  - Aのタスク
  1. リソース1をロック
  1. リソース2をロック
  - Bのタスク
  1. リソース2をロック
  1. リソース1をロック
  この場合、両タスクが同時に開始すると、デッドロックが起こる。つまり、2つのタスクがどちらもお互いのV操作を待つことになる。
  デッドロックを防ぐため、全てのタスクにおいて、P操作をする順序は一致させる必要がある。
  - 同期制御
  依存し合うタスクの管理方法。タスクどうしを協調して実行させるための制御方法。
  - イベントフラグ
  カーネル監視下のビット列において（具体的にはどういうこと？）、ある状態のON/OFFを表す。
  - タスク間通信
  タスク同士で、協力して動作する際、タスク同士でデータを共有する方式。
  ### Task Communication Methods
  There are several representative methods used for communication between tasks:
  ### 1. Shared Memory
  Shared memory sets up a memory area that can be used by multiple tasks, allowing for data exchange.
```mermaid
    graph LR
        TaskA[Task A] --> Data[Shared Memory]
        TaskB[Task B] --> Data
```
*Text*:
- Input from Task A
- Output from Task B
- Data exchange occurs via shared memory.
#### 2. Message Queue
A queue, in simple terms, is a waiting line. The message processing task sends data as a message to the queue, and the receiving task takes the data from the queue.
```mermaid
    graph LR
        TaskA[Task A] -- Send Message --> Queue[Queue]
        Queue -- Receive Message --> TaskB[Task B]
```
*Text*:
- Task A sends a message
- Task B receives a message
#### 3. Pipe
You can think of this as a virtual pipe for data exchange. The output of one task is connected to the input of another, and data flows through the pipe.
```mermaid
    graph LR
        TaskA[Task A] -- Output --> Pipe -- Input --> TaskB[Task B]
```
*Text*:
- Data flows from Task A's output to Task B's input through the pipe.
You can directly paste this into Notion. The diagrams are rendered using `mermaid.js` notation, and the explanations are translated into English from the original image.
共有メモリ
メッセージキュー
パイプ
- プロセス管理基礎編
- プロセス管理応用編
- OSの仕事の内容
  どのジョブ/タスクをいつCPUにさせるか
  dipatcher: dispatchするprogram
  - scheduling
  non-emptive: 実行中のtaskを途中で止めず、OS自身は管理せず(介入せず/中断せず)、プログラム自身に処理を任せる。
  pre-emptive(現在の主流): OSがCPUを管理し、遊休時間をなくし、効率的に使うため。→複数のタスクをマルチプログラミング/マルチタスクする
  - 割り込み処理
  内部割り込み(プログラム内の要因)
  - プログラミング割り込み
  0で割れ、など
  - SVC()割り込み(supervisor call)
  プログラムが入出力要求するとき
  外部割り込み(プログラム外の要因)
  - 機械チェック割り込み
  ハードウェアの問題
  - タイマ割り込み
  設定された時間が経過すること
  - コンソール割り込み
  コンピュータ使用者の介入
  - 入出力割り込み
  入出力操作の動作完了時、中断時
  - 到着順方式non-emptive
  実行可能状態になった順番にCPUの使用権を割り当てる。
  - 優先順方式preemptive
  優先度高いtaskからCPU使用権dipatchする。
  - ラウンドロビン方式preemptive
  一定時間ごとにCPU使用権をswitch
  ジョブ
  →OSが細かいジョブに分解して順番待ち行列に並べる
  - 3つの状態を遷移しながら処理
  - 実行可能状態
  CPUの処理を待っている状態。
  CPUの使用権さえ割り当てられれば、実行できるタスク。
  - 実行状態
  タスクが処理されている状態
  CPUで処理されている状態。途中で
  - 待機状態(I/O), I/Oが競合しない→同時に複数のI/Oが行われうる。
  入出力を待つ状態
  →順番がきたものからタスクに分解して実行させる
  →終わったものを出力待ち行列に並べる
- スプーリング
  スループットを向上させる
タスク（ジョブを分割したもの）管理

### カーネルモードとユーザモード、システムコール(silver-lake/tech/`[os-concepts-ja.md:48](http://os-concepts-ja.md:48/)`-100 から移行)
### カーネルモードとユーザモード
CPUの、カーネルモードとユーザモードという二つのモードの使い分け。
- プロセスがユーザモードで実行している時、プロセスは「ユーザランドで実行している」という。この時、一部の命令を実行できないように制約をかける。
- CPUがカーネルモードであればなんの制限もない。
Linuxでは、Linuxカーネルのみがこのカーネルモードで動作して、デバイスにアクセスできる。それに対して、プロセスはユーザモードで動作するため、デバイスにアクセスできない。プロセスはカーネルを介してデバイスにアクセスするしかない。
上述のデバイス制御に加え、システム内のすべてのプロセスが共有するリソースを一元管理して、システム上で動作するプロセスに配分するためにカーネルモードで動作するプログラムがカーネル。
#### システムコール
プロセスがカーネルに処理を依頼するための方法。新規プロセスの生成やハードウェアの操作、カーネルの助けが必要な場合に使う。システムコールをしても、不正なハードウェアへの操作を行った場合はそのプロセスを失敗させる。
システムコールの種類の例:
- Process Creation and Deletion
- Memory Allocation and Release
- Communication Processing
- File System Operations
- Device Operations
**システムコール発行の可視化**
```javascript
$ strace -o hello.py.log ./hello.py
hello world
$ cat hello.py.log
write(1, "hello world\n", 12) = 12
```
**システムコールの時間**
システムに搭載されている論理CPUが実行している命令の割合は、`sar -P 0 1 1` コマンドでわかる。
- `-P 0`: 論理CPU0のデータを採取する
- `1` (1つ目): 1秒ごとに採取する
- `1` (2つ目): 1回だけデータを採取する
各種システムコールの処理にかかった時間をμs精度で採取するには `strace -T` を使う。`%system` が高い時に、具体的にどのシステムコールに時間がかかっているのか確かめるために便利。
```javascript
$ strace -T -o hello.log ./hello
hello world
$ cat hello.log
...
write(1, "hello world\n", 12) = 12 <0.000017>
...
```
文字列を出力する処理には17μsかかったということ。`strace -tt` では、システムコールの発行時刻をµs単位で表示することができる。

### 入出力制御方式(プログラム制御、DMA、チャネル制御)(silver-lake/tech/`[bus.md:1](http://bus.md:1/)`-47 から移行)
## Bus
バスアーキテクチャとは、コンピュータの構成要素同士でデータと命令をやり取りを行うための経路・伝送路です。
### 入出力制御方式
コンピュータは様々な機器とデータのやり取りを行う。この時の入出力を制御する方法のこと。基本的にはCPUが中心となってデータの転送する。
#### 1. プログラム制御方式
(I/O装置からメモリへのデータ転送を)CPUが直接制御する方式。
データの転送は**随時CPUのレジスタを経由**して行われる。
デメリット: 低速な入出力処理にCPUが掛かりっ切りだと処理効率が悪い。
#### 2. DMA制御方式 (Direct Memory Access制御方式)
1. CPUでDMA controlerに命令を送る。
1. DMAが記憶装置を操作し、CPUが求めていたデータを取得する。
1. CPUに返す。
1. 転送が終わったら割り込みを発生させて終了をCPUに通知
```javascript
 DMA controler

- Direct Memory Access: 直接メモリにアクセスするためのコントローラ
- 専用の制御回路DMA controlerがメモリとI/O device間のデータ転送
```
1. CPUはDMA controlerに対して制御信号を送る
1. 以後のデータ転送はDMA controlerが代行して管理
↓拡張
#### 3. チャネル制御方式
I/O制御用のCPUを備えた**チャネル**という専用装置が、Memory-I/O device間のデータ転送を自律的に行う
チャネル接続という専用のバスを使って転送を行う
その間にCPUがバスを使用しても競合が起きない。
> What is the difference between DMA and Channel control?
**DMA** focuses on reducing CPU load for high-speed transfers
**Channel control** handles more complex I/O operations across multiple devices with dedicated control hardware
```javascript
Control bus　
※CPU・DMA controler・HDD・メモリの関係を頭に入れておく。
アドレスバス
Carries memory addresses
```

### 入出力制御方式の詳細(DMA コントローラ、DMA とチャネルの違い)(silver-lake/tech/`[bus.md:152](http://bus.md:152/)`-203 から移行)
## 入出力制御方式
コンピュータは様々な機器とデータのやり取りを行う。この時の入出力を制御する方法のこと。基本的にはCPUが中心となってデータの転送する。
#### 1. プログラム制御方式
(I/O装置からメモリへのデータ転送を)CPUが直接制御する方式。
データの転送は**随時CPUのレジスタを経由**して行われる。
デメリット: 低速な入出力処理にCPUが掛かりっ切りだと処理効率が悪い。
#### 2. DMA制御方式
Direct Memory Access制御方式
1. CPUでDMA controlerに命令を送る。
1. DMAが記憶装置を操作し、CPUが求めていたデータを取得する。
1. CPUに返す。
1. 転送が終わったら割り込みを発生させて終了をCPUに通知
#### DMA controlerとは？
Direct Memory Access: 直接メモリにアクセスするためのコントローラ
専用の制御回路DMA controlerがメモリとI/O device間のデータ転送
1. CPUはDMA controlerに対して制御信号を送る
1. 以後のデータ転送はDMA controlerが代行して管理
↓拡張
#### 3. チャネル制御方式
I/O制御用のCPUを備えた**チャネル**という専用装置が、Memory-I/O device間のデータ転送を自律的に行う
チャネル接続という専用のバスを使って転送を行う
その間にCPUがバスを使用しても競合が起きない。
#### What is the difference between DMA and Channel control?
**DMA** focuses on reducing CPU load for high-speed transfers
**Channel control** handles more complex I/O operations across multiple devices with dedicated control hardware
CPU・DMA controler・HDD・メモリの関係を頭に入れておく。
1. 内部(システムバスのインタフェース)
1. 外部インタフェース
2.1. 有線
2.1.1. パラレル方式
2.1.2. シリアル方式
2.2. 無線

### program の概要(silver-lake/tech/`[process.md:793](http://process.md:793/)`-826, 898-902 から移行)
### program
### overview
### Program is a series of instructions
### Program written in machine language
A series of bytes. Each token is called "operation code(opcode)".
### Program written in assembly language
Mnemonic: identifier(name) of machine language token.
### Program no written manually
The following 2 types of program aren't written manually.
#### Intermediate representation
#### Bytecode
### Source code(program written in high-level languages)
> コンピュータ周りなので、専門的でやや複雑。

## linux-kernel/lib/

- **`lib/`**** (67 directories, 922 files)**
```
lib/
├── 842/
├── crc/
│   ├── arm/
│   ├── arm64/
│   ├── loongarch/
│   ├── mips/
│   ├── powerpc/
│   ├── riscv/
│   ├── s390/
│   ├── sparc/
│   ├── tests/
│   └── x86/
├── crypto/
│   ├── arm/
│   ├── arm64/
│   ├── mips/
│   ├── mpi/
│   ├── powerpc/
│   ├── riscv/
│   ├── s390/
│   ├── sparc/
│   ├── tests/
│   └── x86/
├── dim/
├── fonts/
├── kunit/
├── lz4/
├── lzo/
├── math/
│   └── tests/
├── pldmfw/
├── raid/
│   ├── raid6/
│   │   ├── arm/
│   │   ├── arm64/
│   │   ├── loongarch/
│   │   ├── powerpc/
│   │   ├── riscv/
│   │   ├── s390/
│   │   ├── tests/
│   │   └── x86/
│   └── xor/
│       ├── alpha/
│       ├── arm/
│       ├── arm64/
│       ├── loongarch/
│       ├── powerpc/
│       ├── riscv/
│       ├── s390/
│       ├── sparc/
│       ├── tests/
│       ├── um/
│       └── x86/
├── reed_solomon/
├── test_fortify/
├── tests/
│   └── module/
├── vdso/
├── xz/
├── zlib_deflate/
├── zlib_dfltcc/
├── zlib_inflate/
└── zstd/
    ├── common/
    ├── compress/
    └── decompress/
```

カーネル全体で共用する汎用ライブラリ関数を収録する。圧縮アルゴリズム・エラー訂正符号・ビット操作・数学関数等を提供し、特定のサブシステムに依存しない共通実装を置く。

**兄弟との棲み分け**: `lib/`は実装コード（`.c`）を持つ汎用ライブラリ。`include/linux/`は宣言のみのヘッダ。`crypto/`は暗号特化の実装で別管理。

**サブディレクトリのMECE性**: 「アルゴリズム・機能の種類」で分類。圧縮・符号化・テスト・フォント等が相互に独立した領域を占める。

#### `842/`

IBM 842圧縮アルゴリズムのソフトウェア実装。IBM POWERプロセッサの圧縮アクセラレーション互換形式。

#### `crc/`

CRC（Cyclic Redundancy Check）計算ライブラリ群。CRC16・CRC32・CRC64等の各種多項式対応。

#### `crypto/`

汎用暗号化ユーティリティ（sha256・AES等の参照実装）。`crypto/`サブシステムのソフトウェアバックエンドとして使用。

#### `dim/`

DIM（Dynamic Interrupt Moderation）ライブラリ。ネットワークドライバの割り込み頻度を負荷に応じて自動調整。

#### `fonts/`

コンソール・フレームバッファ向けビットマップフォントデータ（複数サイズ・日本語等も含む）。

#### `kunit/`

KUnit（Kernel Unit Testing Framework）実装。テストケース登録・実行・結果報告の基盤。

#### `lz4/`

LZ4超高速圧縮/伸張ライブラリ。zstdより低圧縮率だが圧倒的に高速。zswap・BtrFS等で使用。

#### `lzo/`

LZO高速圧縮/伸張ライブラリ。zswap・squashfs等で使用される軽量圧縮。

#### `math/`

整数演算ユーティリティ。整数除算・大整数演算・ビット操作ヘルパー。

#### `pldmfw/`

PLDM（Platform Level Data Model）ファームウェアアップデートライブラリ。mlx5等のNICファームウェア更新で使用。

#### `raid/`

RAID XOR演算ライブラリ。ソフトウェアRAID 5のP-parityをCPU/DMAで高速計算。

#### `raid6/`

RAID-6 P/Qシンドローム計算ライブラリ。SIMD最適化（SSE・AVX・NEON等）による高速実装。

#### `reed_solomon/`

Reed-Solomonエラー訂正符号ライブラリ。MTD（フラッシュ）のECC訂正で使用。

#### `test_fortify/`

`_FORTIFY_SOURCE`バッファオーバーフロー検出機能の実装テスト。

#### `tests/`

lib/の各種関数に対するKUnitユニットテスト群。

#### `vdso/`

VDSO（Virtual Dynamic Shared Object）共通コード。ユーザー空間へのマップを通じてシステムコールなしで時刻等を取得させる機構。

#### `xz/`

XZ/LZMAデコーダ。カーネルの自己解凍や圧縮ファイルシステムで使用される高圧縮伸張ライブラリ。

#### `zlib_deflate/`

zlib DEFLATEアルゴリズム圧縮実装。gzip互換形式の圧縮に使用。

#### `zlib_dfltcc/`

IBM z（s390）向けDEFLATEハードウェアアクセラレーション実装。CPUアシストによる高速圧縮。

#### `zlib_inflate/`

zlib INFLATEアルゴリズム伸張実装。gzip互換形式の解凍に使用。

#### `zstd/`

Zstandard（zstd）高性能圧縮/伸張ライブラリ。Btrfs・squashfs・kconfigのデフォルト圧縮アルゴリズム。

## linux-kernel/mm/

仮想メモリ管理の中核実装。ページアロケータ・スラブアロケータ・仮想メモリ（VMscan/mmap）・HugePage・スワップ等のすべてのメモリ管理コードを収録する。

**兄弟との棲み分け**: `mm/`はOSのメモリ資源を管理する唯一の場所。`arch/`はCPUアーキテクチャ固有のMMU操作（ページテーブル形式等）を担当し、`mm/`から呼ばれる。`lib/`はメモリ管理に依存しない汎用ライブラリ。

**サブディレクトリのMECE性**: `mm/`直下のファイルが本体で巨大。サブディレクトリはすべて「メモリ安全性の検査・監視ツール」に特化しており、「計測・デバッグ用途か本番機能か」で本体とサブディレクトリが区別される。

#### `damon/`

DAMON（Data Access MONitor）。実行中のメモリアクセスパターンを監視・記録するフレームワーク。メモリ最適化・THP・スワップ最適化に活用。

#### `kasan/`

KASAN（Kernel Address Sanitizer）。バッファオーバーフロー・解放後使用等のメモリ境界違反を動的に検出するデバッグツール。

#### `kfence/`

KFENCE（Kernel Electric-Fence）。本番カーネルでも低オーバーヘッドで動作するサンプリングベースのメモリ安全性検査。

#### `kmsan/`

KMSAN（Kernel MemorySanitizer）。未初期化メモリの読み取りを動的に検出するデバッグツール。

#### `tests/`

mmサブシステムのKUnitユニットテスト。

The `mm/` (Memory Management) directory contains the Linux kernel’s virtual memory subsystem - one of the most complex and critical components of the kernel. It manages physical and virtual memory, handles page allocation and freeing, implements demand paging, swap, caching, and provides memory to all processes and the kernel itself.

**Total Files:** 145+ files
**Primary Responsibilities:**

- Physical page allocation and freeing

- Virtual memory address space management

- Page cache for file I/O performance

- Memory reclamation and swap

- NUMA memory policies

- Memory accounting and control groups

- Memory error handling and debugging

---

### File Organization (MECE Framework)

#### 1. Core Memory Allocation

The foundation of all memory management - allocating and freeing physical pages and objects.

##### 1.1 Buddy System Page Allocator

**`page_alloc.c`**

- **Purpose:** The buddy system allocator - manages free physical pages

- **Key Functions:**
  - `alloc_pages()` - Allocate 2^n contiguous pages
  - `__free_pages()` - Free allocated pages
  - Zone-based allocation(DMA, Normal, HighMem)
  - Per-CPU page lists for fast allocation

- **Note:** This is the fundamental allocator; all other allocators use this

**`page_frag_cache.c`**

- **Purpose:** Page fragment allocation for network and I/O subsystems

- **Use Case:** Allocate sub-page sized buffers efficiently

##### 1.2 Slab/SLUB Allocator

**`slab_common.c`**

- **Purpose:** Common code for slab allocators

- **Functions:** kmalloc/kfree infrastructure, cache management

- **Note:** Slab allocators provide object-level caching on top of page allocator

**`slub.c`**

- **Purpose:** SLUB allocator - the default slab allocator

- **Features:**
  - Per-CPU slabs for lock-free fast path
  - Object-level allocation(kmalloc, kmem_cache_*)
  - Reduced metadata overhead vs classic SLAB

- **Exports:** `kmalloc()`, `kfree()`, `kmem_cache_create()`

**`slab.h`**

- **Purpose:** Internal header for slab allocators

**`failslab.c`**

- **Purpose:** Fault injection for slab allocator testing

##### 1.3 Memory Pools

**`mempool.c`**

- **Purpose:** Memory pools with guaranteed minimum reserves

- **Use Case:** Allocations that must not fail (e.g., critical I/O paths)

- **Functions:** `mempool_create()`, `mempool_alloc()`

**`dmapool.c`**

- **Purpose:** DMA-coherent memory pools

- **Use Case:** Device drivers needing DMA-able memory

**`dmapool_test.c`**

- **Purpose:** Unit tests for DMA pools

##### 1.4 Per-CPU Memory

**`percpu.c`**

- **Purpose:** Per-CPU variable allocation

- **Benefits:** Eliminates cache-line bouncing, reduces locking

- **Functions:** `alloc_percpu()`, `free_percpu()`

**`percpu-vm.c`**

- **Purpose:** vmalloc-based percpu allocator (for large systems)

**`percpu-km.c`**

- **Purpose:** kmalloc-based percpu allocator (for small systems)

**`percpu-stats.c`**

- **Purpose:** Statistics and debugging for percpu allocator

**`percpu-internal.h`**

- **Purpose:** Internal header for percpu implementation

##### 1.5 Other Allocators

**`vmalloc.c`**

- **Purpose:** Virtual memory allocator for non-contiguous memory

- **Use Case:** Large allocations that don’t need physical contiguity

- **Functions:** `vmalloc()`, `vfree()`, `vmap()`

**`execmem.c`**

- **Purpose:** Executable memory allocation(for JIT, BPF, modules)

- **Security:** Manages W^X (write xor execute) policy

**`zsmalloc.c`**

- **Purpose:** Compressed page allocator for zswap/zram

- **Features:** Stores multiple compressed pages per physical page

---

#### 2. Virtual Memory Management

Managing process address spaces and virtual-to-physical mappings.

##### 2.1 Core Virtual Memory

**`memory.c`**

- **Purpose:** Core virtual memory operations - the heart of MM

- **Key Functions:**
  - Page fault handling (`do_page_fault()`, `handle_mm_fault()`)
  - Demand paging and copy-on-write
  - Anonymous page management
  - GUP (Get User Pages) support

- **Historic:** Contains Linus’s original VM comments from 1991

**`mmap.c`**

- **Purpose:** Memory mapping and VMA management

- **Functions:**
  - `do_mmap()` - Create new memory mappings
  - `munmap()` - Remove mappings
  - Address space layout randomization (ASLR)
  - VMA merging and splitting

**`mmap_lock.c`**

- **Purpose:** Read/write semaphore for mm_struct.mmap_lock

- **Features:** Lock debugging, contention tracking

**`nommu.c`**

- **Purpose:** MMU-less architecture support

- **Use Case:** Embedded systems without MMU (ARM Cortex-M, etc.)

##### 2.2 VMA (Virtual Memory Area) Management

**`vma.c`**

- **Purpose:** Core VMA operations

- **Functions:** VMA allocation, lookup, manipulation

**`vma.h`**

- **Purpose:** Internal VMA definitions and inline functions

**`vma_internal.h`**

- **Purpose:** Internal VMA implementation details

**`vma_init.c`**

- **Purpose:** VMA initialization and setup

**`vma_exec.c`**

- **Purpose:** Executable VMA handling

**`init-mm.c`**

- **Purpose:** Initial mm_struct for kernel threads

##### 2.3 Page Table Management

**`pgtable-generic.c`**

- **Purpose:** Generic page table operations

- **Functions:** Architecture-independent PTE/PMD/PUD manipulation

**`pagewalk.c`**

- **Purpose:** Page table walking infrastructure

- **Use Case:** Iterating over page tables (used by /proc, migration, etc.)

**`page_vma_mapped.c`**

- **Purpose:** Check if page is mapped in a VMA

- **Use Case:** Reverse mapping lookups

**`page_table_check.c`**

- **Purpose:** Page table consistency checking

- **Detects:** Double-mapping bugs, use-after-free

**`pt_reclaim.c`**

- **Purpose:** Page table reclamation under memory pressure

**`debug_vm_pgtable.c`**

- **Purpose:** Page table debugging and validation

**`pgalloc-track.h`**

- **Purpose:** Page table allocation tracking

**`ptdump.c`**

- **Purpose:** Dump page table contents (/sys/kernel/debug/page_tables)

**`mmu_gather.c`**

- **Purpose:** Batched TLB invalidation for performance

- **Optimization:** Reduces expensive TLB flushes

**`mmu_notifier.c`**

- **Purpose:** Callbacks for external page table users (KVM, RDMA)

- **Use Case:** Virtualization, high-performance networking

##### 2.4 Address Space Operations

**`mremap.c`**

- **Purpose:** Remap/resize existing mappings (`mremap()` syscall)

- **Features:** Efficient memory region resizing

**`mprotect.c`**

- **Purpose:** Change memory protection (`mprotect()` syscall)

- **Functions:** Make pages read-only, executable, etc.

**`mlock.c`**

- **Purpose:** Lock pages in memory (`mlock()`, `mlockall()`)

- **Use Case:** Real-time apps, security-sensitive memory

**`mseal.c`**

- **Purpose:** Seal memory regions to prevent modifications

- **Security:** Prevent tampering with critical mappings

**`msync.c`**

- **Purpose:** Synchronize file-backed mappings (`msync()` syscall)

**`mincore.c`**

- **Purpose:** Check which pages are resident (`mincore()` syscall)

**`process_vm_access.c`**

- **Purpose:** Cross-process memory access (`process_vm_readv/writev`)

- **Use Case:** Debuggers, system monitoring tools

**`maccess.c`**

- **Purpose:** Safe kernel memory access with fault handling

**`usercopy.c`**

- **Purpose:** Hardened user-kernel memory copying

- **Security:** Prevents kernel pointer leaks, buffer overflows

---

#### 3. Page Cache & File-Backed Memory

Caching file contents in memory for I/O performance.

##### 3.1 Page Cache Core

**`filemap.c`**

- **Purpose:** Page cache management - core file I/O

- **Key Functions:**
  - `read_cache_page()` - Read file into cache
  - `find_get_page()` - Lookup cached page
  - `add_to_page_cache()` - Add page to cache

- **Impact:** Critical for all file I/O performance

**`readahead.c`**

- **Purpose:** Predictive read-ahead for sequential I/O

- **Optimization:** Pre-loads likely-to-be-accessed pages

- **Algorithms:** Adaptive read-ahead based on access patterns

**`page-writeback.c`**

- **Purpose:** Dirty page writeback to disk

- **Functions:**
  - Background writeback (flusher threads)
  - Throttling writers when too many dirty pages
  - Per-backing-device dirty limits

**`truncate.c`**

- **Purpose:** Truncate files and invalidate page cache

- **Functions:** `truncate_inode_pages()`, `invalidate_mapping_pages()`

**`fadvise.c`**

- **Purpose:** File access advice (`fadvise()` syscall)

- **Hints:** SEQUENTIAL, RANDOM, WILLNEED, DONTNEED

**`madvise.c`**

- **Purpose:** Memory access advice (`madvise()` syscall)

- **Hints:** WILLNEED, DONTNEED, SEQUENTIAL, RANDOM, FREE

##### 3.2 Folios

**`folio-compat.c`**

- **Purpose:** Compatibility layer for folio API

- **Note:** Folios are multi-page units replacing old page API

##### 3.3 Special File Mappings

**`shmem.c`**

- **Purpose:** Shared memory filesystem (tmpfs, /dev/shm)

- **Features:** RAM-based filesystem, can swap

- **Use Cases:** POSIX shared memory, temporary files

**`shmem_quota.c`**

- **Purpose:** Quota support for tmpfs

**`memfd.c`**

- **Purpose:** Anonymous files in memory (`memfd_create()`)

- **Use Case:** Sharing memory without filesystem namespace

**`secretmem.c`**

- **Purpose:** Secret memory regions (never swapped, encrypted)

- **Security:** Protect sensitive data in memory

---

#### 4. Memory Reclamation & Swap

Freeing memory under pressure and swapping to disk.

##### 4.1 Page Reclaim

**`vmscan.c`**

- **Purpose:** Page reclaim and kswapd daemon

- **Functions:**
  - LRU (Least Recently Used) management
  - Active/inactive page lists
  - Direct reclaim when allocation fails
  - kswapd background reclaim

- **Impact:** Critical for system responsiveness under memory pressure

**`shrinker.c`**

- **Purpose:** Shrinker infrastructure for caches

- **Allows:** Filesystems/drivers to free cached objects

**`shrinker_debug.c`**

- **Purpose:** Debugging information for shrinkers

**`workingset.c`**

- **Purpose:** Working set detection and page activation

- **Prevents:** Thrashing by identifying frequently-used pages

**`list_lru.c`**

- **Purpose:** LRU list management for shrinkers

**`page_idle.c`**

- **Purpose:** Idle page tracking (`/sys/kernel/mm/page_idle`)

- **Use Case:** Userspace memory advisors

##### 4.2 Swap Subsystem

**`swapfile.c`**

- **Purpose:** Swap file/partition management

- **Functions:** `swapon()`, `swapoff()`, swap slot allocation

**`swap_state.c`**

- **Purpose:** Swap cache - caches pages being swapped

- **Optimization:** Avoids re-reading recently swapped pages

**`swap.c`**

- **Purpose:** Page reference and LRU manipulation

- **Functions:** `lru_add_drain()`, `mark_page_accessed()`

**`swap.h`**

- **Purpose:** Internal swap definitions

**`swap_table.h`**

- **Purpose:** Swap table structures

**`swap_cgroup.c`**

- **Purpose:** Per-cgroup swap accounting

**`page_io.c`**

- **Purpose:** Swap I/O operations

- **Functions:** Read/write pages to swap

**`zswap.c`**

- **Purpose:** Compressed swap cache in RAM

- **Optimization:** Compress pages before swapping to disk

- **Benefits:** Reduce swap I/O, improve performance

##### 4.3 Out of Memory Handling

**`oom_kill.c`**

- **Purpose:** Out-of-Memory killer

- **Function:** Select and kill processes when memory exhausted

- **Scoring:** Chooses victims based on memory usage and priority

**`vmpressure.c`**

- **Purpose:** Memory pressure notifications to userspace

- **Use Case:** Android low memory killer, systemd

---

#### 5. Huge Pages

Large page support for reduced TLB pressure and improved performance.

##### 5.1 Transparent Huge Pages (THP)

**`huge_memory.c`**

- **Purpose:** Transparent Huge Page (THP) support

- **Features:**
  - Automatic 2MB page allocation
  - Page splitting and collapsing
  - Anonymous huge pages

- **Benefit:** Performance boost without application changes

**`khugepaged.c`**

- **Purpose:** Kernel daemon to collapse pages into huge pages

- **Operation:** Scans memory and merges eligible pages

##### 5.2 HugeTLB (Explicit Huge Pages)

**`hugetlb.c`**

- **Purpose:** HugeTLB filesystem and explicit huge pages

- **Features:**
  - Pre-allocated huge pages pool
  - 2MB and 1GB page support
  - `/sys/kernel/mm/hugepages/` interface

**`hugetlb_cgroup.c`**

- **Purpose:** Cgroup controller for huge pages

- **Accounting:** Per-cgroup huge page limits

**`hugetlb_vmemmap.c`**

- **Purpose:** Optimize vmemmap for huge pages

- **Optimization:** Reduces memory overhead of struct page

**`hugetlb_vmemmap.h`**

- **Purpose:** Header for vmemmap optimization

**`hugetlb_cma.c`**

- **Purpose:** CMA support for huge pages

- **Allows:** Dynamic huge page allocation from CMA

**`hugetlb_cma.h`**

- **Purpose:** Header for hugetlb CMA

---

#### 6. NUMA & Memory Tiering

Non-Uniform Memory Access support for multi-socket systems.

##### 6.1 NUMA Core

**`numa.c`**

- **Purpose:** Basic NUMA support infrastructure

**`numa_memblks.c`**

- **Purpose:** NUMA memory block management

- **Functions:** Track physical memory per NUMA node

**`numa_emulation.c`**

- **Purpose:** Emulate NUMA on non-NUMA systems

- **Use Case:** Testing NUMA code on single-socket machines

**`mmzone.c`**

- **Purpose:** Memory zone and node management

##### 6.2 NUMA Policies

**`mempolicy.c`**

- **Purpose:** NUMA memory policy (`mbind()`, `set_mempolicy()`)

- **Policies:**
  - BIND - Allocate from specific nodes
  - INTERLEAVE - Spread across nodes
  - PREFERRED - Prefer specific node
  - LOCAL - Allocate on local node

##### 6.3 Memory Tiering

**`memory-tiers.c`**

- **Purpose:** Memory tiering (DRAM vs persistent memory)

- **Features:** Hot/cold page promotion/demotion

- **Use Case:** Systems with CXL, PMEM, or NVM

---

#### 7. Memory Migration & Compaction

Moving pages to reduce fragmentation and support NUMA.

##### 7.1 Page Migration

**`migrate.c`**

- **Purpose:** Page migration framework

- **Use Cases:**
  - NUMA balancing
  - Memory hotplug
  - CMA allocation
  - Compaction

**`migrate_device.c`**

- **Purpose:** Device memory migration (GPU memory, etc.)

- **Use Case:** Heterogeneous memory management

##### 7.2 Compaction

**`compaction.c`**

- **Purpose:** Memory compaction to reduce fragmentation

- **Operation:** Move pages to create contiguous free regions

- **Goal:** Enable huge page allocations

**`balloon_compaction.c`**

- **Purpose:** Compaction for virtualization balloon drivers

- **Use Case:** VM memory ballooning

---

#### 8. Memory Optimization Techniques

Advanced features to reduce memory usage.

##### 8.1 KSM (Kernel Samepage Merging)

**`ksm.c`**

- **Purpose:** Merge identical pages to save memory

- **Use Cases:**
  - Virtualization (identical OS pages across VMs)
  - Container deployments

- **Operation:** Background scanning and page deduplication

**`mm_slot.h`**

- **Purpose:** Slot structures for KSM and khugepaged

##### 8.2 Page Deduplication Support

**`interval_tree.c`**

- **Purpose:** Interval tree for VMA/page lookups

- **Used By:** Reverse mapping, KSM

**`rmap.c`**

- **Purpose:** Reverse mapping (find all PTEs mapping a page)

- **Critical For:** Page migration, swapping, KSM

---

#### 9. Special Memory Types

Memory with special properties or requirements.

##### 9.1 CMA (Contiguous Memory Allocator)

**`cma.c`**

- **Purpose:** Contiguous Memory Allocator

- **Use Case:** Device drivers needing large contiguous buffers

**`cma.h`**

- **Purpose:** CMA internal definitions

**`cma_debug.c`**

- **Purpose:** CMA debugging (`/sys/kernel/debug/cma/`)

**`cma_sysfs.c`**

- **Purpose:** CMA sysfs interface

##### 9.2 I/O Memory

**`ioremap.c`**

- **Purpose:** Map device I/O memory into kernel address space

- **Functions:** `ioremap()`, `iounmap()`

**`early_ioremap.c`**

- **Purpose:** Early boot I/O mapping (before mm initialized)

##### 9.3 High Memory

**`highmem.c`**

- **Purpose:** High memory support (32-bit systems > 896MB RAM)

- **Functions:** `kmap()`, `kunmap()` - temporary mappings

- **Note:** Less relevant on 64-bit systems

##### 9.4 Special Purpose Memory

**`memremap.c`**

- **Purpose:** Remap special memory (persistent memory, device memory)

- **Types:** MEMREMAP_WB, MEMREMAP_WC, MEMREMAP_WT

**`sparse.c`**

- **Purpose:** Sparse memory model support

- **Use Case:** Systems with non-contiguous physical memory

**`sparse-vmemmap.c`**

- **Purpose:** Virtual memory map for sparse memory

---

#### 10. Memory Control & Accounting

Resource control and accounting for cgroups.

##### 10.1 Memory Cgroups

**`memcontrol.c`**

- **Purpose:** Memory cgroup controller (memory.limit_in_bytes)

- **Features:**
  - Per-cgroup memory limits
  - Memory usage tracking
  - OOM handling per cgroup
  - Memory pressure notifications

**`memcontrol-v1.c`**

- **Purpose:** Legacy cgroup v1 memory controller

- **Note:** Being phased out in favor of cgroup v2

**`memcontrol-v1.h`**

- **Purpose:** Header for cgroup v1 controller

**`page_counter.c`**

- **Purpose:** Generic hierarchical page counter

- **Used By:** Memory cgroup accounting

---

#### 11. Memory Error Handling

Handling hardware memory errors and poisoned pages.

##### 11.1 Memory Failure

**`memory-failure.c`**

- **Purpose:** Handle hardware memory errors (ECC errors)

- **Actions:**
  - Isolate bad pages
  - Kill processes using corrupted memory
  - Log errors for RAS (Reliability, Availability, Serviceability)

**`hwpoison-inject.c`**

- **Purpose:** Inject hardware poison errors for testing

- **Use Case:** Testing memory error handling code

##### 11.2 Memory Testing

**`memtest.c`**

- **Purpose:** Early boot memory testing

- **Parameter:** `memtest=` boot parameter

---

#### 12. Memory Debugging & Diagnostics

Tools for debugging memory issues and understanding memory usage.

##### 12.1 Leak Detection

**`kmemleak.c`**

- **Purpose:** Kernel memory leak detector

- **Operation:** Scans memory for orphaned allocations

- **Interface:** `/sys/kernel/debug/kmemleak`

##### 12.2 Page Tracking

**`page_owner.c`**

- **Purpose:** Track page allocation call stacks

- **Debugging:** Find who allocated each page

- **Interface:** `/sys/kernel/debug/page_owner`

**`page_ext.c`**

- **Purpose:** Extended page flags and metadata

- **Used By:** page_owner, page_table_check, page_poison

**`page_ref.c`** (referenced in file listing as debug_page_ref.c)

- **Purpose:** Debug page reference counting

##### 12.3 Poisoning

**`page_poison.c`**

- **Purpose:** Poison freed pages to detect use-after-free

- **Debug:** Fills freed pages with pattern

**`debug_page_alloc.c`**

- **Purpose:** Guard pages around allocations

- **Detects:** Buffer overflows, use-after-free

##### 12.4 General Debugging

**`debug.c`**

- **Purpose:** Memory subsystem debugging helpers

- **Functions:** `dump_page()`, `dump_vma()`

**`debug_page_ref.c`**

- **Purpose:** Page reference count debugging

**`debug_vm_pgtable.c`**

- **Purpose:** Page table debugging (covered earlier)

##### 12.5 Statistics & Reporting

**`vmstat.c`**

- **Purpose:** VM statistics (`/proc/vmstat`, `vmstat` command)

- **Metrics:** Page allocations, reclaim, swap activity

**`show_mem.c`**

- **Purpose:** Show memory usage (OOM reports, SysRq-m)

**`backing-dev.c`**

- **Purpose:** Backing device info (BDI) for writeback

---

#### 13. Memory Initialization

Early memory setup during boot.

##### 13.1 Boot Memory

**`memblock.c`**

- **Purpose:** Early boot memory allocator (before buddy system ready)

- **Functions:** `memblock_alloc()`, `memblock_reserve()`

- **Lifecycle:** Used during boot, then discarded

**`mm_init.c`**

- **Purpose:** Memory management initialization

- **Called By:** `start_kernel()` in init/main.c

**`bootmem_info.c`**

- **Purpose:** Boot memory information in sysfs

---

#### 14. Advanced Memory Features

##### 14.1 User Fault Handling

**`userfaultfd.c`**

- **Purpose:** Userspace page fault handling (`userfaultfd()`)

- **Use Cases:**
  - Post-copy migration for VMs
  - Distributed shared memory
  - Custom paging policies

##### 14.2 GUP (Get User Pages)

**`gup.c`**

- **Purpose:** Pin user pages for kernel/device access

- **Functions:** `get_user_pages()`, `pin_user_pages()`

- **Use Case:** Direct I/O, RDMA, GPU

**`gup_test.c`**

- **Purpose:** Unit tests for GUP

**`gup_test.h`**

- **Purpose:** Test header for GUP

##### 14.3 HMM (Heterogeneous Memory Management)

**`hmm.c`**

- **Purpose:** Support for device memory (GPUs, accelerators)

- **Features:** Unified virtual address space for CPU and device

##### 14.4 Page Reporting

**`page_reporting.c`**

- **Purpose:** Report free pages to hypervisor

- **Use Case:** Virtualization memory over-commit

**`page_reporting.h`**

- **Purpose:** Page reporting header

##### 14.5 Page Isolation

**`page_isolation.c`**

- **Purpose:** Isolate pages for migration, hotplug, CMA

##### 14.6 Memory Hotplug

**`memory_hotplug.c`**

- **Purpose:** Hot-add/remove physical memory

- **Use Cases:** Server maintenance, cloud VMs, NUMA nodes

---

#### 15. Utilities & Helpers

##### 15.1 General Utilities

**`util.c`**

- **Purpose:** MM utility functions

- **Functions:** `kstrdup()`, `kvmalloc()`, etc.

**`mapping_dirty_helpers.c`**

- **Purpose:** Dirty page tracking helpers for filesystems

##### 15.2 Shuffling

**`shuffle.c`**

- **Purpose:** Memory shuffling for security (randomize page lists)

**`shuffle.h`**

- **Purpose:** Shuffle header

##### 15.3 Z-page Descriptors

**`zpdesc.h`**

- **Purpose:** Descriptors for zsmalloc pages

---

#### 16. Testing & Fault Injection

**`fail_page_alloc.c`**

- **Purpose:** Fault injection for page allocator

- **Testing:** Simulate allocation failures

**`failslab.c`**

- **Purpose:** Fault injection for slab allocator (mentioned earlier)

**`dmapool_test.c`**

- **Purpose:** DMA pool tests (mentioned earlier)

**`gup_test.c`**

- **Purpose:** GUP tests (mentioned earlier)

**`initramfs_test.c`**

- **Purpose:** Wrong directory (should be in init/)

**`rodata_test.c`**

- **Purpose:** Test that rodata section is read-only

- **Security:** Verify W^X enforcement

---

#### 17. Build System & Configuration

**`Kconfig`**

- **Purpose:** Memory management configuration options

- **Options:**
  - HIGHMEM, NUMA, CMA, THP, KSM, etc.
  - Memory model (FLATMEM, SPARSEMEM)
  - Debugging options

**`Kconfig.debug`**

- **Purpose:** Memory debugging configuration options

- **Options:** KMEMLEAK, PAGE_OWNER, DEBUG_VM, etc.

**`Makefile`**

- **Purpose:** Build rules for mm/ subsystem

- **Conditional:** Includes files based on .config

---

#### 18. Internal Headers

**`internal.h`**

- **Purpose:** Internal MM definitions shared across mm/

- **Contents:** Helper functions, data structures

**`vma.h`**

- **Purpose:** VMA internal definitions

**`vma_internal.h`**

- **Purpose:** VMA implementation internals

**`slab.h`**

- **Purpose:** Slab allocator internals

**`swap.h`**

- **Purpose:** Swap subsystem internals

**`mm_slot.h`**

- **Purpose:** Memory slot structures

**`cma.h`**

- **Purpose:** CMA internals

**`hugetlb_cma.h`**

- **Purpose:** HugeTLB CMA internals

**`hugetlb_vmemmap.h`**

- **Purpose:** HugeTLB vmemmap internals

**`page_reporting.h`**

- **Purpose:** Page reporting internals

**`percpu-internal.h`**

- **Purpose:** Percpu allocator internals

**`pgalloc-track.h`**

- **Purpose:** Page table allocation tracking

**`shuffle.h`**

- **Purpose:** Memory shuffle internals

**`swap_table.h`**

- **Purpose:** Swap table definitions

**`zpdesc.h`**

- **Purpose:** Z-page descriptors

---

### Memory Subsystem Architecture

#### AllocationHierarchy

```
Application
    ↓
System Call (malloc, mmap, etc.)
    ↓
┌───────────────────────────────────────┐
│ Glibc/libc allocator                  │
└───────────────────────────────────────┘
    ↓
┌───────────────────────────────────────┐
│ Kernel Memory Management              │
├───────────────────────────────────────┤
│ High-level allocators:                │
│  - kmalloc (slab/slub)    [slub.c]    │
│  - vmalloc                [vmalloc.c] │
│  - percpu                 [percpu.c]  │
│  - mempool                [mempool.c] │
└───────────────────────────────────────┘
    ↓
┌───────────────────────────────────────┐
│ Buddy System Page Allocator           │
│  - alloc_pages()       [page_alloc.c] │
│  - Zone-based allocation              │
│  - Per-CPU page lists                  │
└───────────────────────────────────────┘
    ↓
┌───────────────────────────────────────┐
│ Physical Memory                       │
│  - NUMA nodes              [mmzone.c] │
│  - Memory zones (DMA, Normal, etc.)   │
└───────────────────────────────────────┘
```

#### Virtual Memory Flow

```
Process Address Space
    ↓
VMA (Virtual Memory Area)      [mmap.c, vma.c]
    ↓
Page Tables (PGD→PUD→PMD→PTE)  [memory.c]
    ↓
Physical Pages                  [page_alloc.c]
    ↓
├─ Anonymous Pages (heap, stack)
├─ File-backed Pages (code, data)  [filemap.c]
└─ Shared Memory (tmpfs, SysV)     [shmem.c]
```

#### Memory Pressure Response

```
Low Memory Situation
    ↓
┌────────────────────────────────┐
│ kswapd wakes up    [vmscan.c]  │
└────────────────────────────────┘
    ↓
┌────────────────────────────────┐
│ Scan LRU lists                 │
│  - Active/Inactive separation  │
│  - File vs Anonymous pages     │
└────────────────────────────────┘
    ↓
├─→ Reclaimable Pages
│    ↓
│   Clean Pages → Free immediately
│   Dirty Pages → Write back [page-writeback.c]
│    ↓
│   Return to free list
│
└─→ Not Reclaimable
     ↓
    Swap out [swapfile.c, page_io.c]
     ↓
    Compress [zswap.c] (optional)
     ↓
    Write to swap device
```

---

### Key Concepts Explained

#### Memory Models

1. **FLATMEM**: Simple contiguous memory (small systems)

1. **SPARSEMEM**: Handles memory holes efficiently (most common)

1. **NUMA**: Non-uniform memory access (multi-socket servers)

#### Page Cache vs Swap Cache

- **Page Cache** (filemap.c): Caches file contents for read/write performance

- **Swap Cache** (swap_state.c): Caches pages being swapped in/out

#### Anonymous vs File-backed Pages

- **Anonymous**: No backing store (heap, stack, CoW pages)

- **File-backed**: Backed by files on disk (can be reloaded)

#### Huge Pages Types

- **THP**: Transparent, automatic 2MB pages (huge_memory.c)

- **HugeTLB**: Explicit, pre-allocated huge pages (hugetlb.c)

#### Reclaim vs Compaction

- **Reclaim** (vmscan.c): Free pages by evicting/swapping

- **Compaction** (compaction.c): Move pages to defragment memory

---

### Performance-Critical Paths

#### Hot Paths (Must be Fast)

1. **Page Allocation** - page_alloc.c
  - Per-CPU caching avoids locks
  - Fast path must be lock-free

1. **Page Fault** - memory.c:`handle_mm_fault()`
  - Demand paging
  - Copy-on-write
  - Anonymous page allocation

1. **File Read** - filemap.c:`filemap_read()`
  - Page cache lookup
  - Read-ahead
  - Zero-copy operations

1. **Slab Allocation** - slub.c:`kmalloc()`
  - Per-CPU slabs
  - Lock-free fast path

#### Cold Paths (Can be Slower)

1. **Memory Reclaim** - vmscan.c

1. **Compaction** - compaction.c

1. **Migration** - migrate.c

1. **OOM Killing** - oom_kill.c

---

### Debugging Common Issues

#### Memory Leaks

- **Tool:** `kmemleak.c`

- **Interface:** `/sys/kernel/debug/kmemleak`

#### OOM (Out of Memory)

- **Code:** `oom_kill.c`

- **Logs:** `dmesg` shows OOM killer decisions

- **Check:** `/proc/vmstat`, `vmstat` command

#### Memory Fragmentation

- **Check:** `/proc/buddyinfo`

- **Fix:** Compaction (`compaction.c`)

#### High Memory Usage

- **Check:** `/proc/meminfo`, `/proc/slabinfo`

- **Tools:** `slabtop`, `vmstat`, `free`

#### Page AllocationFailures

- **Logs:** Order-X allocation failures in dmesg

- **Causes:** Fragmentation, insufficient memory

- **Solutions:** Lower watermarks, enable compaction

---

### Kernel Parameters

| Parameter | File | Description |
| --- | --- | --- |
| `vm.swappiness` | vmscan.c | Swap aggressiveness (0-200) |
| `vm.dirty_ratio` | page-writeback.c | When to block writers |
| `vm.overcommit_memory` | mmap.c | Memory overcommit policy |
| `vm.min_free_kbytes` | page_alloc.c | Minimum free memory |
| `transparent_hugepage` | huge_memory.c | THP mode (always/madvise/never) |
| `vm.zone_reclaim_mode` | vmscan.c | NUMA reclaim behavior |

---

### Summary Statistics

- **Total Files:** 145+

- **Lines of Code:** ~100,000+ (estimated)

- **Primary Entry Points:**
  - Page allocation: `page_alloc.c:alloc_pages()`
  - Page fault: `memory.c:handle_mm_fault()`
  - File I/O: `filemap.c:filemap_read/write()`
  - Reclaim: `vmscan.c:shrink_node()`

- **Most Complex Files:**
  - `memory.c` - Core VM logic
  - `page_alloc.c` - Buddy allocator
  - `vmscan.c` - Reclaim logic
  - `slub.c` - SLUB allocator
  - `mmap.c` - Address space management

---

### Related Subsystems

The mm/ subsystem interacts heavily with:

- **fs/** - Filesystem layer (page cache, writeback)

- **block/** - Block layer (swap I/O, writeback)

- *arch/*/mm/** - Architecture-specific MM code

- **kernel/cgroup/** - Cgroup memory controller integration

- **drivers/** - Device drivers (DMA, ioremap)

- **net/** - Networking (socket buffers, page frags)

---

### Historical Notes

- **1991:** Original VM code by Linus Torvalds (see memory.c comments)

- **1999:** Zone allocator by Ingo Molnar

- **2000s:** NUMA support, huge pages

- **2010s:** Transparent huge pages, memory cgroups

- **2020s:** Folios, memory tiering, CXL support

The MM subsystem is constantly evolving to support new hardware (CXL, persistent memory), new use cases (containers, VMs), and new optimizations (folios, memory tiering).

### 実記憶管理と仮想記憶(silver-lake/tech/`[memory.md:240](http://memory.md:240/)`-293 から移行)
## 実記憶管理
プログラム内蔵方式をとる現在のコンピュータにおいて、プログラムを主記憶上にロードしてから実行することになる。
マルチプログラミングだと、主記憶には全てがロードされることになる。プログラムをロードする際の割り当て方法が適当だと、メモリ容量を充分に活用できない。
### 固定区画方式（Partitionの容量の最大値を超えたプログラムは読み込むことができない、余ったスペースを活用することもできない）
主記憶に固定長の区画Partitionを設け、そこにプログラムを読み込む管理方法。
単一区画方式: メモリ容量全てを一つの区画とする。マルチプログラミングはできない。
多重区画方式: 複数の区画に分ける。それぞれの区画のサイズは均等でなくてもよく、4MB, 8MB, 16MBの組み合わせなどさまざま可能。
### 可変区画方式（フラグメンテーションが起こる。HDDの時のように、順番が前後しながらプログラムが実行された結果飛び飛びで空き領域ができてしまうことがある。これによって、空き容量の合計は充分でも、連続データを取得できずに連続的なプログラムを確保できない）
プログラムをロードするタイミングで必要なサイズに区切る。プログラムごとに必要な容量を問い合わせ、その区画を作り、プログラムをロードする。スペースを余らせることもなく、大きいサイズのプログラムの実行も可能。
### メモリコンパクション（ガベージコレクション）
可変区画方式におけるフラグメンテーションを解消するため、細切れ状態にある空き領域を連続した一つの領域にすること
### オーバーレイ方式
主記憶装置の合計容量を超えるプログラムを読み込む時。プログラムをセグメントに分け、それらのセグメントを、主記憶装置には必要な時だけに読み込む。
### スワッピング方式
マルチプログラミング環境では、優先度の高いプログラムによる割り込みが発生した場合に実行中のものを一旦中断させて切り替える。
プログラムを補助記憶装置にswap-outする。また、swap-outしたプログラムを主記憶にswap-inさせる。
ただ、swappingを行うと、処理速度が極端に低下する。
#### 仮想記憶管理
論理的なメモリ（仮想的なメモリ）
#### 記憶管理
- 実記憶管理
主記憶装置
  - プログラム読み込み方式
    - 固定区画方式
主記憶装置を予め大きさごとにく。効率悪いが高速。
↓
    - 可変区画方式
無駄がない。
大量プログラム読み込み可能。
処理が終わったプログラムのところがなくなり、fragmentationができる。→メモリコンパクション
  - overlay
主記憶装置の容量以上のプログラムは、segmentに分け、１個ずつ処理
  - swapping
速度低下するが…。
中断したプログラムを補助記憶装置にswap out, 再実行の際に補助記憶装置からswap in.
  - memory leak
OSバグでサボってる領域(memory leak)をgarbage correction
- 仮想記憶管理

## linux-kernel/net/

ネットワークプロトコルスタック全体を収録する。TCP/IP・Bluetooth・無線LAN・各種プロトコルの実装と、ネットワーク基盤インフラ（トラフィック制御・フィルタリング・netlink等）を提供する。

**兄弟との棲み分け**: `net/`はネットワークプロトコル実装。`drivers/net/`はネットワークハードウェアドライバ。「何を通信するか」vs「どのハードウェアで送受信するか」で分離。

**サブディレクトリのMECE性**: 「プロトコルファミリー」「ネットワーク機能・サービス」「インフラ共通基盤」の3軸で分類。各プロトコルは異なるアドレス空間・ポート空間を持ち相互排他的。

#### `6lowpan/`

6LoWPAN（IPv6 over Low-power Wireless Personal Area Networks）。IEEE 802.15.4上でIPv6を動かすプロトコル。IoT向け。

#### `802/`

IEEE 802ネットワーク共通コード（LLC・SNAP等）。

#### `8021q/`

IEEE 802.1Q VLAN実装。Ethernetフレームへのタグ付けによる仮想LAN分離。

#### `9p/`

9P（Plan 9ファイルシステムプロトコル）ネットワーク実装。仮想マシンファイル共有の通信層。

#### `appletalk/`

AppleTalkプロトコルスタック。旧Apple MacintoshネットワークプロトコルとDDP実装。

#### `atm/`

ATM（Asynchronous Transfer Mode）ネットワークプロトコルスタック。

#### `batman-adv/`

B.A.T.M.A.N.-adv（Better Approach To Mobile Adhoc Networking Advanced）。メッシュネットワーキングプロトコル。

#### `bluetooth/`

Bluetoothプロトコルスタック（HCI・L2CAP・RFCOMM・A2DP・BLE等）のプロトコル層実装。

#### `bpf/`

BPFネットワーキング基盤。XDP・TC BPFプログラム実行・sockmap等のBPFネットワーク機能。

#### `bridge/`

Linuxブリッジ（レイヤー2スイッチング）実装。STP・VLAN認識・ebtables連携。

#### `can/`

CAN（Controller Area Network）プロトコルスタック。車載ネットワーク向けシリアルバスプロトコル。

#### `ceph/`

Cephネットワーキング基盤（RADOS通信層）。CephFSとRBDの通信に使用。

#### `core/`

ネットワークコア。デバイス登録・パケット送受信基盤・ネットワーク名前空間管理・skb（ソケットバッファ）管理等の全ネットワーク機能の基盤。

#### `dcb/`

DCB（Data Center Bridging）。データセンター向けEthernet拡張（優先度フロー制御・ETS等）。

#### `devlink/`

devlink。ネットワークデバイスのファームウェア管理・フラッシュ・パラメータ設定の統一インターフェース。

#### `dns_resolver/`

DNSリゾルバクライアント。カーネル内からDNS解決をユーザー空間のnssdに委譲する機構。NFS・CIFS等で使用。

#### `dsa/`

DSA（Distributed Switch Architecture）。マネージドEthernetスイッチチップのLinux統合フレームワーク。

#### `ethernet/`

Ethernet固有の共通コード（MACアドレス操作等）。

#### `ethtool/`

ethtoolネットリンクインターフェース実装。NICの設定変更・統計取得のカーネル側実装。

#### `handshake/`

TLSハンドシェイクをユーザー空間デーモンに委譲するフレームワーク（kTLS向け）。

#### `hsr/`

HSR（High-availability Seamless Redundancy）・PRP（Parallel Redundancy Protocol）。産業用高可用性ネットワーク。

#### `ieee802154/`

IEEE 802.15.4（低速無線PAN）プロトコルスタック。Zigbee等の基盤。

#### `ife/`

IFE（Interface for Exchanging metadata）。TC（Traffic Control）メタデータ交換プロトコル。

#### `ipv4/`

IPv4プロトコルスタック。TCP・UDP・ICMP・ルーティング・ソケット実装の中核。

#### `ipv6/`

IPv6プロトコルスタック。ICMPv6・近隣探索・IPv6ルーティング・MLD実装。

#### `iucv/`

IUCV（Inter-User Communication Vehicle）。IBM z（s390）上の仮想マシン間通信プロトコル。

#### `kcm/`

KCM（Kernel Connection Multiplexor）。複数のTCPソケットを1つのメッセージストリームに多重化するフレームワーク。

#### `key/`

AF_KEY（PFkey）ソケット実装。IPsec SAD・SPDの管理インターフェース。

#### `l2tp/`

L2TP（Layer 2 Tunneling Protocol）実装。PPPセッションをUDP/IP上でトンネリング。VPN用途。

#### `l3mdev/`

L3マスターデバイス（VRF: Virtual Routing and Forwarding）実装。複数のルーティングテーブル分離。

#### `lapb/`

LAPB（Link Access Procedure Balanced）。X.25プロトコルのレイヤー2実装。

#### `llc/`

LLC（Logical Link Control）IEEE 802.2実装。

#### `mac80211/`

mac80211無線LANサブシステム。IEEE 802.11（WiFi）プロトコルのソフトウェアMAC層。全WiFiドライバが使用する共通フレームワーク。

#### `mac802154/`

mac802154 IEEE 802.15.4ソフトウェアMAC層。6LoWPAN/Zigbee向け。

#### `mctp/`

MCTP（Management Component Transport Protocol）。サーバー管理コンポーネント（BMC等）間の通信プロトコル。

#### `mpls/`

MPLS（Multi-Protocol Label Switching）実装。ラベルベースの高速パケット転送。

#### `mptcp/`

MPTCP（Multipath TCP）実装。複数の物理インターフェースを並列使用してTCP通信を行う拡張プロトコル。

#### `ncsi/`

NCSI（Network Controller Sideband Interface）。BMC（ベースボード管理コントローラ）とNICの管理通信プロトコル。

#### `netfilter/`

Netfilter/iptablesフレームワーク。パケットフィルタリング・NAT・接続追跡（conntrack）・nftablesの実装。

#### `netlabel/`

NetLabel。ネットワークパケットへのセキュリティラベル付け（SELinux/CIPSO連携）。

#### `netlink/`

Netlinkソケット基盤。カーネル↔︎ユーザー空間の設定・イベント通知インターフェース（ip・ss等の裏側）。

#### `nfc/`

NFC（Near Field Communication）プロトコルスタック。NFCデバイスのプロトコル層実装。

#### `nsh/`

NSH（Network Service Header）。SFC（Service Function Chaining）向けパケットヘッダ実装。

#### `openvswitch/`

Open vSwitch（ソフトウェア定義ネットワーク向け仮想スイッチ）のカーネル高速パス実装。

#### `packet/`

AF_PACKETソケット実装。`tcpdump`・`libpcap`が使用するrawパケットキャプチャ/送信インターフェース。

#### `phonet/`

Phonet（Nokia製携帯電話プロセッサ間通信）プロトコル実装。

#### `psample/`

psample（パケットサンプリング）フレームワーク。統計的パケットサンプリングとNetlinkへの報告。

#### `psp/`

PSP（PSP Security Protocol）実装。Googleデータセンター向けハードウェアオフロード暗号化。

#### `qrtr/`

Qrtr（Qualcomm IPC Router）。Qualcomm SoCのアプリケーションプロセッサ↔︎モデム間通信プロトコル。

#### `rds/`

RDS（Reliable Datagram Sockets）。高性能クラスター向け信頼性データグラムソケット（Oracle/InfiniBand向け）。

#### `rfkill/`

RFKill。WiFi・Bluetoothなどの無線デバイスのソフトウェアオン/オフ管理。

#### `rxrpc/`

RxRPC（Rx Remote Procedure Call）プロトコル実装。AFSファイルシステムの通信基盤。

#### `sched/`

TCサブシステム（Traffic Control）。qdisc（キューイングディシプリン）・パケットスケジューラ・シェーパー・クラシファイア。

#### `sctp/`

SCTP（Stream Control Transmission Protocol）実装。TCPの代替となる信頼性ストリームプロトコル。マルチホーミング対応。

#### `shaper/`

新しい帯域シェーパー実装（TC sched補完）。

#### `smc/`

SMC（Shared Memory Communications）・SMC-R/SMC-Dプロトコル。RDMAを透過的に利用するTCP互換高速通信。

#### `strparser/`

strparser（ストリームパーサー）。TCP/UDSストリームからアプリケーション層メッセージを切り出すフレームワーク。

#### `sunrpc/`

Sun RPC（Remote Procedure Call）基盤。NFSv4・NLM・MountDの通信層。xdr（外部データ表現）実装を含む。

#### `switchdev/`

Switchdev。ハードウェアスイッチチップのオフロードフレームワーク。FDB・FIBエントリのハードウェア転送。

#### `tipc/`

TIPC（Transparent Inter-Process Communication）。クラスター内プロセス間通信向け分散ネットワークプロトコル。

#### `tls/`

kTLS（Kernel TLS）実装。TLS暗号化をカーネル内またはNICにオフロードする機構。

#### `unix/`

AF_UNIXドメインソケット実装。同一マシン内プロセス間通信の基本インターフェース。

#### `vmw_vsock/`

vSocket（VMware）。ハイパーバイザーとゲスト間のソケット通信（AF_VSOCK）実装。

#### `wireless/`

cfg80211・nl80211無線LANフレームワーク。無線デバイスの設定管理共通API。

#### `x25/`

X.25パケット交換ネットワークプロトコル実装。

#### `xdp/`

XDP（eXpress Data Path）フレームワーク。NICドライバレベルの超低遅延BPFパケット処理基盤。

#### `xfrm/`

XFRM（IPsec・トランスポートモード/トンネルモード）フレームワーク。SA（Security Association）・SP（Security Policy）管理。

## linux-kernel/rust/

LinuxカーネルをRust言語で開発するための基盤ライブラリ。Cカーネルコードへの安全なバインディングとRust固有のアブストラクションを提供する。Linux 6.1（2022年）で初めてRustサポートがマージされた。

**兄弟との棲み分け**: `rust/`はRust言語固有の基盤コード。他のディレクトリはC言語主体。Rustで書かれた実際のドライバは`drivers/`等の通常ディレクトリに配置され、`rust/`はそれらが共用するライブラリ。

**サブディレクトリのMECE性**: 「自動生成バインディング」「手書きヘルパー」「カーネルアブストラクション」「マクロ」「外部クレート」の5種に分類。

#### `bindings/`

Cカーネルヘッダからbindgenで自動生成したRustバインディング。カーネルのCデータ構造・関数をRustから呼べるようにする。

#### `helpers/`

bindgenで表現できないバインディングのCヘルパー関数群。インライン関数・マクロのラッパーをCで手書き。

#### `kernel/`

カーネルAPIのRustアブストラクション。`sync/`・`net/`・`fs/`等のRustトレイト・ラッパー型を提供。Rustドライバが使う主要クレート。

#### `macros/`

Rustの手続きマクロ（`#[module]`等）。カーネルモジュール定義の定型コードを自動生成。

#### `pin-init/`

pin-initクレート。Pinned構造体の安全な初期化パターンを実現するライブラリ（自己参照構造体のゼロコストアブストラクション）。

#### `proc-macro2/`

proc-macro2外部クレートのインカーネルコピー。`macros/`・`quote/`・`syn/`が依存。

#### `quote/`

quoteクレートのインカーネルコピー。手続きマクロでのRustコード生成ユーティリティ。

#### `syn/`

synクレートのインカーネルコピー。Rustソースコードを解析する手続きマクロ向けパーサー。

#### `uapi/`

ユーザー空間↔︎カーネル間ABIのRust型定義。`include/uapi/`のCヘッダに対応するRust版。

## linux-kernel/samples/

各カーネルサブシステムの使い方を示すサンプルコード集。実際のユースケースを小規模な実装で示す学習・参照用ディレクトリ。

**兄弟との棲み分け**: `samples/`は機能を示す参照実装（学習・ドキュメント目的）。`tools/`は実際の開発・デバッグに使う実用ツール。`Documentation/`はテキストで説明するが`samples/`はコードで示す。

#### `acrn/`

ACRN（Intel製組み込み向けハイパーバイザー）連携サンプル。

#### `auxdisplay/`

補助ディスプレイ（HD44780 LCD等）制御サンプルコード。

#### `binderfs/`

BinderFS（Androidのプロセス間通信ファイルシステム）の使用サンプル。

#### `bpf/`

BPFプログラムのサンプル集（XDP・TC・kprobe・tracepoint等の豊富なサンプル）。

#### `cgroup/`

cgroupフレームワーク利用サンプル。

#### `check-exec/`

execve時のファイル実行チェック機構のサンプル。

#### `configfs/`

ConfigFSを使ったカーネルオブジェクト設定のサンプル実装。

#### `connector/`

Connectorドライバ（カーネル↔︎ユーザー空間Netlinkイベント）のサンプル。

#### `coresight/`

CoreSight（ARM CPU命令トレース）使用サンプル。

#### `damon/`

DAMON（メモリアクセスモニタ）の使用サンプルとスクリプト。

#### `fanotify/`

fanotify（ファイルシステムイベント通知API）の使用サンプル。

#### `fprobe/`

fprobe（関数プローブ）トレーシングサンプル。

#### `ftrace/`

ftraceトレーシング機能の使用サンプル。

#### `hid/`

HIDデバイスドライバ開発サンプル。

#### `hidraw/`

HIDrawインターフェース（生のHIDレポート送受信）サンプル。

#### `hung_task/`

タスクハング検出機能のテスト・サンプル。

#### `hw_breakpoint/`

ハードウェアブレークポイント（デバッグレジスタ）使用サンプル。

#### `kdb/`

KDB（カーネルデバッガ）カスタムコマンド追加サンプル。

#### `kfifo/`

kfifo（カーネル内FIFOキュー）APIの使用サンプル。

#### `kmemleak/`

kmemleak（カーネルメモリリーク検出ツール）使用サンプル。

#### `kobject/`

kobject（カーネルオブジェクト基盤）・sysfs公開のサンプル。

#### `kprobes/`

kprobes（動的カーネルトレーシング）使用サンプル。

#### `landlock/`

Landlock LSM（プロセス自身によるサンドボックス）使用サンプル。

#### `livepatch/`

ライブパッチ実装サンプル（最小構成のパッチモジュール）。

#### `mei/`

MEI（Intel Management Engine Interface）使用サンプル。

#### `nitro_enclaves/`

AWS Nitro Enclaves（機密コンピューティング環境）通信サンプル。

#### `pfsm/`

PFSM（Protocol Finite State Machine）サンプル。

#### `pidfd/`

pidfd（プロセス識別子ファイルディスクリプタ）API使用サンプル。

#### `pktgen/`

pktgen（カーネル内パケットジェネレータ）設定スクリプトサンプル。

#### `qmi/`

QMI（Qualcomm MSM Interface）プロトコル使用サンプル。

#### `rpmsg/`

RPMsg（リモートプロセッサメッセージング）通信サンプル。

#### `rust/`

Rustで書かれたカーネルモジュールのサンプル集（最小モジュール・printk・ドライバ登録等）。

#### `seccomp/`

seccomp（システムコールフィルタリング）使用サンプル。

#### `timers/`

高分解能タイマー（hrtimer）使用サンプル。

#### `trace_events/`

トレースポイント・イベントトレーシング定義サンプル。

#### `trace_printk/`

trace_printk（トレースバッファへのprintk）使用サンプル。

#### `tsm-mr/`

TSM-MR（Trusted Security Module Measurement Register）サンプル。

#### `uhid/`

UHID（Userspace HID）仮想HIDデバイス作成サンプル。

#### `user_events/`

User Events（ユーザー空間からトレースポイントを定義する機能）サンプル。

#### `v4l/`

V4L2ビデオキャプチャデバイス使用サンプル。

#### `vfio-mdev/`

VFIO mdev（仮想デバイスパススルー）実装サンプル。

#### `vfs/`

VFS（仮想ファイルシステム）APIの使用サンプル。

#### `watch_queue/`

Watch Queue（カーネルイベント通知キュー）使用サンプル。

#### `watchdog/`

ウォッチドッグタイマードライバ開発サンプル。

#### `workqueue/`

Workqueue（カーネル内非同期処理キュー）使用サンプル。

## linux-kernel/scripts/

カーネルのビルドプロセス・開発ワークフロー・コード品質チェックで使うスクリプト群。`make`実行時にホストPC上で動作し、最終的なカーネルバイナリには含まれない。

**兄弟との棲み分け**: `scripts/`はビルド時・開発時に自動実行されるスクリプト。`tools/`は開発者が手動で実行するプログラム。`Documentation/`はドキュメントのみ。

**サブディレクトリのMECE性**: 「スクリプトの用途」で分類。ビルド生成・検証・デバッグ・設定管理・言語別ツールが相互に独立した役割を担う。

#### `atomic/`

アトミック操作の記述をヘッダファイルに自動生成するスクリプト群。

#### `bash-completion/`

`make`コマンド等のbashコマンドライン補完定義。

#### `basic/`

最小限のビルド補助ツール（フィクスデップ等の基本ユーティリティ）。

#### `clang-tools/`

clang-tidy等Clang静的解析ツールとの連携スクリプト。

#### `coccinelle/`

Coccinelle（意味的パッチツール）スクリプト集。コードパターンの検索・変換・API移行に使用。

#### `crypto/`

暗号テストベクター生成スクリプト。新しい暗号アルゴリズム実装のテスト用データ生成。

#### `dtc/`

DTC（Device Tree Compiler）ソースコード。`.dts`をバイナリ`.dtb`にコンパイルするツール本体。

#### `dummy-tools/`

ビルド依存ツールのスタブ実装。クロスコンパイル環境でのツールが不要な場合のダミー。

#### `gcc-plugins/`

GCCプラグイン（スタック乱数化・構造体レイアウトランダム化等のセキュリティ強化プラグイン）。

#### `gdb/`

GDBデバッグ用Pythonスクリプト。カーネルのリストやデータ構造をGDB上でわかりやすく表示。

#### `gendwarfksyms/`

DWARF情報からカーネルシンボルのABI情報を生成するツール。

#### `genksyms/`

カーネルシンボルCRC（`Module.symvers`）生成ツール。モジュールのバイナリ互換性チェックに使用。

#### `include/`

スクリプト内部で使用する共通ヘッダ・定義ファイル。

#### `ipe/`

IPE（Integrity Policy Enforcement）セキュリティポリシーファイルの構築補助スクリプト。

#### `kconfig/`

Kconfigパーサー・UI（`menuconfig`・`xconfig`・`nconfig`等）の実装。カーネル設定システムの本体。

#### `ksymoops/`

カーネルOops（クラッシュログ）のシンボル解析ツール（旧来版。現在は`addr2line`推奨）。

#### `livepatch/`

ライブパッチ作成補助ツール（パッチ可能な関数の抽出等）。

#### `mod/`

カーネルモジュール処理ツール（モジュール署名・シンボル依存解析・モジュール情報埋め込み等）。

#### `package/`

カーネルパッケージ（RPM・DEBパッケージ）生成スクリプト。`make rpm-pkg`・`make deb-pkg`で使用。

#### `selinux/`

SELinuxポリシーの生成補助スクリプト（Genheaders・Mdp等）。

#### `tracing/`

ftraceトレーシング補助スクリプト（traceanalyze等）。

## linux-kernel/security/

Linuxセキュリティモジュール（LSM）フレームワークの実装と、各種セキュリティポリシーエンジンを収録する。LSMはフックベースのプラグイン機構で、複数のLSMを同時に積み重ねて（スタック）使用できる。

**兄弟との棲み分け**: `security/`はアクセス制御ポリシー（「誰が何をできるか」を決める）。`crypto/`は暗号プリミティブ（「どう計算するか」）。`certs/`はカーネル署名検証。3者は別レイヤー。

**サブディレクトリのMECE性**: 各サブディレクトリは独立したLSM実装または共通基盤。LSMは同一のフックポイントに対して複数が積み重ね可能だが、各LSMの実装コードは互いに独立している。

#### `apparmor/`

AppArmor LSM。プログラムのパスベースアクセス制御。Ubuntu/Canonicalが主に採用・開発。

#### `bpf/`

BPF LSM。BPFプログラムでセキュリティポリシーを記述・実行できるプログラマブルなLSM。

#### `integrity/`

完全性検証フレームワーク（IMA/EVM）。IMA（Integrity Measurement Architecture）でファイルの実行前ハッシュ測定、EVMでファイル属性の改ざん検知。

#### `ipe/`

IPE（Integrity Policy Enforcement）LSM。署名・測定に基づいてコード実行を制限するセキュアブート連携MAC。

#### `keys/`

カーネルキー管理サービス（keyrings）実装。認証トークン・暗号鍵・サービス用信任状の安全な保管。

#### `landlock/`

Landlock LSM。非特権プロセスが自分自身のアクセス権を制限できるサンドボックスLSM。Chromium等が採用。

#### `loadpin/`

LoadPin LSM。カーネルモジュール・ファームウェアを信頼済みブロックデバイスからのみロード許可する制限。

#### `lockdown/`

Lockdown LSM。セキュアブート時にカーネルのデバッグ機能・物理メモリアクセスを制限するレベル制御。

#### `safesetid/`

SafeSetID LSM。`setuid()`・`setgid()`の呼び出し先UIDを制限するポリシー。特権昇格の制限に使用。

#### `selinux/`

SELinux（Security-Enhanced Linux）LSM。Type Enforcement・Role-Based Access Controlに基づくMACの最も広く使われた実装。Red Hatが主導。

#### `smack/`

Smack（Simplified Mandatory Access Control Kernel）LSM。シンプルなラベルベースのMAC実装。組み込みLinuxでの採用が多い。

#### `tomoyo/`

TOMOYO Linux LSM。パスベースの学習型MAC。アクセスパターンを学習して自動的にポリシーを生成できる。NTTデータが開発。

#### `yama/`

Yama LSM。ptrace（プロセスデバッグ）の対象を子プロセスのみに限定するなど、DAC（任意アクセス制御）の穴を補完するスコープ制限。

## linux-kernel/sound/

ALSAサウンドサブシステム全体を収録する。オーディオフレームワークのコア層からアーキテクチャ固有・バス固有のドライバまで一体的に管理する。

**兄弟との棲み分け**: `sound/`はオーディオ関連のすべてのコードをまとめた唯一の場所。`drivers/`はオーディオ以外のデバイスドライバ。この分離は歴史的経緯（ALSAプロジェクトの独自性）による。

**サブディレクトリのMECE性**: 「フレームワーク層」「バス種別ドライバ」「アーキテクチャ別ドライバ」の3軸で分類。コア層とドライバ層は機能的に独立。バス別ドライバは接続バスが相互排他的。

| ディレクトリ | 役割 |
| --- | --- |
| `ac97/` | AC’97（Audio Codec 97）コーデックフレームワーク。旧世代の標準オーディオバス規格対応。 |
| `aoa/` | AOA（Apple Onboard Audio）ドライバ。旧PowerPC Mac（G4/G5）搭載オーディオ向け。 |
| `arm/` | ARM固有オーディオドライバ。 |
| `atmel/` | Atmel（Microchip）SoC向けオーディオドライバ。 |
| `core/` | ALSAコア層。PCMデバイス・コントロールインターフェース・タイマー・シーケンサーの共通基盤実装。 |
| `drivers/` | 汎用オーディオドライバ（プラットフォーム非依存のサウンドカード抽象等）。 |
| `firewire/` | IEEE 1394（FireWire）接続オーディオデバイスドライバ（DICE・FA・MOTU等）。 |
| `hda/` | HDA（High Definition Audio）ドライバ。Intel HDAコントローラとHDMI/DisplayPort音声・アナログオーディオコーデック対応。 |
| `i2c/` | I²C接続オーディオコーデックドライバ。 |
| `isa/` | ISAバス接続サウンドカードドライバ（SoundBlaster等レガシーカード）。 |
| `mips/` | MIPS固有オーディオドライバ。 |
| `oss/` | OSS（Open Sound System）互換エミュレーション。`/dev/dsp`等の旧来APIをALSA上でエミュレート。 |
| `parisc/` | PA-RISC固有オーディオドライバ。 |
| `pci/` | PCIバス接続サウンドカードドライバ（Intel HDA・Envy24・CS4281等）。 |
| `pcmcia/` | PCMCIA接続サウンドカードドライバ。 |
| `ppc/` | PowerPC固有オーディオドライバ（DACA・Tumbler等Mac固有コーデック）。 |
| `sh/` | SuperH固有オーディオドライバ。 |
| `soc/` | ASoC（ALSA System on Chip）フレームワーク。組み込みSoC向けオーディオサブシステム。コーデック・CPU DAI・マシンドライバの3層構造で膨大な数のSoC/コーデックに対応。 |
| `sparc/` | SPARC固有オーディオドライバ（Sun CS4231等）。 |
| `spi/` | SPI接続オーディオコーデックドライバ。 |
| `synth/` | ソフトウェアシンセサイザー・FM音源エミュレーション（OPL2/OPL3等）。 |
| `usb/` | USB接続オーディオデバイスドライバ（USB Audio Class対応）。 |
| `virtio/` | virtio-sound仮想オーディオデバイスドライバ。仮想マシン向け。 |
| `x86/` | x86固有オーディオドライバ（HDMI Lpe等）。 |
| `xen/` | Xenハイパーバイザーゲスト向けオーディオドライバ。 |

## linux-kernel/tools/

カーネル開発者向けのユーザー空間ツール群。パフォーマンス計測・デバッグ・テスト・各サブシステムの検証ツールを収録する。

**兄弟との棲み分け**: `tools/`は開発者が手動で実行するユーザー空間プログラム。`scripts/`はビルドプロセス中に自動実行されるスクリプト。`samples/`は機能の使用方法を示すサンプルコード。

**サブディレクトリのMECE性**: 「ツールが対象とするカーネルサブシステム」で分類。各ツールセットは独立したサブシステムを対象とし重複しない。

#### `accounting/`

プロセス課金（BSD Process Accounting）データの解析ツール。

#### `arch/`

アーキテクチャ固有のツール（x86のiopl等）。

#### `bootconfig/`

ブートコンフィグ（`/proc/bootconfig`）のパース・生成ツール。

#### `bpf/`

BPF開発ツール群。`bpftool`（BPFプログラム・マップ管理）等を収録。

#### `build/`

クロスツール共通のビルド基盤。`tools/`内の複数ツールで共用するMakefile基盤。

#### `certs/`

カーネルモジュール署名鍵の生成・管理ツール。

#### `cgroup/`

cgroupフレームワーク操作ツール・テストスクリプト。

#### `counter/`

カウンタデバイスのユーザー空間テストツール。

#### `crypto/`

カーネル暗号APIのユーザー空間テストツール。

#### `debugging/`

カーネルデバッグ補助ツール群。

#### `dma/`

DMAエンジンのテストツール。

#### `docs/`

`tools/`ディレクトリ内ツールのドキュメント。

#### `firewire/`

IEEE 1394デバイス情報確認ツール。

#### `firmware/`

ファームウェア操作ユーティリティ。

#### `gpio/`

GPIO操作ツール（`gpio-hammer`・`gpio-event-mon`等）。lsgpio・gpiodetectも含む。

#### `hv/`

Hyper-Vゲストのユーティリティ（KVP・VSS・fcopy等のHyper-Vサービスデーモン）。

#### `iio/`

IIO（Industrial I/O）デバイスのユーザー空間テストツール。

#### `include/`

`tools/`内の複数ツールで共用するヘッダファイル。

#### `kvm/`

KVM仮想化テスト・セルフテストスイート（`kvm-unit-tests`相当のカーネル内テスト）。

#### `laptop/`

ノートPCの省電力機能テストツール（DSLM等）。

#### `leds/`

LEDデバイス操作ツール。

#### `lib/`

`tools/`内ツール共通ライブラリ（RBツリー・リスト等の共用実装）。

#### `memory-model/`

Linuxカーネルメモリモデル（LKMM）の形式検証ツール。herd7等で並行プログラムの正しさを検証。

#### `mm/`

メモリ管理ツール（slabinfo・page_owner・vmstat等の解析ユーティリティ）。

#### `net/`

ネットワーク診断・テストツール（`tdc.py`等のTCテストフレームワーク）。

#### `objtool/`

objtool。コンパイル済みオブジェクトファイルを解析し、スタックフレーム・ORC unwind情報・Spectre対策の正確性を静的検証するツール。

#### `pcmcia/`

PCMCIAカード情報確認ツール。

#### `perf/`

`perf`パフォーマンス解析ツール本体。CPUサイクル・キャッシュミス・コールグラフ・flamegraph等のプロファイリング機能。カーネル付属ツール中最大規模。

#### `power/`

電源管理ツール（`turbostat`・`cpupower`・`x86_energy_perf_policy`等）。

#### `rcu/`

RCUの正確性検証・解析ツール。

#### `sched/`

スケジューラ解析ツール（`latency-collector`等）。

#### `sched_ext/`

sched_ext（BPFスケジューラ拡張）のユーザー空間ツール。

#### `scripts/`

`tools/`内ツール群のビルド補助スクリプト。

#### `sound/`

ALSAオーディオデバイスのテストツール。

#### `spi/`

SPIデバイステストツール。

#### `testing/`

カーネルテスト基盤の共通ツール・スクリプト。

#### `thermal/`

熱管理の解析ツール（`tmon`等）。

#### `time/`

タイマー・タイムキーピング関連テストツール。

#### `tracing/`

ftraceトレーシング補助ツール（`trace-cmd`相当・perf-script等）。

#### `unittests/`

ユニットテストフレームワーク補助ツール。

#### `usb/`

USBデバイステストツール（`usbip`等）。

#### `verification/`

カーネルコードの形式検証ツール（SMTソルバ連携等）。

#### `virtio/`

virtioデバイスのテストツール。

#### `wmi/`

WMI（Windows Management Instrumentation）ブリッジのテストツール。

#### `workqueue/`

カーネルワークキューの解析・デバッグツール。

#### `writeback/`

ページキャッシュのライトバック動作解析ツール。

## linux-kernel/usr/

カーネルビルド時にinitramfs（初期RAMファイルシステム）を自動生成するためのコードを収録する。カーネルは起動時にこのinitramfsを展開して最初のユーザー空間環境を構築する。

**兄弟との棲み分け**: `usr/`はinitramfs生成の専任ディレクトリ。`init/`はカーネル側の初期化コード。`usr/`はユーザー空間側の最初のファイルシステムイメージを作る。

#### `dummy-include/`

initramfs生成ツール（`gen_init_cpio`等）のビルドに必要なダミーヘッダファイル。ホスト上でのコンパイルのため最小限のヘッダを提供。

#### `include/`

initramfs生成に使用するヘッダファイル。
