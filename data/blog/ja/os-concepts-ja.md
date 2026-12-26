---
title: 広義のOS (Basic Software)
genre: computers
---

コンピュータを使えるようにするために必要な機能を提供する、さまざまなソフトウェアコンポーネントを含むものが広義のOS。

---

## 構成要素

- 制御プログラム (Kernel, 狭義のOS)
- 言語プロセッサ
- サービスプログラム
  - プロセススケジューラ
  - ファイルシステム
  - Device management

## ソフトウェアの分類

- 言語プロセッサ
- サービスプログラム: コンピュータの機能を補う、補助的なプログラム。ユーティリティ、ファイル圧縮プログラムなど。
- [Job Control Language](https://en.m.wikipedia.org/wiki/Job_Control_Language)

## OS の類型 (Typology)

| OS | Description |
| --- | --- |
| **Windows** | Microsoftが開発したOSで、最も広く使われている。GUIを備え、マウス等のポインティングデバイスで操作する。 |
| **Mac OS** | Appleが開発したOSで、グラフィックデザイン等クリエイティブ分野でよく使われる。GUI実装のパイオニアの一つ。 |
| **MS-DOS** | Windows普及以前に広く使われていたMicrosoft製OS。CUI（キーボードでテキストコマンドを入力）が特徴。 |
| **UNIX** | 複数ユーザを同時に扱えるよう設計された、サーバでよく使われるOS。 |
| **Linux** | UNIX互換のOS。オープンソースソフトウェア（ソースコードが公開されている）であり、無料で使える。 |

### RTOS (Real-Time OS)

データが到着した瞬間に即座に処理するOS。時間が決まってるタスクだけのシステムにおいて使われる。

**主な特徴**

1. **決定論的な動作**: タスクを実行するのにかかる最大時間が保証されている。締め切りを逃すとシステムが失敗するようなリアルタイムアプリケーションにとって非常に重要。
2. **最小限の遅延**: イベントとOSによる応答の間の時間が最小化されている。RTOSは、クイックなコンテキストスイッチや割り込み処理に最適化されている。
3. **タスクの優先順位**: タスクには優先順位が割り当てられ、RTOSは高い優先順位のタスクが低い優先順位のタスクよりも先に実行されるようにする。これを達成するために、プリエンプティブマルチタスクがよく使用される。
4. **信頼性と予測可能性**: 一般的なOSがスループットの最大化を重視するのに対し、RTOSは信頼性とタイミングの予測可能性を重視する。

## OS開発のステップ (概要)

1. **Conceptual Design and Planning**
   - Requirements Gathering: 目標・機能・対象ハードウェア・アーキテクチャ（monolithic, microkernel, hybrid等）を決める
   - Architecture Design: kernel, UI, file system, process management, memory management, device driversなど中核コンポーネントを選定
   - Programming Language Selection: C/C++が低レベル制御と効率性から一般的。ブートローダや割り込み処理にはアセンブリも使う
2. **Kernel Development**
   - Bootloader Development
   - Kernel Development（プロセス管理、メモリ管理、ファイルシステム、デバイスドライバ）
   - Process Management（スケジューリング、コンテキストスイッチ、IPC）
   - Memory Management（仮想メモリ、ページング、セグメンテーション）
   - Device Drivers
   - File System
3. **System Services and User Interface**
   - System Calls, Shell/CLI, GUI (optional)
4. **Application Layer**
   - Standard Libraries, Utility Programs
5. **Testing and Debugging**
   - Unit Testing, Integration Testing, System Testing, Debugging
6. **Optimization**
   - Performance Optimization, Memory Optimization
7. **Documentation**
   - User Documentation, Developer Documentation
8. **Release and Maintenance**
   - Beta Testing, Public Release, Maintenance and Updates
9. **Open Source Contribution (Optional)**

**Tools and Resources Used in OS Development**

Version control (Git, Mercurial), Compilers (GCC, Clang), Debugging Tools (GDB, LLDB), Build Systems (Make, CMake), Emulators/VMs (QEMU, VirtualBox, VMware), IDEs (Eclipse, VS Code, Vim, Emacs).

## プログラムとは

プロセスより大きい概念で、命令・データをまとめたもの。

1. プログラミングで言えば
   - コンパイラ言語ならビルド後（コンパイル後）
   - インタプリタ言語（スクリプト言語）ならソースコードそのもの
2. 具体例
   - カーネルもプログラム
   - システム内のすべてのプロセスが共有するリソースを一元管理して、システム上で動作するプロセスに配分するプログラム
   - プロセスがどんなシステムコールを発行するかは、`strace` コマンドによって確認できる。

**Library**

- 標準Cライブラリ、ラッパー関数
- Static lib（オブジェクト）
- Shared lib

**プログラムの性質**

- 再配置可能 (relocatable) プログラム: 主記憶装置上のどこに配置しても実行可能な性質。
- 再使用 (reusable) プログラム: 主記憶装置上にロードされて、処理が終了したあとも再ロードせずに繰り返し正しく使えるプログラム。
  - 再入可能 (reentrant) プログラム: 複数プログラムから要求されても大丈夫なプログラム。
- 再帰的 (recursive) プログラム: 実行中に自分自身を呼び出すことができるプログラム。

**動作するプログラムの順番**

1. ファームウェア
2. ブートローダ
3. カーネル
4. CPUのモードという機能を使って、ハードウェアの助けを借りてプロセスからデバイスに直接アクセス（例：プロセスがストレージに直接アクセスできるシステム）
5. その他のプログラムが全部動き始める

**命令の実行順序の制御の必要性**

命令の実行順序を正しく制御しないと、あるプロセス（Process0）による書き込みと他のプロセス（Process1）による別の場所からのデータ読み出しが同時に発生した場合に、意図しない順序で処理が行われる可能性がある（例：Process0が書き込み先を指定 -> Process1が読み出し先を指定 -> Process0が書き込み、という順序だと、Process1が古いデータを読んでしまう）。

---

## PORT（OS・ハードウェア移植の文脈）

What's "**PORT**"?
Ports in the context of operating systems primarily relate to **Device Management** and **Network Communication**, but they can influence other functionalities as well. Here’s how ports interact with each of the functionalities you mentioned:

1. **Process Management**: 
   - While ports themselves don't directly manage processes, they enable inter-process communication (IPC). For example, processes can communicate over network sockets using specific ports, allowing them to send and receive data.

2. **Memory Management**: 
   - Ports are not directly related to memory management. However, when processes communicate over network ports, the OS needs to allocate memory for the data being sent and received.

3. **File System Management**: 
   - Similar to memory management, ports don't directly manage files. However, network services (like FTP or HTTP servers) use ports to transfer files over the network, interacting with the file system to read/write files.

4. **Device Management**: 
   - Ports are crucial here, as they allow the OS to communicate with hardware devices. For example, when a printer is connected to a computer, the OS uses a specific port to send print jobs to the printer.

5. **User Interface**: 
   - While ports don’t directly relate to user interfaces, applications that users interact with may use network ports to connect to services (like online games or web applications). The UI of these applications manages user input/output through these connections.

6. **Security and Access Control**: 
   - Ports are vital for security. The OS must manage which applications can use which ports, often employing firewalls to control access to these ports. This helps prevent unauthorized access to networked services.

### Summary:
Ports are primarily involved in device management and network communication, enabling applications and processes to interact with each other and hardware. They indirectly influence other OS functionalities by facilitating data transfer and resource access. If you have further questions or want to dive deeper into any specific aspect, let me know!

## os-typology

```mermaid
graph TB
    subgraph Computer["コンピュータ本体 (Computer Main Unit)"]
        CPU["CPU"]
        IO["I/O"]
        Memory["メモリー (Memory)"]
        
        CPU <--> IO
        CPU <--> Memory
    end
    
    Peripheral["周辺装置 (Peripheral Devices)"]
    
    IO <--> Peripheral
    
    style Computer fill:#ffffe0
    style CPU fill:#000,color:#fff
    style IO fill:#000,color:#fff
    style Memory fill:#000,color:#fff
    style Peripheral fill:#d0f0d0
```


# Architecture Type


### 1 Harvard Architecture

- **Description:** Unlike the Von Neumann architecture, which uses a single memory space for both instructions and data, the Harvard architecture separates these into two distinct memory spaces. This allows simultaneous access to both instruction and data memories, potentially leading to increased speed and efficiency.
- **Applications:** Often used in embedded systems, microcontrollers, and digital signal processing (DSP) systems, where speed and simplicity are critical.

### 2 Modified Harvard Architecture

- **Description:** A hybrid of the Von Neumann and Harvard architectures, the modified Harvard architecture uses separate caches for instructions and data but shares the main memory. This approach balances the benefits of both architectures, maintaining speed improvements while simplifying memory management.
- **Applications:** Widely used in modern CPUs, like those in personal computers and smartphones, as it allows for performance improvements without completely separating instruction and data memory.

### 3 Dataflow Architecture

- **Description:** Instead of executing instructions sequentially as in the Von Neumann model, a dataflow architecture executes instructions as soon as their input data is available. This is achieved by using a data-driven approach, where the execution order is determined by data dependencies.
- **Applications:** Primarily used in research environments, specialized parallel processing, and some experimental or high-performance computing scenarios.

### 4 Quantum Computing Architecture

- **Description:** This architecture leverages the principles of quantum mechanics, using quantum bits (qubits) that can exist in multiple states simultaneously (superposition) and are entangled with one another. This allows quantum computers to perform certain computations much faster than classical computers.
- **Applications:** Quantum computing is in the experimental stage but holds promise for cryptography, optimization problems, and complex simulations.

### 5 Cellular Automata Architecture
- **Description:** Cellular automata use a grid of cells that change states according to a set of rules based on the states of neighboring cells. This architecture is highly parallel and can be used for specific types of computation, like simulations of physical systems.
- **Applications:** Research fields like physics simulations, pattern recognition, and certain types of parallel processing.

### 6 Neural Network Architecture (Neuromorphic Computing)
- **Description:** This architecture is inspired by the human brain's structure and function. It uses artificial neurons and synapses to process information in a way that mimics neural networks. Neuromorphic computing architectures are designed for tasks such as image recognition and machine learning.
- **Applications:** Used in AI and machine learning applications, especially for tasks that require pattern recognition, decision-making, or processing large amounts of unstructured data.

### 7 Systolic Array Architecture
- **Description:** A systolic array is a network of processors that rhythmically compute and pass data through the system. It is designed for specific parallel computations, such as matrix multiplications and other operations common in signal processing and scientific computing.
- **Applications:** Commonly used in specialized hardware for digital signal processing (DSP), linear algebra, and machine learning acceleration.

### 8 Reconfigurable Computing Architecture
- **Description:** In this architecture, the hardware configuration can be changed dynamically to match specific computational needs. Field-Programmable Gate Arrays (FPGAs) are a common example of reconfigurable computing.
- **Applications:** Used in applications where flexibility and the ability to rapidly change the computing model are crucial, such as in experimental setups, prototyping, and certain high-performance computing scenarios.

Each of these architectures addresses different computational problems and requirements, offering unique advantages and trade-offs.

# von neuman
# von Neumann architecture
前から一つずつ取り出して命令を実行していく。
## 逐次制御方式
Quantum computer
# von Neumann architecture
前から一つずつ取り出して命令を実行していく。

## プログラム内蔵方式
CPUとやりとりを行うのは主記憶装置だけ。
プログラムは補助記憶装置に入れておく、という方式。
## 逐次制御方式
Quantum computer

# Linux Distribution

There are 2 types of Linux distribution; Arch linux and others ---

## Ubuntu
## I use Arch btw
## SUSU
## RedHat
## Debian
## Gentoo
## Void
## Manjaro
## Mint
## LFS (Linux from scratch)
## NixOS
https://en.wikipedia.org/wiki/NixOS

## CentOS
多くの企業に利用され業界の「デファクトスタンダード（事実上の標準）」となっています。

CentOSは企業サーバーでの採用率が高いLinux系のOSです。無償で使える上に安定性が非常に高いことからサーバーOSとして適しており、多くの企業から支持されています。

しかしながら、2020年には開発方針の大幅な変更が公式から発表され、利用企業が混乱する事態となりました。この記事では、CentOSの特徴や概要といった基本から方針転換の概要についてわかりやすく解説します。その上で、CentOSを継続して利用するか判断する際のポイントも紹介するので、CentOSについて知りたい方は参考にしてください。

Free distribution of Linux
Ubuntu

Paying distribution of Linux
**RHEL**


# DOS command prompts

MS-DOSプロンプトとWindowsのコマンドプロンプトで使用できるコマンド
MS-DOS
まだマウスが一般的でなかった頃のもの

before Windows


[DOS/コマンドプロンプト コマンド一覧 - Programming Field](https://www.pg-fl.jp/program/dos/doscmd/)

# types of oses
# Android
Linux-based, virtual fs

# DOS command prompts
# DOS command prompts
MS-DOSプロンプトとWindowsのコマンドプロンプトで使用できるコマンド
[DOS/コマンドプロンプト コマンド一覧 - Programming Field](https://www.pg-fl.jp/program/dos/doscmd/)

# dos
# DOS
MS-DOS
まだマウスが一般的でなかった頃のもの
before Windows
DOS command prompts
iOS, MacOS

## Android OS
# Android OS
## dos
## DOS command prompts
# DOS command prompts
MS-DOSプロンプトとWindowsのコマンドプロンプトで使用できるコマンド
[DOS/コマンドプロンプト コマンド一覧 - Programming Field](https://www.pg-fl.jp/program/dos/doscmd/)

## dos
# DOS
MS-DOS
まだマウスが一般的でなかった頃のもの
before Windows
DOS command prompts

## iOS

# iOS


## Mac OS

# Mac OS


## Unix Linux

## Distribution of Linux 8db5597cdc3c45bd973cb4cafc126bd5

## Free distribution of Linux 446030dbcb07419683ac80b4822ea2dc

## CentOS e0018ec082be4a079399cbc9f6d9c8d0

# CentOS

# NixOS

## tcs

# Nix Package Manager Cheat Sheet


```plain text
nix
├── Package Management
│   ├── nix-env
│   │   ├── -i <package>          # Install package
│   │   ├── -e <package>          # Remove package
│   │   ├── -u                    # Upgrade all packages
│   │   ├── -u <package>          # Upgrade specific package
│   │   ├── -q                    # Query installed packages
│   │   ├── -qa                   # Query all available packages
│   │   ├── -qa | grep <term>     # Search packages
│   │   ├── --rollback            # Rollback to previous generation
│   │   ├── --list-generations    # List all generations
│   │   ├── --switch-generation <n> # Switch to generation n
│   │   └── --delete-generations <n> # Delete generation n
│   │
│   ├── nix search
│   │   ├── nixpkgs <term>        # Search in nixpkgs
│   │   └── --json nixpkgs <term> # JSON output
│   │
│   └── nix profile (flakes)
│       ├── install <package>     # Install with flakes
│       ├── remove <package>      # Remove package
│       ├── upgrade               # Upgrade all
│       └── list                  # List installed
│
├── Nix Expressions & Development
│   ├── nix-shell
│   │   ├── -p <package>          # Enter shell with package
│   │   ├── -p <pkg1> <pkg2>      # Multiple packages
│   │   ├── --pure                # Pure shell (no system packages)
│   │   ├── --run <command>       # Run command in shell
│   │   └── <file.nix>            # Use expression file
│   │
│   ├── nix-build
│   │   ├── <expression>          # Build expression
│   │   ├── -A <attribute>        # Build specific attribute
│   │   ├── --out-link <name>     # Custom output link name
│   │   └── --no-out-link         # Don't create result link
│   │
│   ├── nix-instantiate
│   │   ├── --eval <expr>         # Evaluate expression
│   │   ├── --eval --strict <expr> # Strict evaluation
│   │   └── --parse <expr>        # Parse expression
│   │
│   └── nix repl
│       ├── :l <file>             # Load file
│       ├── :t <expr>             # Show type
│       ├── :b <expr>             # Build expression
│       └── :q                    # Quit
│
├── Flakes (Modern Nix)
│   ├── nix flake
│   │   ├── init                  # Initialize flake
│   │   ├── update                # Update flake.lock
│   │   ├── lock                  # Generate lock file
│   │   ├── check                 # Check flake
│   │   ├── show                  # Show flake outputs
│   │   └── clone <url>           # Clone flake
│   │
│   ├── nix run
│   │   ├── <package>             # Run package
│   │   ├── github:user/repo      # Run from GitHub
│   │   └── .#<output>            # Run local flake output
│   │
│   ├── nix shell
│   │   ├── <package>             # Shell with package
│   │   └── nixpkgs#<package>     # From nixpkgs
│   │
│   └── nix develop
│       ├── .                     # Enter dev shell
│       └── <flake>               # Dev shell from flake
│
├── Store Management
│   ├── nix-store
│   │   ├── -q --roots            # Show GC roots
│   │   ├── -q --requisites <path> # Show dependencies
│   │   ├── -q --referrers <path> # Show what depends on path
│   │   ├── --verify              # Verify store
│   │   ├── --repair              # Repair store
│   │   └── --optimize            # Optimize store (hardlink)
│   │
│   ├── nix-collect-garbage
│   │   ├── -d                    # Delete old generations
│   │   ├── --delete-older-than <days>d # Delete older than X days
│   │   └── --dry-run             # Show what would be deleted
│   │
│   └── nix store
│       ├── gc                    # Garbage collect
│       ├── diff-closures <old> <new> # Compare closures
│       ├── path-info <path>      # Show path info
│       └── verify                # Verify store
│
├── Channels (Legacy)
│   ├── nix-channel
│   │   ├── --add <url> <name>    # Add channel
│   │   ├── --remove <name>       # Remove channel
│   │   ├── --update              # Update channels
│   │   └── --list                # List channels
│   │
│   └── Common Channels
│       ├── nixos-unstable        # Latest packages
│       ├── nixos-24.05           # Stable release
│       └── nixpkgs-unstable      # Non-NixOS unstable
│
├── Configuration
│   ├── ~/.config/nix/nix.conf    # User config
│   ├── /etc/nix/nix.conf         # System config
│   │
│   ├── Common Settings
│   │   ├── experimental-features = nix-command flakes
│   │   ├── auto-optimise-store = true
│   │   ├── max-jobs = auto
│   │   └── trusted-users = root @wheel
│   │
│   └── Environment Variables
│       ├── NIX_PATH              # Package search path
│       ├── NIX_REMOTE            # Remote store
│       └── NIXPKGS_ALLOW_UNFREE  # Allow unfree packages
│
├── Common Patterns
│   ├── Package Installation
│   │   ├── nix-env -iA nixpkgs.firefox  # Install Firefox
│   │   ├── nix profile install nixpkgs#git # With flakes
│   │   └── nix shell nixpkgs#python3    # Temporary shell
│   │
│   ├── Development
│   │   ├── nix-shell -p nodejs npm      # Node.js dev environment
│   │   ├── nix develop                  # Project dev shell
│   │   └── nix-shell --run "python setup.py build"
│   │
│   ├── Building
│   │   ├── nix-build -A package         # Build package
│   │   ├── nix build .#package          # Build with flakes
│   │   └── nix run .#app                # Run application
│   │
│   └── Maintenance
│       ├── nix-collect-garbage -d       # Full cleanup
│       ├── nix-env --list-generations   # Check generations
│       └── nix store gc --dry-run       # Preview cleanup
│
├── Useful Files & Paths
│   ├── ~/.nix-profile/           # User profile
│   ├── /nix/store/              # Package store
│   ├── /nix/var/nix/profiles/   # System profiles
│   ├── ~/.nix-defexpr/          # Default expressions
│   ├── flake.nix                # Flake definition
│   ├── flake.lock               # Locked dependencies
│   ├── shell.nix                # Shell environment
│   └── default.nix              # Default expression
│
└── Tips & Tricks
    ├── Search Packages
    │   ├── nix search nixpkgs python
    │   └── https://search.nixos.org
    │
    ├── Temporary Environments
    │   ├── nix-shell -p git --run "git clone ..."
    │   └── nix shell nixpkgs#jq -c "jq --help"
    │
    ├── Rollback Safety
    │   ├── Every operation creates a generation
    │   ├── nix-env --rollback for quick undo
    │   └── Always test before committing
    │
    ├── Performance
    │   ├── Use --max-jobs for parallel builds
    │   ├── Enable auto-optimise-store
    │   └── Regular garbage collection
    │
    └── Debugging
        ├── nix-build --keep-failed      # Keep failed builds
        ├── nix-shell --pure             # Isolate environment
        ├── nix-instantiate --eval --strict # Debug expressions
        └── nix log <derivation>         # View build logs
```


## Quick Start Examples


### Install a package


```bash
nix-env -iA nixpkgs.firefox     # Legacy way
nix profile install nixpkgs#firefox  # Modern way
```


### Create development environment


```bash
nix-shell -p nodejs python3 git  # Temporary shell
nix develop                       # Project dev shell (with flake)
```


### Search and run packages


```bash
nix search nixpkgs python        # Search packages
nix run nixpkgs#cowsay -- "Hello Nix!"  # Run without installing
```


### Cleanup system


```bash
nix-collect-garbage -d          # Remove old generations
nix store gc                    # Garbage collect unused packages
```


多くの企業に利用され業界の「デファクトスタンダード（事実上の標準）」となっています。


## Ubuntu f993cdb399d64bebbaec608e5e68da1a

# Ubuntu


## Free distribution of Linux 446030dbcb07419683ac80b4822ea2dc

# Free distribution of Linux
CentOS
Ubuntu

## Paying distribution of Linux 077e320fd96348e5bbad14fcf30f18d8
## RHEL 8963ce39660b4c4b8213852c28743f14
# RHEL

**Red Hat Enterprise Linux**
## Paying distribution of Linux 077e320fd96348e5bbad14fcf30f18d8
# Paying distribution of Linux

**RHEL**
## Distribution of Linux 8db5597cdc3c45bd973cb4cafc126bd5
# Distribution of Linux
Free distribution of Linux
Paying distribution of Linux

# Android

## Root directories

### Arch Linux (FHS)
- /
- /bin
- /boot
- /dev
- /etc
- /home
- /lib
- /lib64
- /mnt
- /opt
- /proc
- /root
- /run
- /sbin
- /srv
- /sys
- /tmp
- /usr
- /var

### Android (typical)
- /
- /apex
- /data
- /dev
- /metadata
- /mnt
- /odm
- /proc
- /product
- /sys
- /system
- /vendor

# Mac OS

# Package management

## Linux

[Ubuntu Manpage:

       apt - command-line interface](https://manpages.ubuntu.com/manpages/xenial/man8/apt.8.html)

## Python

[pip](https://pypi.org/project/pip/)

[pip documentation v24.0](https://pip.pypa.io/en/stable/)

## Nest.js

[npm | Home](https://www.npmjs.com/)

| OS | Description |
| --- | --- |
| **Windows** | This is an operating system developed by Microsoft and is the most widely used today. It features a graphical user interface (GUI), allowing users to interact with the computer by using pointing devices like a mouse to perform actions on the screen. |
| **Mac OS** | This is an operating system developed by Apple, commonly used in creative fields like graphic design. It is also known as one of the pioneers of implementing a GUI. |
| **MS-DOS** | This is an operating system developed by Microsoft that was widely used before the rise of Windows. It features a character user interface (CUI), where users issue commands to the computer by typing text-based commands using a keyboard. |
| **UNIX** | This is an operating system frequently used in servers, designed to handle multiple users simultaneously. |
| **Linux** | This is a UNIX-compatible operating system. It is open-source software (the source code is publicly available), making it free to use. |

- Phylogenetics of OS
- List of OS
- RTOS

データが到着した瞬間に即座に処理するOS。

- 時間が決まってるタスクだけのシステムにおいて使われる。
- RTOSの主な特徴
1. **決定論的な動作**:
- RTOSは、タスクを実行するのにかかる最大時間が保証されています。これは、締め切りを逃すとシステムが失敗するようなリアルタイムアプリケーションにとって非常に重要です。
1. **最小限の遅延**:
- イベントとOSによる応答の間の時間が最小化されています。RTOSは、クイックなコンテキストスイッチや割り込み処理に最適化されています。
1. **タスクの優先順位**:
- タスクには優先順位が割り当てられ、RTOSは高い優先順位のタスクが低い優先順位のタスクよりも先に実行されるようにします。これを達成するために、プリエンプティブマルチタスクがよく使用されます。
1. **信頼性と予測可能性**:
- 一般的なOSがスループットの最大化を重視するのに対し、RTOSは信頼性とタイミングの予測可能性を重視します。これらは、リアルタイムアプリケーションでは非常に重要です。
- Developing an operating system (OS)

is a complex process that involves several stages, from initial design to implementation and testing. Here's an overview of the key steps involved in OS development:
Conceptual Design and Planning

- **Requirements Gathering**: Define the goals, features, and target hardware for the OS. This includes deciding on the types of devices it will run on, user interfaces, and the overall architecture (e.g., monolithic, microkernel, hybrid).
- **Architecture Design**: Choose the core components of the OS, such as the kernel, user interface, file system, process management, memory management, and device drivers. Decide on the abstraction layers and how these components will interact.
- **Programming Language Selection**: Choose the programming languages for development. C and C++ are commonly used for OS development due to their low-level control and efficiency. Assembly language is often used for hardware-specific tasks like bootloading and interrupt handling.
- **Kernel Development**
- **Bootloader Development**: Write a bootloader that initializes the hardware and loads the kernel into memory. This part is usually written in assembly language or a combination of assembly and C.
- **Kernel Development**: Develop the kernel, the core part of the OS responsible for managing hardware resources and providing basic services to applications. The kernel typically handles tasks like process management, memory management, file systems, and device drivers.
- **Process Management**: Implement the ability to create, manage, and terminate processes. This includes scheduling, context switching, and inter-process communication (IPC).
- **Memory Management**: Develop mechanisms for allocating and managing memory, including virtual memory, paging, and segmentation
- **Device Drivers**: Write drivers to control hardware devices like keyboards, mice, hard drives, and network cards. These drivers allow the OS to interact with hardware using a consistent interface.
- *File System**: Implement a file system that provides a way to store, retrieve, and manage files on storage devices.
### 3 System Services and User Interface   - System Calls: Provide a set of system calls that allow user programs to request services from the kernel, such as file operations, process control, and networking.   - Shell/Command Line Interface (CLI): Develop a command-line interface or shell that allows users to interact with the OS via text commands.   - Graphical User Interface (GUI): (Optional) Develop a graphical user interface that allows users to interact with the OS through visual elements like windows, icons, and menus
### 4 Application Layer   - Standard Libraries: Implement or integrate standard libraries that provide common functions and utilities needed by user applications, such as input/output, string manipulation, and math functions.   - Utility Programs: Develop or port essential utility programs, like text editors, file managers, and network utilities
### 5 Testing and Debugging   - Unit Testing: Test individual components of the OS (like the kernel, file system, and drivers) to ensure they function correctly.   - Integration Testing: Test how different components interact with each other to ensure the system is stable and functions as a whole.   - System Testing: Test the OS on target hardware to identify any issues that arise from the interaction with real-world devices and usage scenarios.   - Debugging: Use debugging tools to trace and fix bugs in the OS. This might involve hardware-level debugging for issues that occur in low-level code like the bootloader or kernel
### 6 Optimization   - Performance Optimization: Improve the performance of the OS by optimizing algorithms, reducing latency, and fine-tuning hardware interaction.   - Memory Optimization: Optimize memory usage to ensure the OS runs efficiently on the target hardware, especially if the hardware has limited resources
### 7 Documentation   - User Documentation: Provide manuals, guides, and help systems to assist users in understanding and using the OS.   - Developer Documentation: Document the code, APIs, and design decisions to assist future developers in maintaining and extending the OS
### 8 Release and Maintenance   - Beta Testing: Release the OS to a small group of users for beta testing, gather feedback, and fix any remaining issues.   - Public Release: Release the OS to the general public or target audience.   - Maintenance and Updates: Provide ongoing support, bug fixes, security patches, and updates to improve and evolve the OS
### 9 Open Source Contribution (Optional)   - If the OS is open-source, contributions from the community can help in improving and extending the OS. This involves setting up version control, code review processes, and community guidelines
### Tools and Resources Used in OS Development:   - Version Control Systems: Git, Mercurial   - Compilers: GCC (GNU Compiler Collection), Clang   - Debugging Tools: GDB (GNU Debugger), LLDB   - Build Systems: Make, CMake   - Emulators/Virtual Machines: QEMU, VirtualBox, VMware for testing   - Integrated Development Environments (IDEs): Eclipse, Visual Studio Code, or even text editors like Vim or Emacs
Developing an operating system is a challenging task that requires deep knowledge of computer architecture, programming, and system design. It can take years of development, depending on the complexity and the size of the development team.
コンピュータは様々なハードウェアが連携して動く。メモリは編集中のデータを保持、ハードディスクには作成したファイルが保存されている。
コンピュータをコンピュータとして使えるようにするソフトウェア。

## package managers

## nix


# arch

Arch Linux のキー割り当て・キーリマップ(setxkbmap, xmodmap, udev/hwdb, i3, GNOME, KDE, Xfce, sxhkd)は [xkb.md](../xkb/) を参照。

## assembly

アセンブリ言語の一覧と分類は [assembly-languages.md](../../../en/blog/assembly-language/) に分割した。
