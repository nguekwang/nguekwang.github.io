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
