---
title: 広義のOS（基本ソフトウェア）
---

コンピュータを使えるようにするために必要な機能を提供する、さまざまなソフトウェアコンポーネントを含むものが広義のOS。

---

## 構成要素

- 制御プログラム（カーネル、狭義のOS）
- 言語プロセッサ
- サービスプログラム
  - プロセススケジューラ
  - ファイルシステム
  - デバイス管理

## ソフトウェアの分類

- 言語プロセッサ
- サービスプログラム：コンピュータの機能を補う、補助的なプログラム。ユーティリティ、ファイル圧縮プログラムなど。
- [ジョブ制御言語](https://en.m.wikipedia.org/wiki/Job_Control_Language)

## OSの類型（Typology）

| OS | 説明 |
| --- | --- |
| **Windows** | Microsoftが開発したOSで、最も広く使われている。GUIを備え、マウス等のポインティングデバイスで操作する。 |
| **Mac OS** | Appleが開発したOSで、グラフィックデザイン等クリエイティブ分野でよく使われる。GUI実装のパイオニアの一つ。 |
| **MS-DOS** | Windows普及以前に広く使われていたMicrosoft製OS。CUI（キーボードでテキストコマンドを入力）が特徴。 |
| **UNIX** | 複数ユーザを同時に扱えるよう設計された、サーバでよく使われるOS。 |
| **Linux** | UNIX互換のOS。オープンソースソフトウェア（ソースコードが公開されている）であり、無料で使える。 |

### RTOS（Real-Time OS）

データが到着した瞬間に即座に処理するOS。時間が決まっているタスクだけのシステムにおいて使われる。

**主な特徴**

1. **決定論的な動作**：タスクを実行するのにかかる最大時間が保証されている。締め切りを逃すとシステムが失敗するようなリアルタイムアプリケーションにとって非常に重要。
2. **最小限の遅延**：イベントとOSによる応答の間の時間が最小化されている。RTOSは、クイックなコンテキストスイッチや割り込み処理に最適化されている。
3. **タスクの優先順位**：タスクには優先順位が割り当てられ、RTOSは高い優先順位のタスクが低い優先順位のタスクよりも先に実行されるようにする。これを達成するために、プリエンプティブマルチタスクがよく使用される。
4. **信頼性と予測可能性**：一般的なOSがスループットの最大化を重視するのに対し、RTOSは信頼性とタイミングの予測可能性を重視する。

## OS開発のステップ（概要）

1. **概念設計と計画**
   - 要件収集：目標・機能・対象ハードウェア・アーキテクチャ（モノリシック、マイクロカーネル、ハイブリッド等）を決める
   - アーキテクチャ設計：カーネル、UI、ファイルシステム、プロセス管理、メモリ管理、デバイスドライバなど中核コンポーネントを選定
   - プログラミング言語の選定：C/C++が低レベル制御と効率性から一般的。ブートローダや割り込み処理にはアセンブリも使う
2. **カーネル開発**
   - ブートローダ開発
   - カーネル開発（プロセス管理、メモリ管理、ファイルシステム、デバイスドライバ）
   - プロセス管理（スケジューリング、コンテキストスイッチ、IPC）
   - メモリ管理（仮想メモリ、ページング、セグメンテーション）
   - デバイスドライバ
   - ファイルシステム
3. **システムサービスとユーザインタフェース**
   - システムコール、シェル/CLI、GUI（任意）
4. **アプリケーション層**
   - 標準ライブラリ、ユーティリティプログラム
5. **テストとデバッグ**
   - 単体テスト、結合テスト、システムテスト、デバッグ
6. **最適化**
   - 性能の最適化、メモリの最適化
7. **ドキュメント**
   - ユーザ向けドキュメント、開発者向けドキュメント
8. **リリースと保守**
   - ベータテスト、一般リリース、保守と更新
9. **オープンソースへの貢献（任意）**

**OS開発で使用されるツールとリソース**

バージョン管理（Git、Mercurial）、コンパイラ（GCC、Clang）、デバッグツール（GDB、LLDB）、ビルドシステム（Make、CMake）、エミュレータ/VM（QEMU、VirtualBox、VMware）、IDE（Eclipse、VS Code、Vim、Emacs）。

## プログラムとは

プロセスより大きい概念で、命令・データをまとめたもの。

1. プログラミングで言えば
   - コンパイラ言語ならビルド後（コンパイル後）
   - インタプリタ言語（スクリプト言語）ならソースコードそのもの
2. 具体例
   - カーネルもプログラム
   - システム内のすべてのプロセスが共有するリソースを一元管理して、システム上で動作するプロセスに配分するプログラム
   - プロセスがどんなシステムコールを発行するかは、`strace`コマンドによって確認できる。

**ライブラリ**

- 標準Cライブラリ、ラッパー関数
- 静的ライブラリ（オブジェクト）
- 共有ライブラリ

**プログラムの性質**

- 再配置可能（relocatable）プログラム：主記憶装置上のどこに配置しても実行可能な性質。
- 再使用（reusable）プログラム：主記憶装置上にロードされて、処理が終了したあとも再ロードせずに繰り返し正しく使えるプログラム。
  - 再入可能（reentrant）プログラム：複数プログラムから要求されても大丈夫なプログラム。
- 再帰的（recursive）プログラム：実行中に自分自身を呼び出すことができるプログラム。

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

「**PORT**」とは何か。
オペレーティングシステムの文脈におけるポートは、主に**デバイス管理**と**ネットワーク通信**に関係するが、他の機能にも影響を及ぼし得る。以下に、挙げられた各機能とポートとの関わりを示す。

1. **プロセス管理**：
   - ポート自体がプロセスを直接管理するわけではないが、プロセス間通信（IPC）を可能にする。例えば、プロセスは特定のポートを用いてネットワークソケット経由で通信し、データを送受信できる。

2. **メモリ管理**：
   - ポートはメモリ管理に直接関係しない。ただし、プロセスがネットワークポート経由で通信する際、OSは送受信されるデータのためにメモリを割り当てる必要がある。

3. **ファイルシステム管理**：
   - メモリ管理と同様に、ポートがファイルを直接管理するわけではない。ただし、ネットワークサービス（FTPサーバやHTTPサーバなど）はポートを用いてネットワーク経由でファイルを転送し、ファイルシステムとやり取りしてファイルの読み書きを行う。

4. **デバイス管理**：
   - ポートはここで極めて重要であり、OSがハードウェアデバイスと通信することを可能にする。例えば、プリンタがコンピュータに接続されている場合、OSは特定のポートを用いて印刷ジョブをプリンタに送る。

5. **ユーザインタフェース**：
   - ポートはユーザインタフェースに直接関係しないが、ユーザが操作するアプリケーションは、ネットワークポートを用いてサービス（オンラインゲームやWebアプリケーションなど）に接続することがある。これらのアプリケーションのUIは、こうした接続を通じてユーザの入出力を管理する。

6. **セキュリティとアクセス制御**：
   - ポートはセキュリティにとって不可欠である。OSはどのアプリケーションがどのポートを使用できるかを管理する必要があり、これらのポートへのアクセスを制御するためにファイアウォールを用いることが多い。これにより、ネットワークサービスへの不正アクセスを防止できる。

### まとめ：
ポートは主にデバイス管理とネットワーク通信に関与し、アプリケーションやプロセスが互いに、またハードウェアとやり取りすることを可能にする。データ転送やリソースへのアクセスを容易にすることで、他のOS機能にも間接的に影響を与える。さらに質問がある場合や、特定の側面をより深く掘り下げたい場合は、知らせてほしい。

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


# アーキテクチャの種類


### 1 ハーバード・アーキテクチャ

- **説明：** 命令とデータの両方に単一のメモリ空間を用いるフォン・ノイマン・アーキテクチャとは異なり、ハーバード・アーキテクチャはこれらを2つの別個のメモリ空間に分離する。これにより命令メモリとデータメモリへの同時アクセスが可能となり、速度と効率の向上につながる可能性がある。
- **用途：** 速度と単純さが重要となる組込みシステム、マイクロコントローラ、デジタル信号処理（DSP）システムでよく用いられる。

### 2 修正ハーバード・アーキテクチャ

- **説明：** フォン・ノイマン・アーキテクチャとハーバード・アーキテクチャのハイブリッドである修正ハーバード・アーキテクチャは、命令とデータに別々のキャッシュを用いるが、主記憶は共有する。この手法は両アーキテクチャの利点の均衡を図るもので、速度の向上を維持しつつメモリ管理を単純化する。
- **用途：** 命令メモリとデータメモリを完全に分離することなく性能を向上できるため、パーソナルコンピュータやスマートフォンに搭載されるものなど、現代のCPUで広く用いられている。

### 3 データフロー・アーキテクチャ

- **説明：** フォン・ノイマン・モデルのように命令を逐次実行するのではなく、データフロー・アーキテクチャでは入力データが利用可能になった時点で直ちに命令を実行する。これはデータ駆動型の手法によって実現され、実行順序はデータ依存関係によって決まる。
- **用途：** 主に研究環境、特殊な並列処理、一部の実験的又は高性能な計算の場面で用いられる。

### 4 量子コンピューティング・アーキテクチャ

- **説明：** このアーキテクチャは量子力学の原理を利用し、複数の状態を同時に取り得る（重ね合わせ）とともに互いにもつれ合う量子ビット（qubit）を用いる。これにより、量子コンピュータは特定の計算を古典コンピュータよりもはるかに高速に実行できる。
- **用途：** 量子コンピューティングは実験段階にあるが、暗号、最適化問題、複雑なシミュレーションへの応用が期待されている。

### 5 セル・オートマトン・アーキテクチャ
- **説明：** セル・オートマトンは、近傍のセルの状態に基づく一連の規則に従って状態を変化させるセルの格子を用いる。このアーキテクチャは高度に並列的であり、物理系のシミュレーションなど特定の種類の計算に利用できる。
- **用途：** 物理シミュレーション、パターン認識、特定の種類の並列処理などの研究分野。

### 6 ニューラルネットワーク・アーキテクチャ（ニューロモルフィック・コンピューティング）
- **説明：** このアーキテクチャは人間の脳の構造と機能に着想を得たものである。人工ニューロンとシナプスを用いて、神経回路網を模倣する方法で情報を処理する。ニューロモルフィック・コンピューティングのアーキテクチャは、画像認識や機械学習などのタスク向けに設計されている。
- **用途：** AIや機械学習のアプリケーションで、特にパターン認識、意思決定、大量の非構造化データの処理を必要とするタスクに用いられる。

### 7 シストリック・アレイ・アーキテクチャ
- **説明：** シストリック・アレイは、律動的に計算を行いながらシステム内でデータを受け渡すプロセッサのネットワークである。行列乗算や、信号処理及び科学技術計算で一般的なその他の演算など、特定の並列計算向けに設計されている。
- **用途：** デジタル信号処理（DSP）、線形代数、機械学習の高速化のための専用ハードウェアで一般的に用いられる。

### 8 再構成可能コンピューティング・アーキテクチャ
- **説明：** このアーキテクチャでは、特定の計算上の要求に合わせてハードウェア構成を動的に変更できる。FPGA（Field-Programmable Gate Array）は再構成可能コンピューティングの一般的な例である。
- **用途：** 実験的な構成、プロトタイピング、特定の高性能計算の場面など、柔軟性と計算モデルを迅速に変更できる能力が重要となる用途で用いられる。

これらの各アーキテクチャは異なる計算上の問題と要件に対応しており、それぞれ固有の利点とトレードオフを持つ。

# フォン・ノイマン
# フォン・ノイマン・アーキテクチャ
前から一つずつ取り出して命令を実行していく。
## 逐次制御方式
量子コンピュータ
# フォン・ノイマン・アーキテクチャ
前から一つずつ取り出して命令を実行していく。

## プログラム内蔵方式
CPUとやりとりを行うのは主記憶装置だけ。
プログラムは補助記憶装置に入れておく、という方式。
## 逐次制御方式
量子コンピュータ

# Linuxディストリビューション

Linuxディストリビューションには2種類ある。Arch linuxとそれ以外である ---

## Ubuntu
## ちなみに私はArchを使っている
## SUSU
## RedHat
## Debian
## Gentoo
## Void
## Manjaro
## Mint
## LFS（Linux from scratch）
## NixOS
https://en.wikipedia.org/wiki/NixOS

## CentOS
多くの企業に利用され業界の「デファクトスタンダード（事実上の標準）」となっている。

CentOSは企業サーバーでの採用率が高いLinux系のOSである。無償で使える上に安定性が非常に高いことからサーバーOSとして適しており、多くの企業から支持されている。

しかしながら、2020年には開発方針の大幅な変更が公式から発表され、利用企業が混乱する事態となった。この記事では、CentOSの特徴や概要といった基本から方針転換の概要についてわかりやすく解説する。その上で、CentOSを継続して利用するか判断する際のポイントも紹介するので、CentOSについて知りたい方は参考にされたい。

無料のLinuxディストリビューション
Ubuntu

有料のLinuxディストリビューション
**RHEL**


# DOSコマンドプロンプト

MS-DOSプロンプトとWindowsのコマンドプロンプトで使用できるコマンド
MS-DOS
まだマウスが一般的でなかった頃のもの

Windows以前


[DOS/コマンドプロンプト コマンド一覧 - Programming Field](https://www.pg-fl.jp/program/dos/doscmd/)

# OSの種類
# Android
Linuxベース、仮想fs

# DOSコマンドプロンプト
# DOSコマンドプロンプト
MS-DOSプロンプトとWindowsのコマンドプロンプトで使用できるコマンド
[DOS/コマンドプロンプト コマンド一覧 - Programming Field](https://www.pg-fl.jp/program/dos/doscmd/)

# dos
# DOS
MS-DOS
まだマウスが一般的でなかった頃のもの
Windows以前
DOSコマンドプロンプト
iOS、MacOS

## Android OS
# Android OS
## dos
## DOSコマンドプロンプト
# DOSコマンドプロンプト
MS-DOSプロンプトとWindowsのコマンドプロンプトで使用できるコマンド
[DOS/コマンドプロンプト コマンド一覧 - Programming Field](https://www.pg-fl.jp/program/dos/doscmd/)

## dos
# DOS
MS-DOS
まだマウスが一般的でなかった頃のもの
Windows以前
DOSコマンドプロンプト

## iOS

# iOS


## Mac OS

# Mac OS


## Unix Linux

## Linuxのディストリビューション 8db5597cdc3c45bd973cb4cafc126bd5

## 無料のLinuxディストリビューション 446030dbcb07419683ac80b4822ea2dc

## CentOS e0018ec082be4a079399cbc9f6d9c8d0

# CentOS

# NixOS

## tcs

# Nixパッケージマネージャ チートシート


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


## クイックスタートの例


### パッケージのインストール


```bash
nix-env -iA nixpkgs.firefox     # Legacy way
nix profile install nixpkgs#firefox  # Modern way
```


### 開発環境の作成


```bash
nix-shell -p nodejs python3 git  # Temporary shell
nix develop                       # Project dev shell (with flake)
```


### パッケージの検索と実行


```bash
nix search nixpkgs python        # Search packages
nix run nixpkgs#cowsay -- "Hello Nix!"  # Run without installing
```


### システムのクリーンアップ


```bash
nix-collect-garbage -d          # Remove old generations
nix store gc                    # Garbage collect unused packages
```


多くの企業に利用され業界の「デファクトスタンダード（事実上の標準）」となっている。


## Ubuntu f993cdb399d64bebbaec608e5e68da1a

# Ubuntu


## 無料のLinuxディストリビューション 446030dbcb07419683ac80b4822ea2dc

# 無料のLinuxディストリビューション
CentOS
Ubuntu

## 有料のLinuxディストリビューション 077e320fd96348e5bbad14fcf30f18d8
## RHEL 8963ce39660b4c4b8213852c28743f14
# RHEL

**Red Hat Enterprise Linux**
## 有料のLinuxディストリビューション 077e320fd96348e5bbad14fcf30f18d8
# 有料のLinuxディストリビューション

**RHEL**
## Linuxのディストリビューション 8db5597cdc3c45bd973cb4cafc126bd5
# Linuxのディストリビューション
無料のLinuxディストリビューション
有料のLinuxディストリビューション

# Android

## ルートディレクトリ

### Arch Linux（FHS）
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

### Android（典型例）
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

# パッケージ管理

## Linux

[Ubuntuマニュアルページ：

       apt - コマンドラインインタフェース](https://manpages.ubuntu.com/manpages/xenial/man8/apt.8.html)

## Python

[pip](https://pypi.org/project/pip/)

[pipドキュメント v24.0](https://pip.pypa.io/en/stable/)

## Nest.js

[npm | ホーム](https://www.npmjs.com/)

| OS | 説明 |
| --- | --- |
| **Windows** | Microsoftが開発したオペレーティングシステムであり、今日最も広く使われている。グラフィカルユーザインタフェース（GUI）を備え、ユーザはマウスなどのポインティングデバイスを用いて画面上で操作を行うことで、コンピュータとやり取りできる。 |
| **Mac OS** | Appleが開発したオペレーティングシステムであり、グラフィックデザインなどのクリエイティブ分野でよく使われる。GUIを実装した先駆者の一つとしても知られる。 |
| **MS-DOS** | Microsoftが開発したオペレーティングシステムであり、Windowsの台頭以前に広く使われていた。キャラクタユーザインタフェース（CUI）を特徴とし、ユーザはキーボードを用いてテキストベースのコマンドを入力することで、コンピュータに命令を与える。 |
| **UNIX** | 複数のユーザを同時に扱えるよう設計された、サーバでよく使われるオペレーティングシステムである。 |
| **Linux** | UNIX互換のオペレーティングシステムである。オープンソースソフトウェア（ソースコードが公開されている）であるため、無料で使用できる。 |

- OSの系統学
- OSの一覧
- RTOS

データが到着した瞬間に即座に処理するOS。

- 時間が決まっているタスクだけのシステムにおいて使われる。
- RTOSの主な特徴
1. **決定論的な動作**：
- RTOSは、タスクを実行するのにかかる最大時間が保証されている。これは、締め切りを逃すとシステムが失敗するようなリアルタイムアプリケーションにとって非常に重要である。
1. **最小限の遅延**：
- イベントとOSによる応答の間の時間が最小化されている。RTOSは、クイックなコンテキストスイッチや割り込み処理に最適化されている。
1. **タスクの優先順位**：
- タスクには優先順位が割り当てられ、RTOSは高い優先順位のタスクが低い優先順位のタスクよりも先に実行されるようにする。これを達成するために、プリエンプティブマルチタスクがよく使用される。
1. **信頼性と予測可能性**：
- 一般的なOSがスループットの最大化を重視するのに対し、RTOSは信頼性とタイミングの予測可能性を重視する。これらは、リアルタイムアプリケーションでは非常に重要である。
- オペレーティングシステム（OS）の開発

は、初期設計から実装、テストに至るまでの複数の段階を含む複雑なプロセスである。以下に、OS開発における主要なステップの概要を示す。
概念設計と計画

- **要件収集**：OSの目標、機能、対象ハードウェアを定義する。これには、OSを動作させるデバイスの種類、ユーザインタフェース、全体的なアーキテクチャ（例：モノリシック、マイクロカーネル、ハイブリッド）の決定が含まれる。
- **アーキテクチャ設計**：カーネル、ユーザインタフェース、ファイルシステム、プロセス管理、メモリ管理、デバイスドライバなど、OSの中核コンポーネントを選定する。抽象化層と、これらのコンポーネントがどのように相互作用するかを決定する。
- **プログラミング言語の選定**：開発に用いるプログラミング言語を選定する。CとC++は低レベルの制御が可能で効率が良いため、OS開発で一般的に用いられる。ブートローディングや割り込み処理などハードウェア固有のタスクには、アセンブリ言語がよく用いられる。
- **カーネル開発**
- **ブートローダ開発**：ハードウェアを初期化し、カーネルをメモリにロードするブートローダを作成する。この部分は通常、アセンブリ言語、又はアセンブリとCの組合せで記述される。
- **カーネル開発**：ハードウェア資源を管理し、アプリケーションに基本的なサービスを提供するOSの中核部分であるカーネルを開発する。カーネルは通常、プロセス管理、メモリ管理、ファイルシステム、デバイスドライバなどのタスクを担う。
- **プロセス管理**：プロセスを生成、管理、終了する機能を実装する。これにはスケジューリング、コンテキストスイッチ、プロセス間通信（IPC）が含まれる。
- **メモリ管理**：仮想メモリ、ページング、セグメンテーションを含む、メモリの割当てと管理の仕組みを開発する
- **デバイスドライバ**：キーボード、マウス、ハードディスク、ネットワークカードなどのハードウェアデバイスを制御するドライバを作成する。これらのドライバにより、OSは一貫したインタフェースを用いてハードウェアとやり取りできる。
- *ファイルシステム**：記憶装置上のファイルを保存、取得、管理する手段を提供するファイルシステムを実装する。
### 3 システムサービスとユーザインタフェース   - システムコール：ファイル操作、プロセス制御、ネットワークなど、ユーザプログラムがカーネルにサービスを要求できるようにする一連のシステムコールを提供する。   - シェル/コマンドラインインタフェース（CLI）：ユーザがテキストコマンドを介してOSとやり取りできるコマンドラインインタフェース又はシェルを開発する。   - グラフィカルユーザインタフェース（GUI）：（任意）ウィンドウ、アイコン、メニューなどの視覚的要素を通じてユーザがOSとやり取りできるグラフィカルユーザインタフェースを開発する
### 4 アプリケーション層   - 標準ライブラリ：入出力、文字列操作、数学関数など、ユーザアプリケーションが必要とする共通の関数やユーティリティを提供する標準ライブラリを実装又は統合する。   - ユーティリティプログラム：テキストエディタ、ファイルマネージャ、ネットワークユーティリティなどの基本的なユーティリティプログラムを開発又は移植する
### 5 テストとデバッグ   - 単体テスト：OSの個々のコンポーネント（カーネル、ファイルシステム、ドライバなど）が正しく機能することを確認するためにテストする。   - 結合テスト：異なるコンポーネントが互いにどのように相互作用するかをテストし、システムが安定して全体として機能することを確認する。   - システムテスト：対象ハードウェア上でOSをテストし、実際のデバイスや利用シナリオとの相互作用から生じる問題を特定する。   - デバッグ：デバッグツールを用いてOSのバグを追跡し修正する。ブートローダやカーネルなどの低レベルのコードで発生する問題については、ハードウェアレベルのデバッグが必要になる場合がある
### 6 最適化   - 性能の最適化：アルゴリズムの最適化、遅延の削減、ハードウェアとのやり取りの微調整によってOSの性能を向上させる。   - メモリの最適化：特にハードウェアの資源が限られている場合に、OSが対象ハードウェア上で効率的に動作するようメモリ使用量を最適化する
### 7 ドキュメント   - ユーザ向けドキュメント：ユーザがOSを理解し使用するのを支援するマニュアル、ガイド、ヘルプシステムを提供する。   - 開発者向けドキュメント：将来の開発者がOSを保守・拡張するのを支援するため、コード、API、設計上の判断を文書化する
### 8 リリースと保守   - ベータテスト：少数のユーザにOSをリリースしてベータテストを行い、フィードバックを収集して残りの問題を修正する。   - 一般リリース：一般の利用者又は対象ユーザにOSをリリースする。   - 保守と更新：OSを改善・発展させるため、継続的なサポート、バグ修正、セキュリティパッチ、更新を提供する
### 9 オープンソースへの貢献（任意）   - OSがオープンソースである場合、コミュニティからの貢献がOSの改善と拡張に役立つ。これには、バージョン管理、コードレビューのプロセス、コミュニティガイドラインの整備が含まれる
### OS開発で使用されるツールとリソース：   - バージョン管理システム：Git、Mercurial   - コンパイラ：GCC（GNU Compiler Collection）、Clang   - デバッグツール：GDB（GNU Debugger）、LLDB   - ビルドシステム：Make、CMake   - エミュレータ/仮想マシン：テスト用のQEMU、VirtualBox、VMware   - 統合開発環境（IDE）：Eclipse、Visual Studio Code、あるいはVimやEmacsなどのテキストエディタ
オペレーティングシステムの開発は、コンピュータアーキテクチャ、プログラミング、システム設計に関する深い知識を必要とする困難な作業である。複雑さや開発チームの規模によっては、開発に何年もかかることがある。
コンピュータは様々なハードウェアが連携して動く。メモリは編集中のデータを保持、ハードディスクには作成したファイルが保存されている。
コンピュータをコンピュータとして使えるようにするソフトウェア。

## パッケージマネージャ

## nix


# arch

Arch Linuxのキー割り当て・キーリマップ（setxkbmap、xmodmap、udev/hwdb、i3、GNOME、KDE、Xfce、sxhkd）は[xkb.md](../xkb/)を参照。

## アセンブリ

アセンブリ言語の一覧と分類は[assembly-languages.md](../assembly-language/)に分割した。
