---
title: Arch Linux：パッケージとライセンス
---

## arch-linux

[子ページ：linux-kernel]

[子ページ：claude]

[子ページ：neovim]

[子ページ：licenses]

### インストール

#### ベアメタル

- `base`パッケージにおける`linux`依存
  **これは****`base`****の任意依存の表示形式である。**その意味は、「`linux`は必須ではないが、物理マシンにインストールする場合には必要である」ということである。
  - **形式**：任意依存は「パッケージ名 - 理由」の形で記述される。`(optional)`は公式ページのラベルであり、`bare metal support`が理由である。
  - **意味**：`base`は`linux`（カーネル）を必須の依存関係としていない。インストールするかどうかは利用者に委ねられており、物理マシン（ベアメタル）にインストールする場合に必要となる。
  - **必須でない理由**：コンテナ（例：Docker）はホストのカーネルを使用するため、`linux`を必要としない。必須にすると、コンテナに不要なカーネルが取り込まれることになる。
  - **実際の手順**：任意依存は自動ではインストールされないため、例えば`pacstrap /mnt base linux linux-firmware`のように、`linux`を自ら指定する。
  任意依存は`pacman -Si base`の`Optional Deps`欄でも確認できる。

- インストール用パッケージ
  https://gitlab.archlinux.org/archlinux/arch-install-scripts
  https://github.com/archlinux/arch-install-scripts
```bash
pacstrap /mnt base linux linux-firmware
```

### alpm-repo

[子ページ：alpm]

[https://wiki.archlinux.org/title/Official_repositories](https://wiki.archlinux.org/title/Official_repositories)

**公式リポジトリ（11）**

|  | メインリポジトリ | テスト用リポジトリ | ステージング用リポジトリ |
| --- | --- | --- | --- |
| **core** | [core](https://wiki.archlinux.org/title/Official_repositories#core) | [core-testing](https://wiki.archlinux.org/title/Official_repositories#core-testing) | [core-staging](https://wiki.archlinux.org/title/Official_repositories#Staging_repositories) |
| **extra** | [extra](https://wiki.archlinux.org/title/Official_repositories#extra) | [extra-testing](https://wiki.archlinux.org/title/Official_repositories#extra-testing) | [extra-staging](https://wiki.archlinux.org/title/Official_repositories#Staging_repositories) |
| **multilib** | [multilib](https://wiki.archlinux.org/title/Official_repositories#multilib) | [multilib-testing](https://wiki.archlinux.org/title/Official_repositories#multilib-testing) | [multilib-staging](https://wiki.archlinux.org/title/Official_repositories#Staging_repositories) |

**テスト用リポジトリ（追加の2つ）**

| リポジトリ | Wikiのセクション |
| --- | --- |
| [gnome-unstable](https://wiki.archlinux.org/title/Official_repositories#gnome-unstable) | 2.4 |
| [kde-unstable](https://wiki.archlinux.org/title/Official_repositories#kde-unstable) | 2.5 |

##### `base`（基本的なArch Linuxインストールを定義する最小限のパッケージセット）
[https://archlinux.org/packages/core/any/base/](https://archlinux.org/packages/core/any/base/)
```bash
 Dependencies (28)
 
    archlinux-keyring
    bash
    bzip2
    coreutils
    file
    filesystem
    findutils
    gawk
    gcc-libs
    gettext
    glibc
    grep
    gzip
    iproute2
    iputils
    licenses
    pacman
    pciutils
    procps-ng
    psmisc
    sed
    shadow
    systemd
    systemd-sysvcompat
    tar
    util-linux
    xz
    linux (optional) - bare metal support
```
シェル/基本コマンド: bash, coreutils, findutils, grep, sed, gawk, util-linux, procps-ng, psmisc, shadow
圧縮/アーカイブ: tar, gzip, bzip2, xz, file
システム: systemd, systemd-sysvcompat, glibc, gcc-libs, gettext, filesystem, licenses
パッケージ管理: pacman, archlinux-keyring
ネットワーク/ハード: iproute2, iputils, pciutils
[子ページ：shadow ]
OS横断で使えるUNIXツールキット
[子ページ：coreutils]
Linux固有のKernel/ハード付近の操作コマンド
[子ページ：util-linux]

##### `base-devel`（Arch Linuxパッケージをビルドするための基本ツール）
[https://archlinux.org/packages/core/any/base-devel/](https://archlinux.org/packages/core/any/base-devel/)
```bash
 Dependencies (26)

    archlinux-keyring
    autoconf
    automake
    binutils
    bison
    debugedit
    fakeroot
    file
    findutils
    flex
    gawk
    gcc
    gettext
    grep
    groff
    gzip
    libtool
    m4
    make
    pacman
    patch
    pkgconf
    sed
    sudo
    texinfo
    which
```
コンパイラ: gcc, binutils
ビルド自動化: make, autoconf, automake, libtool, m4, pkgconf, patch
パーサ生成: bison, flex
パッケージ作成/管理: pacman, archlinux-keyring, fakeroot, debugedit, sudo
ドキュメント: groff, texinfo
基本コマンド: file, findutils, gawk, grep, gzip, sed, which
国際化: gettext

##### `base*`に共通
```bash
 Common to base and base-devel (9)

    archlinux-keyring
    file
    findutils
    gawk
    gettext
    grep
    gzip
    pacman
    sed
```

#### 

### alpm-source-repo

## alpm

### 1. Archlinuxパッケージの開発と配布の概要

#### 1.1. 構成要素
- 1.1.a. 公式メンテナ
  Package Maintainer（旧TU）
  Developer 
- 1.1.b. ユーザ（`entities`）
  - **`/etc/`**
```
├── pacman.conf
├── makepkg.conf
└── pacman.d/
    ├── mirrorlist
    └── hooks/
```
  - **`/var/`**** **
    - `cache/`
```
├── cache/
│   └── pacman/
│       └── pkg/
│           ├── <pkgname>-<pkgver>-<pkgrel>-<arch>.pkg.tar.zst
│           ├── <pkgname>-<pkgver>-<pkgrel>-<arch>.pkg.tar.zst.sig
│           ├── ...
│           └── ...
```
    - `lib/pacman/`
      - `local/`
```
│       │   └── <pkgname>-<pkgver>-<pkgrel>/
│       │       ├── desc
│       │       ├── files
│       │       └── mtree
```
        - desc
```
%FILENAME%
zzuf-0.15-3-x86_64.pkg.tar.zst

%NAME%
zzuf

%BASE%
zzuf

%VERSION%
0.15-3

%DESC%
Transparent application input fuzzer

%CSIZE%
65826

%ISIZE%
179092

%MD5SUM%
b6af31d617c76039d0802ad3150a0ebf

%SHA256SUM%
e07ab79aa37f4a0bf1881cd9f153749ede5cf28516359fb9bab8dec4f32e0e31

%PGPSIG%
iQIzBAABCAAdFiEEtZcfLFwQqaCMYAMPeGxj8zDXy5IFAl7L5X0ACgkQeGxj8zDXy5KTOhAAga0sDQYHLSbImzeQGhd2YNKeZJIrrbL+8VB2G72sXFqMRIBQ3PpoJdJaGfPNuugo1gfn7s2BlK3vLhyZNfHUav9Lz+tx26eDYeQDEtLZLzlG2EZCEo/daPjAiY+w61hxuVpewK7/9G6j9+aroLDLbWk0kgZWUJzSNQfyTmmsdA199Pnvowlz9pvL6JzAODkA9wQc3TmJYNqu0zcI+juXk8o7LThwQgsyDeHIxtvNPxE4+HifxAuritkTbIVQbFrXm1K0vx1pbwgElVpiQ3eTnsD7Xfh3OljHhjumAONOaHaJ8Punq7VZw4s9iFKuUw9j1dBBJc0Vv43RgQxCE2QBS5nXhgw0cX1F50YmndhwKDY1ZQ4f9sIATm22It5S8D9uoMLnyNIeVWoPuar7DvD1fI04POdiBtsq9lZAXBZvT/l20pCuVFhIH40NkoMwvwIV8RdQ5jhWIC4KJ3fZdM6YGgpq8DYX1k+w/j7PfqnAZnV6MaPtL7wMOqZxWLY9pYZvZyH+uM7Rb6bTqJNxN235TKQnmgwhgak2Y2Q7yUmgKcKVrbko6YHT+wSc6opflsoh/+KzuRN+I/y4qGEiP2gPLCHReEI5TAGxddsoVnIsOtPhJT8er90+JQzEk6mGGD9I2Ss9MYpv+SRLP2L50opEX5CEXc26NvoPuQFgTxkXLo4=

%URL%
<https://github.com/samhocevar/zzuf>

%LICENSE%
custom:WTF

%ARCH%
x86_64

%BUILDDATE%
1590420684

%PACKAGER%
Felix Yan <felixonmars@archlinux.org>

%DEPENDS%
glibc
```
        - files
```
%FILENAME%
zzuf-0.15-3-x86_64.pkg.tar.zst

%NAME%
zzuf

%BASE%
zzuf

%VERSION%
0.15-3

%DESC%
Transparent application input fuzzer

%CSIZE%
65826

%ISIZE%
179092

%MD5SUM%
b6af31d617c76039d0802ad3150a0ebf

%SHA256SUM%
e07ab79aa37f4a0bf1881cd9f153749ede5cf28516359fb9bab8dec4f32e0e31

%PGPSIG%
iQIzBAABCAAdFiEEtZcfLFwQqaCMYAMPeGxj8zDXy5IFAl7L5X0ACgkQeGxj8zDXy5KTOhAAga0sDQYHLSbImzeQGhd2YNKeZJIrrbL+8VB2G72sXFqMRIBQ3PpoJdJaGfPNuugo1gfn7s2BlK3vLhyZNfHUav9Lz+tx26eDYeQDEtLZLzlG2EZCEo/daPjAiY+w61hxuVpewK7/9G6j9+aroLDLbWk0kgZWUJzSNQfyTmmsdA199Pnvowlz9pvL6JzAODkA9wQc3TmJYNqu0zcI+juXk8o7LThwQgsyDeHIxtvNPxE4+HifxAuritkTbIVQbFrXm1K0vx1pbwgElVpiQ3eTnsD7Xfh3OljHhjumAONOaHaJ8Punq7VZw4s9iFKuUw9j1dBBJc0Vv43RgQxCE2QBS5nXhgw0cX1F50YmndhwKDY1ZQ4f9sIATm22It5S8D9uoMLnyNIeVWoPuar7DvD1fI04POdiBtsq9lZAXBZvT/l20pCuVFhIH40NkoMwvwIV8RdQ5jhWIC4KJ3fZdM6YGgpq8DYX1k+w/j7PfqnAZnV6MaPtL7wMOqZxWLY9pYZvZyH+uM7Rb6bTqJNxN235TKQnmgwhgak2Y2Q7yUmgKcKVrbko6YHT+wSc6opflsoh/+KzuRN+I/y4qGEiP2gPLCHReEI5TAGxddsoVnIsOtPhJT8er90+JQzEk6mGGD9I2Ss9MYpv+SRLP2L50opEX5CEXc26NvoPuQFgTxkXLo4=

%URL%
<https://github.com/samhocevar/zzuf>

%LICENSE%
custom:WTF

%ARCH%
x86_64

%BUILDDATE%
1590420684

%PACKAGER%
Felix Yan <felixonmars@archlinux.org>

%DEPENDS%
glibc
```
        - mtree
```
%FILENAME%
zzuf-0.15-3-x86_64.pkg.tar.zst

%NAME%
zzuf

%BASE%
zzuf

%VERSION%
0.15-3

%DESC%
Transparent application input fuzzer

%CSIZE%
65826

%ISIZE%
179092

%MD5SUM%
b6af31d617c76039d0802ad3150a0ebf

%SHA256SUM%
e07ab79aa37f4a0bf1881cd9f153749ede5cf28516359fb9bab8dec4f32e0e31

%PGPSIG%
iQIzBAABCAAdFiEEtZcfLFwQqaCMYAMPeGxj8zDXy5IFAl7L5X0ACgkQeGxj8zDXy5KTOhAAga0sDQYHLSbImzeQGhd2YNKeZJIrrbL+8VB2G72sXFqMRIBQ3PpoJdJaGfPNuugo1gfn7s2BlK3vLhyZNfHUav9Lz+tx26eDYeQDEtLZLzlG2EZCEo/daPjAiY+w61hxuVpewK7/9G6j9+aroLDLbWk0kgZWUJzSNQfyTmmsdA199Pnvowlz9pvL6JzAODkA9wQc3TmJYNqu0zcI+juXk8o7LThwQgsyDeHIxtvNPxE4+HifxAuritkTbIVQbFrXm1K0vx1pbwgElVpiQ3eTnsD7Xfh3OljHhjumAONOaHaJ8Punq7VZw4s9iFKuUw9j1dBBJc0Vv43RgQxCE2QBS5nXhgw0cX1F50YmndhwKDY1ZQ4f9sIATm22It5S8D9uoMLnyNIeVWoPuar7DvD1fI04POdiBtsq9lZAXBZvT/l20pCuVFhIH40NkoMwvwIV8RdQ5jhWIC4KJ3fZdM6YGgpq8DYX1k+w/j7PfqnAZnV6MaPtL7wMOqZxWLY9pYZvZyH+uM7Rb6bTqJNxN235TKQnmgwhgak2Y2Q7yUmgKcKVrbko6YHT+wSc6opflsoh/+KzuRN+I/y4qGEiP2gPLCHReEI5TAGxddsoVnIsOtPhJT8er90+JQzEk6mGGD9I2Ss9MYpv+SRLP2L50opEX5CEXc26NvoPuQFgTxkXLo4=

%URL%
<https://github.com/samhocevar/zzuf>

%LICENSE%
custom:WTF

%ARCH%
x86_64

%BUILDDATE%
1590420684

%PACKAGER%
Felix Yan <felixonmars@archlinux.org>

%DEPENDS%
glibc
```
      - `sync/`
```
│           └── pkg/
│               ├── core.db
│               ├── extra.db
│               ├── multilib.db
│               ├── core.files
│               ├── extra.files
│               └── multilib.files
```
        core
        
    - `log/`
```
    └── pacman.log
```
  - **`/usr/`**
```
├── bin/
│   ├── pacman
│   ├── makepkg
│   └── paru
│
├── lib/
│   └── libalpm.so*
│
├── include/
│   └── alpm.h
│
└── share/
    ├── makepkg/
    └── man/
        └── man8/
```
  - **`/home/$USER/`**
```
├── .config/
│   └── paru/
└── .cache/
    └── paru/
```
  - ダウンロード元のsync DBごとに保存される
  - 設定ファイルpacman.conf(5)から削除されても消去されない。
  - 配下に、次のようなDBがある。ここには、tarアーカイブ（`bsdtar`で解凍できる）が置かれている。
  `bsdtar` したら、大量のパッケージ名のフォルダがおいてある。
  > Arch Linuxのパッケージ管理：内部で実行されるライブラリ
Linuxシステム上のインストール済みパッケージを追跡するパッケージ管理ユーティリティ。
次の機能を備える。
  - 依存関係のサポート
  - パッケージグループ
  - インストールおよびアンインストール用スクリプト
  - ローカルマシンをリモートリポジトリと同期し、パッケージを自動的にアップグレードする機能
    - Pacmanのパッケージは圧縮されたtar形式である。
- 1.1.c. サーバ
  - **ビルドサーバ**
  - **PGPサーバ**
  - **マスタサーバ**
    - 「マスタサーバ」は、単一の固定URLでも、SSHでアップロードするための物理ホストでもない。
    - Arch Linuxの正規リポジトリは、GeoDNSとリバースプロキシを介して配信されている。
  - **ミラーサーバ**
    [ブックマーク](https://wiki.archlinux.org/title/Mirrors)
    [ブックマーク](https://archlinux.org/mirrors/)
    - [Tier1](https://archlinux.org/mirrors/tier/1/)
    - [Tier2](https://archlinux.org/mirrors/tier/2/)
    - 新しいミラーサーバを追加したいとき……
      [https://wiki.archlinux.org/title/DeveloperWiki:NewMirrors](https://wiki.archlinux.org/title/DeveloperWiki:NewMirrors)
    - 利用可能なミラーサーバをすべて一覧表示するとき……
      [https://archlinux.org/mirrorlist/](https://archlinux.org/mirrorlist/)
    - mirrorlistを自動的に最適化したいとき（`reflector`）……
      - [Arch Wiki：Reflector](https://wiki.archlinux.org/title/Reflector)
      - [パッケージページ：reflector](https://archlinux.org/packages/extra/any/reflector/)
      - [ミラーの状態](https://archlinux.org/mirrors/status/)
  - **DNSサーバ**

#### 1.2. 流れ
1. 公式メンテナが公式リポジトリを開発する。
  - GitLab VS GitHub
    GitHubは階層がフラット（`org/repo`）であるのに対し、GitLabではグループを任意の深さまで入れ子にでき（`group/subgroup/.../project`）、権限は階層の下位へ継承される
1. 公式メンテナが公式リポジトリをGitホスティングサーバにプッシュする。
1. 公式メンテナが公式ビルド環境でパッケージ/ユーティリティをビルドする。出力は配布用のバイナリである。
[https://gitlab.archlinux.org/groups/archlinux](https://gitlab.archlinux.org/groups/archlinux)
- 
```
<https://gitlab.archlinux.org/archlinux/packaging>
```
```
<https://geo.mirror.pkgbuild.com>
```

### 2. `pacman`

#### 2.1. 書式
```bash
pacman <operation> [options] [targets]
```
- バージョン3.0.0以降、`pacman`はlibalpm(3)のフロントエンドとなっている。
- これを用いて、別のフロントエンドを作成することもできる。

#### 2.2. 操作（9個）
##### 2.2.a. `/var/lib/pacman/`（6個）
**`local/`**
- `D`：パッケージデータベースを操作する。
- `Q`：パッケージデータベースに問い合わせる。
- `R`：システムからパッケージ/グループを削除する。
- `T`：依存関係を確認する
**`sync/`**
- `S`：パッケージの実行に必要なすべての依存関係を含め、リモートリポジトリからパッケージを同期する。
- `F`：pacmanのDBファイルの情報を検索する/ファイルデータベースに問い合わせる。
##### 2.2.b. `/var/cache/pacman/`（1個）
- `U`：パッケージをシステムにアップグレードまたは追加し、必要な依存関係をsyncリポジトリからインストールする。
##### 2.2.c. pacman自体（2個）
- `V`：バージョン
- `h`：ヘルプ
```bash
pacman -Sh
pacman -Uh
pacman -Qh
pacman -Fh
pacman -Uh
pacman -Dh
pacman -Rh
pacman -Vh
pacman -h
```

#### 2.3. オプション（18個）
##### 2.3.a. 権限の指定（3個）
- `-disable-sandbox`
```
Completely disables the sandbox applied to the process of downloading files on Linux systems. Equivalent to jointly specifying --disable-sandbox-filesystem and --disable-sandbox-syscalls.
```
- `-disable-sandbox-filesystem`
```
Disable the filesystem restrictions part of the sandbox applied to the process downloading files on Linux systems. Useful if experiencing Landlock related failures while downloading files when running a Linux kernel that does not support this feature.
```
- `-disable-sandbox-syscalls`
```
Disable the syscall filtering part of the sandbox applied to the process downloading files on Linux systems. Useful if experiencing seccomp related failures while downloading files when running a Linux kernel that does not support this feature.
```
##### 2.3.b. 出力の指定（6個）
- `-verbose`
```
Output paths such as the Root, Conf File, DB Path, Cache Dirs, etc.
```
- `-debug`
```
Display debug messages. When reporting bugs, this option is recommended to be used.
```
- `-color <when>`
```
Specify when to enable coloring.
Valid options
- `always`: forces colors on
- `never`: forces colors off
- `auto`: enables colors when outputting onto a tty
```
- `-noconfirm` / `-confirm`
```
Bypass any and all “Are you sure?” messages. It’s not a good idea to do this unless you want to run pacman from a script.
`--confirm` Cancels the effects of a previous --noconfirm.
```
- `-disable-download-timeout`
```
Disable defaults for low speed limit and timeout on downloads. Use this if you have issues downloading files with proxy and/or security gateway.
```
##### 2.3.c. パスの指定（9個）
> コマンド実行した影響範囲の指定
- `-arch <arch>`
```
Specify an alternate architecture.
```
- `dbpath <path>`
```
Specify an alternative database location(the default is /var/lib/pacman). This should not be used unless you know what you are doing.  NOTE: If specified, this is an absolute path, and the root path is not automatically prepended.
```
- `root <path>`
```
Specify an alternative installation root (default is /). This should not be used as a way to install software into /usr/local instead of /usr. NOTE: If database path or log file are not specified on either the command line or in pacman.conf(5), their default location will be inside this root path. NOTE: This option is not suitable for performing operations on a mounted guest system. See --sysroot instead.
```
- `-sysroot <dir>`
```
Specify an alternative system root. This path will be prepended to all other configuration directories and any repository servers beginning with file://. Any paths or URLs passed as targets will not be modified. This allows mounted guest systems to be properly operated on.
```
- `-cachedir <dir>`
```
Specify an alternative package cache location(the default is /var/cache/pacman/pkg). Multiple cache directories can be specified, and they are tried in the order they are passed to pacman. NOTE: This is an absolute path, and the root path is not automatically prepended. If DownloadUser is set in pacman.conf(5), then the specified user must have permission to access the cache directory.
```
- `-gpgdir <dir>`
```
Specify a directory of files used by GnuPG to verify package signatures (the default is /etc/pacman.d/gnupg). This directory should contain two files: pubring.gpg and trustdb.gpg. pubring.gpg holds the public keys of all packagers. trustdb.gpg contains a so-called trust database, which specifies that the keys are authentic and trusted. NOTE: This is an absolute path, and the root path is not automatically prepended.
```
- `-hookdir <dir>`
```
Specify a alternative directory containing hook files (the default is /etc/pacman.d/hooks). Multiple hook directories can be specified with hooks in later directories taking precedence over hooks in earlier directories. NOTE: This is an absolute path, and the root path is not automatically prepended.
```
- `-logfile <file>`
```
Specify an alternate log file. This is an absolute path, regardless of the installation root setting.
```
- `-config <file>`
```
Specify an alternate configuration file.
```

#### `pacman`を呼び出したときに起こること

操作を、必要に応じてオプションおよび操作対象のターゲットとともに指定する。

#### キャッシュ

**目的**
pacmanはパッケージをダウンロードすると、それをキャッシュディレクトリに保存する。

- Arch Linux Archiveなどの他の手段で以前のバージョンを取得しなくても、パッケージをダウングレードできる。

- アンインストールしたパッケージを、リポジトリから改めてダウンロードすることなく、キャッシュディレクトリから直接容易に再インストールできる。

```
/var/cache/pacman/pkg
```

- `desc` ファイルがあり、以下のようなことが書かれている。

#### `<operation>`と`[options]`

リモートサーバは、ただ静的なDBファイルがあるだけで、パッケージについて検索したり走査したりするものは、全てHTTPで取ってきたsync DBをローカルで検索してるだけ。

したがって;

- ミラーが成立する (静的ファイルをコピーするだけでミラーになる)

- pacman.conf の Server 行がただのURLで済む

- オフラインでも -Ss/-Qu/-F が動く(結果は最後の -y 時点のスナップショット)

- 逆に言うと -y を怠ると全操作が古い世界観で動く — "-Su の前に -y しろ" の理由もこれ

#### `[targets]`

- `target`は通常、パッケージ名、ファイル名、URL、または検索文字列であり、コマンドライン引数として指定できる。
また、標準入力が端末からではなく、引数として単一のハイフン（-）が渡された場合は、ターゲットが標準入力から読み込まれる。

#### `pacman -S`

- 実例置き場
  任意依存は pacman -Si base の Optional Deps 欄でも確認できます。

- ログ
  

- `S`: `S`:

- 次のものを指定できる。
  - スペースまたはカンマ（あるいはその両方）で区切ったパッケージ番号のリストを用いたリポジトリ：pacman -S testing/qt。
  - `"pkg-name>=X.X"`によるバージョン要件。
  - グループも指定できる。
連続するパッケージは、最初と最後のパッケージ番号をハイフン（-）で区切って指定することで選択できる。
パッケージを除外するには、番号または番号の範囲の前にキャレット（^）を付ける。

他のパッケージを提供するパッケージも扱われる。
fooを提供するパッケージが複数見つかった場合は、選択プロンプトが表示される。
パッケージの新旧を比較するときは、以下の基準で比較する。

```
Alphanumeric:
 1.0a < 1.0b < 1.0beta < 1.0p < 1.0pre < 1.0rc < 1.0 < 1.0.a < 1.0.1
Numeric:
 1 < 1.0 < 1.1 < 1.1.1 < 1.2 < 2.0 < 3.0.0
```

- `y`
サーバからマスタパッケージデータベース（repo.db）の最新のコピーをダウンロードする。
ダウンロード元のサーバのURLは、pacman.confで指定できる。
通常、--sysupgradeまたは-uを使用する際には毎回これを併用すべきである。
`yy`
全部最新に見えても、強制的にPKG DBの同期を矯正する

- `u`, --sysupgrade
core.db extra.dbなどのローカルDBと、

- `uu`
downgradeも含んで、remoteに同期する。

さらに、バージョン文字列にはepoch値を定義でき、epoch値が等しい場合を除き、これがあらゆるバージョン比較に優先する。

```
epoch:version-rel format.
i.e. 2:1.0-1 is always greater than 1:3.6-1.
```

---

- `c`: もう使われていないパッケージのキャッシュを削除する。
`cc`: 使われているものも含めて、すべてのパッケージのキャッシュを削除する。

- g, --groups
指定した各パッケージグループのすべてのメンバーを表示する。
グループ名を指定しない場合は、すべてのグループが一覧表示される。フラグを2回指定すると、すべてのグループとそのメンバーを表示できる。

- i：指定したsyncデータベースのパッケージの情報を表示する。
-ii：このパッケージに依存する、全リポジトリ内のパッケージも表示する。

- l
指定したリポジトリ内のすべてのパッケージを一覧表示する。コマンドラインで複数のリポジトリを指定できる。

- q, --quiet

- s, --search <regexp>
syncデータベース内の各パッケージについて、名前または説明がregexpに一致するものを検索する。
複数の検索語を含めた場合は、説明がそれらの語すべてに一致するパッケージのみが返される。

#### `U`、`-upgrade`：

URLまたはファイルパスのいずれかを指定できる。これは「削除してから追加する」処理である。後述のUpgrade Optionsを参照のこと。また、pacmanが設定ファイルをどのように扱うかについては、Handling Config Filesを参照のこと。

##### `S`および`U`に適用されるオプション

- w, --downloadonly
サーバからすべてのパッケージを取得するが、インストールやアップグレードは一切行わない。

- -asdeps / --asexplicit
パッケージを非明示的/明示的にインストールする。

非明示的：インストール理由を偽装し、依存関係としてインストールされたことにする

> パッケージをビルドする前に依存関係をインストールする必要がある、makepkgなどのソースからビルドするツールに有用である。

明示的：インストール理由を偽装し、明示的にインストールされたことにする。

> 依存関係を明示的にインストールされたものとして扱い、--recursiveによる削除操作で削除されないようにしたい場合に有用である。

- -ignore <package> / --ignoregroup <group>
利用可能なアップグレードがある場合でも、パッケージ/グループ内のすべてのパッケージのアップグレードを無視するようpacmanに指示する。複数のパッケージ/グループは、カンマで区切って指定できる。

- -needed
すでに最新であるターゲットは再インストールしない。

- -overwrite <glob>
ファイル競合のチェックを回避し、競合するファイルを上書きする。インストールしようとしているパッケージに、すでにインストール済みでglobに一致するファイルが含まれている場合、このオプションによりそれらのファイルがすべて上書きされる。--overwriteを使用しても、ディレクトリをファイルで上書きしたり、ファイルとディレクトリが競合するパッケージをインストールしたりすることはできない。複数のパターンは、カンマで区切って指定できる。複数回指定することもできる。パターンの先頭に感嘆符を付けると否定となり、それに一致するファイルは上書きされなくなる。後の一致は前の一致より優先される。先頭のリテラルの感嘆符またはバックスラッシュはエスケープする必要がある。

#### `D`

パッケージデータベースを操作し、pacmanのデータベース内のインストール済みパッケージの特定の属性を変更するとともに、データベースの内部整合性を確認する。

- -asdeps <package> / --asexplicit <package>
パッケージを非明示的/明示的にインストールされたものとしてマークする。すなわち、インストール理由を「依存関係として」/「明示的にインストール」に設定する。

- k, --check（`D`および`Q`で使用可能）
ローカルパッケージデータベースが内部的に整合しており、指定したパッケージが所有するすべてのファイルがシステム上に存在することを確認する。
パッケージが指定されていない場合、またはフィルタフラグが指定されていない場合は、インストール済みのすべてのパッケージを確認する。
必要なすべてのファイルが存在すること、インストール済みパッケージに必要な依存関係があり、競合がないこと、および複数のパッケージが同一のファイルを所有していないことを確認する。
このオプションを2回指定すると、次の処理が行われる。

- 指定されたすべての依存関係が利用可能であることを確認するための、syncデータベースのチェック

- 次の項目を含む、より詳細なファイルチェック
  - パーミッション
  - ファイルサイズ
  - 更新日時
-> 必要なmtreeファイルを含むパッケージが対象。

- `q`, `-quiet`

#### `Q`

- 実例置き場
  実際に入っている一覧は、インストール後に pacman -Qe（明示的に入れたもの）や pacman -Q（全部）で確認できます。
  。pacman -Ql パッケージ名 でファイル一覧、pacman -Qo $(which コマンド名) でそのコマンドがどのパッケージ由来か確認できます。

インストール済みのパッケージ、そのファイル、および個々のパッケージに関するメタ情報（依存関係、競合、インストール日、ビルド日、サイズ）を表示する。
ローカルパッケージデータベースに対して実行することも、個々のパッケージファイルに対して使用することもできる。
前者の場合、コマンドラインでパッケージ名を指定しなければ、インストール済みのすべてのパッケージが照会される。

- c, --changelog
パッケージのChangeLogが存在する場合、それを表示する。

- d, --deps / -e, --explicit
出力を、依存関係としてインストールされたパッケージに限定する（フィルタする）。このオプションを-tと組み合わせると、依存関係としてインストールされたものの、現在はどのインストール済みパッケージからも必要とされていない、真の孤立パッケージを一覧表示できる。
出力を、明示的にインストールされたパッケージに限定する（フィルタする）。このオプションを-tと組み合わせると、他のどのパッケージからも必要とされていない、明示的にインストールされたパッケージを一覧表示できる。

- g, --groups
指定した名前のグループに属するすべてのパッケージを表示する。名前を指定しない場合は、グループに属するすべてのパッケージを一覧表示する。

- i, --info
指定したパッケージの情報を表示する。ローカルデータベースではなくパッケージファイルに問い合わせる場合は、-pオプションを使用できる。
--infoまたは-iフラグを2回指定すると、バックアップファイルの一覧とその変更状態も表示される。

- l, --list
指定したパッケージが所有するすべてのファイルを一覧表示する。コマンドラインで複数のパッケージを指定できる。

- n, --native / -m, --foreign
出力を、syncデータベースで見つかった/見つからなかったパッケージに限定する（フィルタする）。

> 通常は、手動でダウンロードし、--upgradeでインストールしたパッケージである。

- o, --owns <file>
指定したファイルを所有するパッケージを検索する。パスは相対パスでも絶対パスでもよく、1つ以上のファイルを指定できる。

- p, --file
コマンドラインで指定したパッケージが、データベース内のエントリではなくファイルであることを示す。ファイルは展開されたうえで照会される。--infoおよび--listと組み合わせると有用である。

- q, --quiet

- s, --search <regexp>
ローカルにインストールされた各パッケージについて、名前または説明がregexpに一致するものを検索する。複数の検索語を含めた場合は、説明がそれらの語すべてに一致するパッケージのみが返される。

- t, --unrequired
出力を、現在インストールされているどのパッケージからも、必須としても任意としても必要とされていないパッケージのみに限定する（フィルタする）。
このオプションを2回指定すると、他のパッケージから直接ではなく任意で必要とされているパッケージも含める。

- u, --upgrades
出力を、ローカルシステム上で古くなっているパッケージに限定する（フィルタする）。古いパッケージの判定にはパッケージのバージョンのみが用いられ、置き換えパッケージはここでは確認されない。このオプションは、-Syでsyncデータベースを更新しておくと最も効果的に機能する。

#### `R`：システムからパッケージ/グループを削除する。

指定したパッケージに属するファイルが削除され、データベースが更新される。
--nosaveオプションを使用しない限り、ほとんどの設定ファイルは.pacsave拡張子を付けて保存される。後述のRemove Optionsを参照のこと。

- n, --nosave
ファイルのバックアップ指定を無視するようpacmanに指示する。通常、ファイルがシステムから削除される際には、データベースを確認し、そのファイルを.pacsave拡張子付きの名前に変更すべきかどうかが判定される。

```bash
pacman -Rc <target> # --cascade
# Removes all target packages, all packages that depend on one or more target packages. This operation is recursive and

pacman -Ru <target> # --unneeded
# targets that are not required by any other packages must be used with care, since it can remove many potentially needed packages to avoid breaking any dependencies.
```

- s, --recursive

```bash
pacman -Rs
# Remove  each  target  specified including all of their dependencies.
```

> ただし、次の条件を満たす場合に限る。
（A）他のパッケージから必要とされていない
（B）ユーザが明示的にインストールしたものではない
この操作は再帰的であり、--sync操作を逆向きに行うことに相当する。
孤立パッケージのない、クリーンなシステムを保つのに役立つ。
条件（B）を除外したい場合は、このオプションを2回指定する（`pacman -Rss`）

##### `S`、`R`および`U`に適用されるオプション（トランザクションオプション）

- d, --nodeps
依存関係のバージョンチェックを省略する。パッケージ名は引き続きチェックされる。通常、pacmanは常にパッケージの依存関係フィールドを確認し、すべての依存関係がインストールされていること、およびシステム内にパッケージの競合がないことを確かめる。このオプションを2回指定すると、すべての依存関係チェックを省略する。

- -assume-installed <package=version>
依存関係を満たすため、バージョン「version」の仮想パッケージ「package」をトランザクションに追加する。これにより、すべての依存関係チェックに影響を与えることなく、特定の依存関係チェックを無効にできる。すべての依存関係チェックを無効にするには、--nodepsオプションを参照のこと。

- -dbonly
データベースのエントリのみを追加/削除し、ファイルはすべてそのまま残す。

- -noscriptlet
インストールスクリプトレットが存在しても実行しない。自分が何をしているか理解していない限り、使用しないこと。

- p, --print
実際の操作（同期、削除またはアップグレード）を行わず、ターゲットを表示するだけにする。ターゲットの表示方法を指定するには--print-formatを使用する。デフォルトの書式文字列は「%l」であり、-SではURLを、-Uではファイル名を、-Rではpkgname-pkgverを表示する。

- -print-format <format>
--print操作の出力を制御する、printfに類似した書式を指定する。使用可能な属性は次のとおりである。「%a」はarch、「%b」はbuilddate、「%d」はdescription、「%e」はpkgbase、「%f」はfilename、「%g」はbase64でエンコードされたPGP署名、「%h」はsha256sum、「%m」はmd5sum、「%n」はpkgname、「%p」はpackager、「%v」はpkgver、「%l」はlocation、「%r」はrepository、「%s」はsize、「%C」はcheckdepends、「%D」はdepends、「%G」はgroups、「%H」はconflicts、「%L」はlicenses、「%M」はmakedepends、「%O」はoptional depends、「%P」はprovides、「%R」はreplacesである。--printを暗に含む。

- -noprogressbar
ファイルのダウンロード時に進捗バーを表示しない。pacmanを呼び出して出力を取得するスクリプトで有用である。

#### テスト

- T, --deptest
依存関係を確認する。makepkgなどのスクリプトで、インストール済みパッケージを確認するのに有用である。この操作は指定された各依存関係を確認し、現在システム上で満たされていない依存関係の一覧を返す。この操作は他のオプションを受け付けない。使用例：pacman -T qt "bash>=3.2"。

#### 検索

- `F`：
この操作により、特定のファイルを所有するパッケージを検索したり、特定のパッケージが所有するファイルを表示したりできる。

- y
サーバから最新のパッケージファイルデータベース（repo.files）をダウンロードする。2回指定すると、データベースが最新であっても強制的に更新する。

- l
照会したパッケージが所有するファイルを一覧表示する。

- x, --regex
各クエリを正規表現として解釈する。

- q
--machinereadable
各一致を機械可読な出力形式で表示する。形式はrepository\0pkgname\0pkgver\0path\nであり、\0はNULL文字、\nは改行（ラインフィード）である。

### AUR

https://wiki.archlinux.org/title/AUR_helpers

paru

https://wiki.archlinux.org/title/Arch_User_Repository

#### AURヘルパー

公式一覧：[AURヘルパー - ArchWiki](https://wiki.archlinux.org/title/AUR_helpers)

| ヘルパー | 言語 | 種類 | 備考 | URL |
| --- | --- | --- | --- | --- |
| paru | Rust | pacmanラッパー | Pacmanに似たUX。公式リポジトリとAURをまとめて扱う | [https://github.com/Morganamilo/paru](https://github.com/Morganamilo/paru) |
| yay | Go | pacmanラッパー | Pacmanに似たUX。公式リポジトリとAURをまとめて扱う | [https://github.com/Jguer/yay](https://github.com/Jguer/yay) |
| pikaur | Python | pacmanラッパー | systemdの動的ユーザでAURのビルドを隔離できる | [https://github.com/actionless/pikaur](https://github.com/actionless/pikaur) |
| aurutils | Shell | 分離型（ローカルリポジトリ） | スクリプト集。ローカルリポジトリを介してビルドとインストールが分離されている | [https://github.com/aurutils/aurutils](https://github.com/aurutils/aurutils) |
| trizen | Perl | pacmanラッパー | 軽量。開発はあまり活発でない | [https://github.com/trizen/trizen](https://github.com/trizen/trizen) |
| aura | Haskell | pacmanラッパー | AURとpacmanを扱い、ダウングレードに強い | [https://github.com/fosskers/aura](https://github.com/fosskers/aura) |
| pamac-aur | Vala/C | GUI/CLI | Manjaro由来。AURサポートを有効にする必要がある | [https://aur.archlinux.org/packages/pamac-aur](https://aur.archlinux.org/packages/pamac-aur) |
| yup | Go | pacmanラッパー | あまり一般的でない | [https://github.com/ericm/yup](https://github.com/ericm/yup) |
| pacaur | Bash | pacmanラッパー | 開発終了 | [https://github.com/rmarquis/pacaur](https://github.com/rmarquis/pacaur) |
| aurman | Python | pacmanラッパー | 開発終了 | [https://github.com/polygamma/aurman](https://github.com/polygamma/aurman) |

注：上記のリポジトリURLは記憶に基づいて記載したものであり、検索による確認は行っていない。ArchWikiの一覧と照合されたい。

### alpm-hooks

### libalpm

### pacman-contrib

### makepkg

### pacman.conf

- キャッシュ
ネットワーク共有のキャッシュを使用する場合は、pacman.conf(5)のCleanMethodオプションを参照のこと。

Pacmanは、バックアップ対象として指定されたファイルに対する処理を決定する際、rpmと同じロジックを用いる。アップグレード時には、必要な処理を決定するために、各バックアップファイルについて3つのMD5ハッシュが用いられる。1つはインストール済みの元のファイル、1つはこれからインストールされる新しいファイル、もう1つはファイルシステム上に実際に存在するファイルのハッシュである。これら3つのハッシュを比較した結果、次のいずれかの場合となる。

original=X, current=X, new=X
3つのファイルがすべて同一であるため、上書きは問題にならない。新しいファイルをインストールする。

original=X, current=X, new=Y
現在のファイルは元のファイルと同一だが、新しいファイルは異なる。ユーザは一度もファイルを変更しておらず、新しいファイルには改良やバグ修正が含まれている可能性があるため、新しいファイルをインストールする。

original=X, current=Y, new=X
どちらのバージョンのパッケージにもまったく同じファイルが含まれているが、ファイルシステム上のファイルは変更されている。現在のファイルをそのまま残す。

original=X, current=Y, new=Y
新しいファイルは現在のファイルと同一である。新しいファイルをインストールする。

original=X, current=Y, new=Z
3つのファイルがすべて異なるため、新しいファイルを.pacnew拡張子付きでインストールし、ユーザに警告する。ユーザはその後、必要な変更を手動で元のファイルにマージしなければならない。

original=NULL, current=Y, new=Z
このパッケージは以前にインストールされておらず、ファイルがすでにファイルシステム上に存在する。新しいファイルを.pacnew拡張子付きでインストールし、ユーザに警告する。ユーザはその後、必要な変更を手動で元のファイルにマージしなければならない。

## arch-linux/licenses

---

OSSライセンスには**コピーレフト**という概念がある。これは、OSSの利用や改変を認める一方で、OSSの普及と共有を促進することを目的として、利用または改変したソースコードを同じライセンスのもとでOSSとして公開することを求めるものである。**コピーレフト型ライセンス**にはGPLやAGPLがある。**弱い（準）コピーレフト型ライセンス**は、ソフトウェアを利用するだけであればコードの公開を求めないが、改変した場合には公開を求めるものであり、LGPLやMPLなどがある。**非コピーレフト型ライセンス**にはこうした制約がなく、課される条件もわずかであり、MIT、BSD、Apache Licenseなどがある。

| **種類** | **ライセンス** | **ユーザへのコード開示** | **利用したもののコード開示** | **改変部分のコード開示** | **ライセンス表示** | **改変・複製・再配布・商用利用** |
| --- | --- | --- | --- | --- | --- | --- |
| 非コピーレフト | MIT | 不要 | 不要 | 不要 | 必要 | 可 |
|  | BSD | 不要 | 不要 | 不要 | 必要 | 可 |
|  | Apache | 不要 | 不要 | 不要 | 必要 | 可 |
| 弱いコピーレフト | MPL | 不要 | 不要 | ***必要*** | 必要 | 可 |
|  | LGPL | 不要 | 不要 | ***必要*** | 必要 | 可 |
| コピーレフト | GPL | 不要 | ***必要*** | ***必要*** | 必要 | 可 |
|  | AGPL | ***必要*** | ***必要*** | ***必要*** | 必要 | 可 |

### MITライセンス

Massachusetts Institute of Technology Licenseの略。X Window Systemなどを開発したMITが定めたライセンスである。著作権表示と許諾表示を記載すれば、非商用・商用を問わず、ソフトウェアの利用、改変、複製、再配布が可能である。2条項BSDライセンスと同様に制約が少なく、GitHubで配布されているオープンソースプロジェクトの間で最も広く使われているライセンスである。

- [https://opensource.org/licenses/MIT](https://opensource.org/licenses/MIT)（英語）

- [https://licenses.opensource.jp/MIT/MIT.html](https://licenses.opensource.jp/MIT/MIT.html)（日本語）

### BSDライセンス

Berkeley Software Distribution Licenseの略。BSD系UNIXを開発したカリフォルニア大学バークレー校が定めたライセンスである。4条項、3条項、2条項の各版がある。非商用・商用を問わず、ソフトウェアの利用、改変、複製、再配布が可能である。

#### 4条項BSDライセンス（オリジナルBSDライセンス）

旧来のBSDライセンスであり、製品にライセンスを含めることだけでなく、広告資料に謝辞を表示することも求めていた。現在ではほとんど使われていない。条項は次のとおりである。

1. ソースコードを再配布する場合は、上記の著作権表示、本条件一覧および下記の免責条項を保持しなければならない。

1. バイナリ形式で再配布する場合は、配布物に付属する文書その他の資料に、上記の著作権表示、本条件一覧および下記の免責条項を記載しなければならない。

1. 本ソフトウェアの機能または使用に言及するすべての広告資料には、次の謝辞を表示しなければならない。「本製品には～が開発したソフトウェアが含まれている。」

1. 書面による事前の特別な許可なしに、（開発者）および貢献者の名前を、本ソフトウェアから派生した製品の宣伝または販売促進に使用してはならない。

#### 3条項BSDライセンス（修正BSDライセンス）

1999年7月22日に発表されたもので、4条項BSDライセンスから第3条項（広告条項）を削除したものであり、広告資料での謝辞は不要となった。修正BSDライセンスとも呼ばれる。BSD系のライセンスの中で最もよく使われている。

- [https://opensource.org/licenses/BSD-3-Clause](https://opensource.org/licenses/BSD-3-Clause)（英語）

- [https://licenses.opensource.jp/BSD-3-Clause/BSD-3-Clause.html](https://licenses.opensource.jp/BSD-3-Clause/BSD-3-Clause.html)（日本語）

#### 2条項BSDライセンス

3条項BSDライセンスから、さらに（現在の）第3条項を削除したものであり、言い換えれば、4条項BSDライセンスから第3条項と第4条項を削除したものである。（開発者）および貢献者の名前の使用に関する制限がなくなっている。

- [https://opensource.org/licenses/BSD-2-Clause](https://opensource.org/licenses/BSD-2-Clause)（英語）

- [https://licenses.opensource.jp/BSD-2-Clause/BSD-2-Clause.html](https://licenses.opensource.jp/BSD-2-Clause/BSD-2-Clause.html)（日本語）

### Apacheライセンス

MITやBSDと同様に、寛容型のライセンスである。ライセンスを明記すれば、商用を含め、ソフトウェアの利用、改変、複製、再配布が可能である。

- [https://opensource.org/licenses/Apache-2.0](https://opensource.org/licenses/Apache-2.0)（英語）

- [https://licenses.opensource.jp/Apache-2.0/Apache-2.0.html](https://licenses.opensource.jp/Apache-2.0/Apache-2.0.html)（日本語）

### MPL（Mozilla Public License）

Mozillaが最初に公開したライセンスであり、おおよそMIT/BSD/ApacheライセンスとGPLの中間に位置し、LGPLとほぼ同程度の位置付けである。利用するだけのコードは独自のライセンスとすることができるが、改変した場合は、改変版もMPLで公開しなければならない。

- [https://opensource.org/licenses/MPL-1.1](https://opensource.org/licenses/MPL-1.1)（英語）

- [https://opensource.org/licenses/MPL-2.0](https://opensource.org/licenses/MPL-2.0)（英語）

- [https://licenses.opensource.jp/MPL-1.1/MPL-1.1.html](https://licenses.opensource.jp/MPL-1.1/MPL-1.1.html)（日本語）

- [https://licenses.opensource.jp/MPL-2.0/MPL-2.0.html](https://licenses.opensource.jp/MPL-2.0/MPL-2.0.html)（日本語）

### GPL系ライセンス

#### LGPL（GNU Lesser General Public License）

GPLをベースとしている。GPLでは、GPLのモジュールをライブラリとして呼び出すだけでも、製品の受領者に対して自らの開発コードを開示する必要がある（コードに「感染」する）。LGPLはこれを緩和したものであり、LGPLのモジュールをライブラリとして呼び出すだけであれば、コードを開示する必要はない。ただし、LGPLのモジュールを改変した場合は、改変したソースコードを公開しなければならない。

- [https://opensource.org/licenses/LGPL-2.1](https://opensource.org/licenses/LGPL-2.1)（英語）

- [https://opensource.org/licenses/LGPL-3.0](https://opensource.org/licenses/LGPL-3.0)（英語）

- [https://licenses.opensource.jp/LGPL-2.1/LGPL-2.1.html](https://licenses.opensource.jp/LGPL-2.1/LGPL-2.1.html)（日本語）

- [https://licenses.opensource.jp/LGPL-3.0/LGPL-3.0.html](https://licenses.opensource.jp/LGPL-3.0/LGPL-3.0.html)（日本語）

#### GPL（GNU General Public License）

GPLは必ずしも無償を意味するものではなく、GPLソフトウェアを有償で提供することもできる。ただし、受領者から求められた場合は、ソースコードを無償で提供しなければならない。また、GPLソフトウェアを改変した場合、あるいは自作のプログラムがGPLのモジュールをライブラリとして呼び出すだけであっても、呼び出し側のソースコード自体もGPLでライセンスしなければならず、製品の受領者にソースコードを開示しなければならない。これは**コピーレフト**とも呼ばれる。利用するだけでソースコードの開示義務が生じることから、GPLに「感染」すると言われることもある。ライブラリのリンクについては、静的リンクの場合はコードが感染するが、動的リンクの場合に感染するかどうかについては議論がある。C、Java、Python、PHPなどでライブラリを通常の方法で利用する場合は、一般に静的リンクとみなされる。ライブラリとしてではなくコマンドとして呼び出す場合は、コードは感染しない。ソースコードは、Webで公開するか、媒体に記録して送付することで開示できるが、実際の送料を超える料金を請求してはならない。また、公開したソースコードのコンパイルに必要なすべてのモジュールも提供しなければならない。

- [https://opensource.org/licenses/GPL-2.0](https://opensource.org/licenses/GPL-2.0)（英語）

- [https://opensource.org/licenses/GPL-3.0](https://opensource.org/licenses/GPL-3.0)（英語）

- [https://licenses.opensource.jp/GPL-2.0/GPL-2.0.html](https://licenses.opensource.jp/GPL-2.0/GPL-2.0.html)（日本語）

- [https://licenses.opensource.jp/GPL-3.0/GPL-3.0.html](https://licenses.opensource.jp/GPL-3.0/GPL-3.0.html)（日本語）

#### AGPL（GNU Affero General Public License）

GPLをベースとしている。GPLでは、開示義務はバイナリを提供した相手に対してのみ生じる。バイナリを配布しない場合、例えばコードをWebサーバに組み込んでWebサービスとして提供する場合には、その利用者にコードを開示する義務はない。AGPLでは、ソフトウェアをサービスとして提供するだけでも、自らの開発コードをAGPLでライセンスし、その利用者が入手できるようにする義務が生じる。

- [https://opensource.org/licenses/AGPL-3.0](https://opensource.org/licenses/AGPL-3.0)（英語）

- [https://licenses.opensource.jp/AGPL-3.0/AGPL-3.0.html](https://licenses.opensource.jp/AGPL-3.0/AGPL-3.0.html)（日本語）

### リンク

- [https://opensource.org/licenses/alphabetical](https://opensource.org/licenses/alphabetical)（英語）

- [https://licenses.opensource.jp/](https://licenses.opensource.jp/)（日本語）

Boost Software License 1.0
Creative Commons Zero v1.0 Universal
Eclipse Public License 2.0
