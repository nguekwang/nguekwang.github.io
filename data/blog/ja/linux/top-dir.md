---
title: Linuxのトップレベルディレクトリ
---

## `/usr`「Unix System Resources」

## `/bin`「Binary」

実行可能ファイルがたくさん入っています。
`/bin` に格納されていない一部の実行可能ファイルが使用される

## `/sbin`

## `/lib`「32ビットアーキテクチャ用ライブラリ」

## `/lib64`「64ビットアーキテクチャ用ライブラリ」

## `/boot`

```plain
/boot/
├── EFI/
├── grub/
├── loader/
├── vmlinuz-linux
├── initramfs-linux.img
├── initramfs-linux-fallback.img
├── System.map-linux
└── config-linux
```

| 名前/種類 | 説明 |
| :--- | :--- |
| `vmlinuz-linux`（または `vmlinuz-<version>`）| **Linuxカーネルイメージ**。ブートローダーがメモリに読み込む、圧縮されたLinuxカーネルのバイナリである。 |
| `initramfs-linux.img`（または `initramfs-linux-fallback.img` などの類似ファイル） | **初期RAMファイルシステム（initramfs/initrd）イメージ**。ブート初期段階で実際のルートファイルシステムをマウントするために必要なドライバとスクリプトを含む。 |
| `EFI/`（フォルダ） | 一部の構成における **EFIシステムパーティション（ESP）のマウントポイント**。EFIブートローダーと関連するファームウェアファイルを含む（`/boot` がESPにマウントされている場合）。 |
| `loader/`（フォルダ） | **systemd-boot**（インストールされている場合）が、ブートローダーの設定ファイルとエントリを格納するために使用する。 |
| `grub/`（フォルダ） | **GRUBブートローダー**の設定ファイルとモジュールを含む（GRUBがインストールされている場合）。 |
| `System.map-<version>` | カーネルのシンボルテーブルファイル。デバッグやカーネル開発に役立つ。 |
| `config-<version>` | カーネルのビルドに使用されたオプションを示すカーネル設定ファイル。 |

vml — Virtual Memory Linuxの略

lin — Linuxに由来

z — ファイルが圧縮されていること（通常はgzipによる）を意味する

## `/root`

`root` ユーザーのホームディレクトリ。

```bash
whoami
root

echo $USER
root

echo $HOME
/root
```

## `/dev`

### ブロックデバイス

SATA/SCSIディスク `/dev/sd[a-z]`、`/dev/sd[a-z][0-9]` `a-z = disk, number = partition`
NVMeドライブ `/dev/nvme[0-9]n[0-9]p[0-9]` `High-speed SSDs`
MMC/SDカード `/dev/mmcblkX`、`/dev/mmcblkXpY` `Used in embedded systems`
ループバックデバイス `/dev/loopX` `Mount disk images as block devices`
デバイスマッパー `/dev/mapper/*` `LVM, cryptsetup, etc.`
光学ドライブ `/dev/sr0`、`/dev/cdrom` `CD/DVD drives`
RAMディスク `/dev/ramX` `Simulated block devices`

### キャラクタデバイス

仮想コンソール `/dev/tty[1-9]` `Ctrl+Alt+F1..F6 terminals`
疑似端末 `/dev/pts/[0-9]+` `Used by terminal emulators`
制御端末 `/dev/tty`、`/dev/console` `Bound to foreground session`
シリアルポート `/dev/ttyS[0-9]` `Hardware serial interfaces`
USBシリアル `/dev/ttyUSB[0-9]` `USB-to-serial adapters`

### 入出力デバイス

キーボード、マウス `/dev/input/eventX` `Low-level input events`
ジョイスティック `/dev/input/jsX` `Game controllers`
タッチパッド `/dev/input/mouseX` `Often symlinked to mice`

ALSAサウンドデバイス `/dev/snd/*` `Audio input/output via ALSA`
OSSデバイス `/dev/dsp`、`/dev/mixer` `Legacy interfaces`
ビデオキャプチャ `/dev/videoX` `Webcams, capture cards (V4L2)`

### ネットワークデバイス

### 疑似デバイス

Null/Zero/Full `/dev/null`、`/dev/zero`、`/dev/full` `Always-empty, zeros, or errors`
乱数源 `/dev/random`、`/dev/urandom` `Entropy generators`
時刻/クロック `/dev/rtc`、`/dev/ptmx` `Real-time clock, PTY master`

### 特殊デバイス

## `/run`

`/run` はRAMベース（`tmpfs`）のファイルシステムであり、メモリ上にのみ存在し、再起動時に消去される。

### `/opt`

サードパーティや企業のアプリケーションの実行ファイルがすべて入っているディレクトリ。
`which` コマンドを実行すると `/usr` の中にあるので、
「`/opt` じゃなくて `/usr` にあるのではないか？」と勘違いするかもしれない。


```shell
~ ❯ which google-chrome-stable
/usr/bin/google-chrome-stable
```


しかし、下記の通り `/usr` 内のソースコードを読むと、
実際には `/opt` 内のアプリケーションをシェル内で実行していることがわかる。


```shell
~ ❯ cat /usr/bin/google-chrome-stable
#!/bin/bash

XDG_CONFIG_HOME=${XDG_CONFIG_HOME:-~/.config}

# Allow users to override command-line options
if [[ -f $XDG_CONFIG_HOME/chrome-flags.conf ]]; then
    CHROME_USER_FLAGS="$(grep -v '^#' $XDG_CONFIG_HOME/chrome-flags.conf)"
fi

# Launch
exec /opt/google/chrome/google-chrome $CHROME_USER_FLAGS "$@"
```

# ファイル


## layout: '@layout/Layout.astro'


# `bin`


binary(ゼロイチの、二進数の)の略。Linuxで実行できるコマンドのコードは大抵ここにある。


# `boot`


OSを始める(bootする)為の処理がここにある。


# `dev`


deviceの略。


# `etc`


全てのプログラムで要る設定が書かれたファイルがここにある。


# `home`


現在のユーザのホームディレクトリに飛ぶ、ショートカットのようなもの。


```plain text
usr_name@dev_name:/$ home
>> path/to/usr_home
```


# `lib` `lib32` `lib64` `libx32`


libraryの略。binとsbinの下位階層のバイナリファイルがここにある。


# `media`


# `mnt`


# `opt`


# `proc`


# `root`


# `run`


# `sbin`


# `srv`


# `sys`


# `tmp`


# `usr`


# `var`


# `init`


# `lost+found`

# ファイルシステム階層標準


## freedesktop.org（fd.o）、X Desktop Group（XDG）


相互運用性と共有基盤技術
[https://www.freedesktop.org/](https://www.freedesktop.org/)
[https://share.google/4MMnNQLn5RG3x3JDW](https://share.google/4MMnNQLn5RG3x3JDW)


## ユーザー固有


### `$HOME`


`$HOME` は異なるアーキテクチャのシステム間で共有される可能性があるため、コンパイル済みバイナリを `$HOME/.local/bin` にインストールすると、アーキテクチャの異なるシステムで使用した際に問題が生じうる。


### `$XDG_CONFIG_HOME`


`$HOME/.config`
設定ファイル


### `$XDG_DATA_HOME`


`$HOME/.local/share`
データファイル


### `$XDG_STATE_HOME`


`$HOME/.local/state`
状態ファイル
以下のような状態データ

- （アプリケーションの）再起動をまたいで保持されるべきもの
- ユーザーにとって重要性や可搬性が十分でないもの

操作履歴

- ログ
- 履歴
- 最近使用したファイル

再起動時に再利用できるアプリケーションの現在の状態

- ビュー
- レイアウト
- 開いているファイル
- 取り消し（undo）履歴

### `$HOME/.local/bin`（`$PATH`）


実行可能ファイル


### `$XDG_RUNTIME_DIR`


ウィンドウシステム
ディスプレイサーバープロトコル


### $XDG_DATA_DIRS


データファイルを検索するベースディレクトリの、優先順位付きの集合

- $XDG_DATA_HOME に加えて
- コロン「:」で区切る必要がある。
- /usr/local/share/:/usr/share/

### $XDG_CONFIG_DIRS


設定ファイルを検索するベースディレクトリの、優先順位付きの集合

- $XDG_CONFIG_HOME に加えて
- コロン「:」で区切る必要がある。
- /etc/xdg

### X Window System（X11、または単にX）


ビットマップディスプレイ向けの


### Wayland


ディスプレイサーバーとそのクライアント間の通信を規定する

## freedesktop.org（fd.o）、X Desktop Group（XDG）
相互運用性と共有基盤技術
https://www.freedesktop.org/
https://share.google/4MMnNQLn5RG3x3JDW
## ユーザー固有
### `$HOME`
`$HOME` は異なるアーキテクチャのシステム間で共有される可能性があるため、コンパイル済みバイナリを `$HOME/.local/bin` にインストールすると、アーキテクチャの異なるシステムで使用した際に問題が生じうる。
### `$XDG_CONFIG_HOME`
`$HOME/.config`
設定ファイル
### `$XDG_DATA_HOME`
`$HOME/.local/share`
データファイル
### `$XDG_STATE_HOME`
`$HOME/.local/state`
状態ファイル
以下のような状態データ
- （アプリケーションの）再起動をまたいで保持されるべきもの
- ユーザーにとって重要性や可搬性が十分でないもの

操作履歴
- ログ
- 履歴
- 最近使用したファイル

再起動時に再利用できるアプリケーションの現在の状態
- ビュー
- レイアウト
- 開いているファイル
- 取り消し（undo）履歴
### `$HOME/.local/bin`（`$PATH`）
実行可能ファイル

### `$XDG_RUNTIME_DIR`

ウィンドウシステム
ディスプレイサーバープロトコル

### $XDG_DATA_DIRS
データファイルを検索するベースディレクトリの、優先順位付きの集合
- $XDG_DATA_HOME に加えて
- コロン「:」で区切る必要がある。
- /usr/local/share/:/usr/share/

### $XDG_CONFIG_DIRS
設定ファイルを検索するベースディレクトリの、優先順位付きの集合
- $XDG_CONFIG_HOME に加えて
- コロン「:」で区切る必要がある。
- /etc/xdg

### X Window System（X11、または単にX）
ビットマップディスプレイ向けの
### Wayland
ディスプレイサーバーとそのクライアント間の通信を規定する

# `bin`
binary(ゼロイチの、二進数の)の略。Linuxで実行できるコマンドのコードは大抵ここにある。
# `boot`
OSを始める(bootする)為の処理がここにある。
# `dev`
deviceの略。
# `etc`
全てのプログラムで要る設定が書かれたファイルがここにある。
# `home`
現在のユーザのホームディレクトリに飛ぶ、ショートカットのようなもの。
```
usr_name@dev_name:/$ home
>> path/to/usr_home
```
# `lib` `lib32` `lib64` `libx32`
libraryの略。binとsbinの下位階層のバイナリファイルがここにある。
# `media`

# `mnt`
# `opt`
### `/opt`

サードパーティや企業のアプリケーションの実行ファイルがすべて入っているディレクトリ。
`which` コマンドを実行すると `/usr` の中にあるので、 
「`/opt` じゃなくて `/usr` にあるのではないか？」と勘違いするかもしれない。
```sh
~ ❯ which google-chrome-stable
/usr/bin/google-chrome-stable
```

しかし、下記の通り `/usr` 内のソースコードを読むと、
実際には `/opt` 内のアプリケーションをシェル内で実行していることがわかる。
```sh
~ ❯ cat /usr/bin/google-chrome-stable
#!/bin/bash

XDG_CONFIG_HOME=${XDG_CONFIG_HOME:-~/.config}

# Allow users to override command-line options
if [[ -f $XDG_CONFIG_HOME/chrome-flags.conf ]]; then
    CHROME_USER_FLAGS="$(grep -v '^#' $XDG_CONFIG_HOME/chrome-flags.conf)"
fi

# Launch
exec /opt/google/chrome/google-chrome $CHROME_USER_FLAGS "$@"
```

# `proc`
# `root`
# `run`
# `sbin`
# `srv`
# `sys`
# `tmp`
# `usr`
# `var`
# `init`
# `lost+found`


# `lost+found`
## `/usr`「Unix System Resources」

そして、
## `/bin`「Binary」
実行可能ファイルがたくさん入っています。
`/bin` に格納されていない一部の実行可能ファイルが使用される

## `/sbin`

## `/lib`「32ビットアーキテクチャ用ライブラリ」

## `/lib64`「64ビットアーキテクチャ用ライブラリ」
    
## `/root` `root` ユーザーのホームディレクトリ
    
    ```bash
    whoami
    root
    
    echo $USER
    root
    
    echo $HOME
    /root
    ```

## `/dev` 

### ブロックデバイス
SATA/SCSIディスク	/dev/sd[a-z], /dev/sd[a-z][0-9]	a-z = ディスク、数字 = パーティション
NVMeドライブ	/dev/nvme[0-9]n[0-9]p[0-9]	高速SSD
MMC/SDカード	/dev/mmcblkX, /dev/mmcblkXpY	組み込みシステムで使用
ループバックデバイス	/dev/loopX	ディスクイメージをブロックデバイスとしてマウント
デバイスマッパー	/dev/mapper/*	LVM、cryptsetupなど
光学ドライブ	/dev/sr0, /dev/cdrom	CD/DVDドライブ
RAMディスク	/dev/ramX	シミュレートされたブロックデバイス

### キャラクタデバイス
仮想コンソール	/dev/tty[1-9]	Ctrl+Alt+F1..F6の端末
疑似端末	/dev/pts/[0-9]+	端末エミュレータが使用
制御端末	/dev/tty, /dev/console	フォアグラウンドセッションに結び付けられる
シリアルポート	/dev/ttyS[0-9]	ハードウェアシリアルインターフェース
USBシリアル	/dev/ttyUSB[0-9]	USB-シリアル変換アダプタ

### 入出力デバイス
サブタイプ	例	備考
キーボード、マウス	/dev/input/eventX	低レベル入力イベント
ジョイスティック	/dev/input/jsX	ゲームコントローラー
タッチパッド	/dev/input/mouseX	マウスへのシンボリックリンクであることが多い
---
サブタイプ	例	備考
ALSAサウンドデバイス	/dev/snd/*	ALSAによる音声入出力
OSSデバイス	/dev/dsp, /dev/mixer	レガシーインターフェース
ビデオキャプチャ	/dev/videoX	Webカメラ、キャプチャカード（V4L2）

### ネットワークデバイス

### 疑似デバイス
サブタイプ	例	備考
Null/Zero/Full	/dev/null, /dev/zero, /dev/full	常に空、ゼロ、またはエラー
乱数源	/dev/random, /dev/urandom	エントロピー生成器
時刻/クロック	/dev/rtc, /dev/ptmx	リアルタイムクロック、PTYマスター

### 特殊デバイス

## `/run`
/run はRAMベース（tmpfs）のファイルシステムであり、メモリ上にのみ存在し、再起動時に消去される。

# 標準ディレクトリ構造

**結論：OSSを通じてコンピュータサイエンスを実践的に学ぶためのサイト。**

### 理由1：コンピュータサイエンスの基礎はソースコードを読むことである

CSの概念は抽象的になりがちで、理論だけでは具体的な動作をイメージしにくい。実際のソースコードを読むことで、それらの概念が具体的になる。

### 理由2：OSSは理想的な学習教材である

OSS（オープンソースソフトウェア）とは、誰でも自由にソースコードをダウンロードし、読み、改変できるソフトウェアである。

OSSを使う理由：

1. ソースコードを自由に読み、改変できる
2. 実際のビジネスや開発の現場で広く使われている
3. ビジネス固有のノイズや複雑さが取り除かれている
4. 多くの熟練した貢献者によって長年にわたり洗練されてきた

### 対象範囲：本サイトで扱う内容

「コンピュータサイエンス」のうち、ソースコードを用いて操作するレベルまでの技術に限定して扱う。対象とするOSは、原則としてLinuxとそのディストリビューションのみとする。

### 参考：主要なOSSリポジトリ

```sh
git clone --depth 1 <URL>
```

| プロジェクト | URL |
|---------|-----|
| Linux   | `https://github.com/torvalds/linux.git` |
| X11     | `https://gitlab.freedesktop.org/xorg/xserver.git` |
| Wayland | `https://gitlab.freedesktop.org/wayland/wayland.git` |

### このディレクトリの構造

- 現代のLinuxのルートディレクトリ
```
/
├── bin -> usr/bin      (symlink in merged distros)
├── boot                (kernel, bootloader)
├── dev                 (device files)
├── etc                 (system config)
├── home                (user directories)
├── lib -> usr/lib      (symlink in merged distros)
├── mnt                 (temporary mounts)
├── opt                 (third-party software)
├── proc                (virtual: kernel/process info)
├── root                (root user's home)
├── run                 (runtime data, tmpfs)
├── sbin -> usr/sbin    (symlink in merged distros)
├── srv                 (service data)
├── sys                 (virtual: kernel sysfs)
├── tmp                 (temporary files, often tmpfs)
├── usr
│   ├── bin
│   ├── include
│   ├── lib
│   ├── local
│   └── share
└── var                 (variable data: logs, caches, spools)
```

- 本ディレクトリの構造
| ディレクトリ | 対応先 |
|-----|---------|
| `boot/` | `/boot` |
| `computer-science/` | — |
| `dev/` | `/dev` |
| `etc/` | `/etc` |
| `file-system/` | `/lost+found`、`/mnt`、`/tmp` |
| `opt/` | `/opt` |
| `proc-sys/` | `/proc`、`/sys` |
| `user-group/` | `/home`、`/root` |
| `usr-merge/` | `/bin`、`/lib`、`/lib64`、`/sbin`、`/usr`、`/var`、`/run`、`/srv` |

## Linuxルートディレクトリ構造の歴史

この構造は層をなす遺跡のようなものであり、各ディレクトリはコンピューティング史の特定の時代における制約や決定を反映している。

### フェーズ1：Unixの起源（1969〜1970年代）

AT&Tベル研究所、PDP-7、次いでPDP-11。物理ディスクパックは2つ、すなわち小さなブートディスク（`/`）と、より大きなユーザーディスク（`/usr`）であった。この分割は設計によるものではなく、ハードウェアによって強いられたものである。

```
/
├── bin        essential binaries (on the boot disk)
├── etc        "et cetera" — miscellaneous config
├── lib        libraries for /bin
├── tmp        temporary files
└── usr        user home directories + less-critical binaries
```

- `/usr` は「user files」を意味していた。「Unix System Resources」というバックロニムは数十年後に生まれたものである
- `/dev` も初期から存在し、デバイススペシャルファイルのマウントポイントとして使われていた

---

### フェーズ2：BSDの発展（1970年代後半〜1980年代）

バークレーのBSD Unixは、`/usr` を `/` と同じ構成を持つ第2階層へと拡張し、ユーザーのホームをそこから分離した。

```
/
├── bin
├── dev
├── etc
├── home            ← new: user homes moved out of /usr
├── lib
├── tmp
└── usr
    ├── bin         ← new: secondary (non-boot-critical) binaries
    ├── include     ← new: C headers
    ├── lib         ← new: secondary libraries
    ├── local       ← new: locally installed software
    └── <user>      remaining user directories
```

「分割ルート」という慣習（高速なブートディスクと大容量のセカンダリディスク）は、ハードウェアの制約が消えた後も文化として定着した。

---

### フェーズ3：初期Linuxの混沌（1991〜1993年）

1991年にLinus TorvaldsがLinuxを公開したが、規定のレイアウトは存在しなかった。各ディストリビューションが独自のレイアウトを考案したため、ディストリビューションをまたいだスクリプト作成は不可能であった。

```
/                   (no standard — varied wildly between distros)
├── bin   or  /usr/bin   (location inconsistent)
├── etc   or  /usr/etc
├── lib   or  /usr/lib
└── ...
```

- 設定ファイルは規約のないまま散在していた
- バイナリのパスはSlackware、SLS、MCC Interimなどの間で異なっていた

---

### フェーズ4：FSSTND（1993〜1994年）

**Filesystem Standard**（Daniel Quinlan、1993年）は、Linux固有の最初のレイアウト標準である。今日でも使われている主要な分離を導入した。

```
/
├── bin        essential user binaries
├── boot        ← new: kernel and bootloader files
├── dev        device files
├── etc        system-wide configuration
├── home       user home directories
├── lib        essential shared libraries
├── proc        ← new: virtual FS for kernel/process info (from Plan 9)
├── root        ← new: root user's home (separate from /home)
├── sbin        ← new: system-admin binaries (split from /bin)
├── tmp        temporary files
├── usr
│   ├── bin
│   ├── include
│   ├── lib
│   ├── local
│   └── sbin    ← new: non-essential system-admin binaries
└── var         ← new: variable data (logs, spools, caches) — split from /usr
```

---

### フェーズ5：FHSの進化（1994〜2011年）

FSSTNDは、Unix全般を対象とする **Filesystem Hierarchy Standard（FHS）** となった。追加は複数のバージョンを通じて段階的に行われた。

| バージョン | 年 | 主な追加事項 |
|---------|------|-------------|
| FHS 1.0 | 1994 | Unix全般を対象とする最初の標準 |
| FHS 2.0 | 1997 | `/opt`、`/srv` |
| FHS 2.3 | 2004 | 最も広く実装された |
| FHS 3.0 | 2015 | 軽微な明確化、`/run` の正式化 |

```
/
├── bin
├── boot
├── dev
├── etc
├── home
├── lib
├── mnt         ← FHS: temporary mount point for removable media
├── opt         ← FHS 2.0: self-contained third-party packages
├── proc
├── root
├── run         ← ~2011: early-boot runtime data (replaces /var/run)
├── sbin
├── srv         ← FHS 2.0: service data (web roots, FTP)
├── sys         ← Linux 2.6 (2003): sysfs — kernel object hierarchy
├── tmp
├── usr
│   ├── bin
│   ├── include
│   ├── lib
│   ├── local
│   │   ├── bin
│   │   ├── lib
│   │   └── share
│   ├── sbin
│   └── share
└── var
    ├── cache
    ├── lib
    ├── log
    ├── run     → superseded by /run in modern systems
    └── spool
```

---

### フェーズ6：`/usr` の統合（2012年〜現在）

Lennart Poetteringが提案した（2010年頃）。`/usr` からの `/bin`/`/sbin`/`/lib` の分割はフェーズ1のハードウェアに起因する遺物であり、現代のシステムでは必要ない。主要なディストリビューションは、トップレベルのパスをシンボリックリンクにすることで、この分割を解消した。

```
/
├── bin  →  usr/bin      ← now a symlink
├── boot
├── dev
├── etc
├── home
├── lib  →  usr/lib      ← now a symlink
├── lib64 →  usr/lib64   ← now a symlink
├── mnt
├── opt
├── proc
├── root
├── run
├── sbin  →  usr/sbin    ← now a symlink
├── srv
├── sys
├── tmp
├── usr
│   ├── bin              (all executables live here now)
│   ├── include
│   ├── lib              (all libraries live here now)
│   ├── lib64
│   ├── local
│   ├── sbin
│   └── share
└── var
```


採用の時系列：Fedora（2012年） -> Arch -> Debian/Ubuntu。

---

### 年表のまとめ
https://refspecs.linuxfoundation.org/FHS_3.0/fhs/index.html

| 年 | 出来事 | 目的 | その時点でのルートディレクトリ全体のレイアウト |
|------|-------|---------|------------------------------------------|
| 1969 | ベル研究所でUnixが誕生。2ディスク分割により `/` と `/usr` が生まれる | OSを小さなブートディスクに収め、あふれたユーザーファイルを2台目の大きなディスクに置く | `/bin` `/dev` `/etc` `/lib` `/tmp` `/usr` |
| 1970〜80年代 | BSDが `/usr` を拡張。`/home`、`/usr/local` が登場 | 第2階層を拡張し、ユーザーのホームを `/usr` の外へ移す | `/bin` `/dev` `/etc` **`/home`** `/lib` `/tmp` `/usr` |
| 1991 | Linuxが誕生。標準レイアウトはなし | 各ディストリビューションが独自に構成。ディストリビューション間の互換性はなし | *（標準なし。ディストリビューションごとに異なる）* |
| 1993 | FSSTND：最初のLinux標準。`/var`、`/sbin`、`/proc` が追加 | ディストリビューション間でLinuxのレイアウトを統一し、移植可能なスクリプトを可能にする | `/bin` **`/boot`** `/dev` `/etc` `/home` `/lib` **`/proc`** **`/root`** **`/sbin`** `/tmp` `/usr` **`/var`** |
| 1994 | FHS 1.0：すべてのUnix系OSに拡張 | 標準をLinux以外のすべてのUnix系システムへ拡張する | <- 1993年と同じ |
| 1997 | FHS 2.0：`/opt`、`/srv` が追加 | 任意のサードパーティパッケージとサービスデータ専用の場所を追加する | `/bin` `/boot` `/dev` `/etc` `/home` `/lib` **`/mnt`** **`/opt`** `/proc` `/root` `/sbin` **`/srv`** `/tmp` `/usr` `/var` |
| 2003 | Linux 2.6：`/sys`（sysfs）が追加 | カーネルオブジェクトを、辿ることのできる仮想ファイルシステムとして公開する | + **`/sys`** |
| 2011 | 初期ブート時のデータ用に `/run` が `/var/run` を置き換える | `/var` のマウント前に利用できる、tmpfsベースのディレクトリを提供する | + **`/run`** |
| 2012〜 | `/usr` の統合が主要ディストリビューションで採用 | 歴史的な `/bin` と `/usr/bin` の分割を解消する。この分割は、現代では根拠のないハードウェア由来の遺物である | `/bin→usr/bin` `/boot` `/dev` `/etc` `/home` `/lib→usr/lib` `/lib64→usr/lib64` `/mnt` `/opt` `/proc` `/root` `/run` `/sbin→usr/sbin` `/srv` `/sys` `/tmp` `/usr` `/var` |
| 2015 | FHS 3.0（現行標準） | 軽微な明確化。`/run` を正式に文書化する | <- 2012〜と同じ |

## XDG と FHS の違い

どちらもディレクトリの置き場所を規定する規格だが、対象範囲が異なる。

- **XDG**: ユーザーごとの設定・データの置き場所
  - `~/.config/...` ($XDG_CONFIG_HOME)
  - `~/.local/...` ($XDG_DATA_HOME, $XDG_STATE_HOME)
- **FHS**: システム全体（root）のディレクトリレイアウト
  - `/usr/bin` -> `/bin`
  - `/usr/sbin` -> `/sbin`
  - `/usr/lib` -> `/lib`
  - （`/usr` merge）

### 何故生まれたか？

- アプリの設定ファイルをどこに置くか、という問題 -> XDG
- ディスク（システム全体）をどう使うか、という問題 -> FHS

### 考えたい問い

- 統一することの何が嬉しい？
- 規格って何が嬉しいか？（作る側にも、使う側にも）

怠惰に通す。

### 要件

- 論理学
