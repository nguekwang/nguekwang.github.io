---
title: 'Arch Linux: packages and licenses'
genre: linux
---

## arch-linux

[child page: linux-kernel]

[child page: claude]

[child page: neovim]

[child page: licenses]

### installation

#### bare-metal

- `linux` dependency in `base` package
  **It's how an optional dependency of ****`base`**** is displayed.** It means: "`linux` isn't required, but you need it if you're installing on a physical machine."
  - **Format**: Optional dependencies are written as "package name - reason". `(optional)` is the official page's label, and `bare metal support` is the reason.
  - **Meaning**: `base` doesn't have `linux` (the kernel) as a hard dependency. Whether to install it is up to you, and you need it when installing on a physical machine (bare metal).
  - **Why it's not required**: Containers (e.g. Docker) use the host's kernel, so they don't need `linux`. Making it mandatory would pull an unnecessary kernel into containers.
  - **In practice**: Optional dependencies aren't installed automatically, so you specify `linux` yourself, e.g. `pacstrap /mnt base linux linux-firmware`.
  You can also check optional dependencies in the `Optional Deps` field of `pacman -Si base`.

- Installation packages
  https://gitlab.archlinux.org/archlinux/arch-install-scripts
  https://github.com/archlinux/arch-install-scripts
```bash
pacstrap /mnt base linux linux-firmware
```

### alpm-repo

[child page: alpm]

[https://wiki.archlinux.org/title/Official_repositories](https://wiki.archlinux.org/title/Official_repositories)

**official repositories (11)**

|  | main repositories | testing repositories | staging repositories |
| --- | --- | --- | --- |
| **core** | [core](https://wiki.archlinux.org/title/Official_repositories#core) | [core-testing](https://wiki.archlinux.org/title/Official_repositories#core-testing) | [core-staging](https://wiki.archlinux.org/title/Official_repositories#Staging_repositories) |
| **extra** | [extra](https://wiki.archlinux.org/title/Official_repositories#extra) | [extra-testing](https://wiki.archlinux.org/title/Official_repositories#extra-testing) | [extra-staging](https://wiki.archlinux.org/title/Official_repositories#Staging_repositories) |
| **multilib** | [multilib](https://wiki.archlinux.org/title/Official_repositories#multilib) | [multilib-testing](https://wiki.archlinux.org/title/Official_repositories#multilib-testing) | [multilib-staging](https://wiki.archlinux.org/title/Official_repositories#Staging_repositories) |

**testing repositories (additional 2)**

| Repository | Wiki section |
| --- | --- |
| [gnome-unstable](https://wiki.archlinux.org/title/Official_repositories#gnome-unstable) | 2.4 |
| [kde-unstable](https://wiki.archlinux.org/title/Official_repositories#kde-unstable) | 2.5 |

##### `base`(Minimal package set to define a basic Arch Linux installation)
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
[child page: shadow ]
OS横断で使えるUNIXツールキット
[child page: coreutils]
Linux固有のKernel/ハード付近の操作コマンド
[child page: util-linux]

##### `base-devel` (Basic tools to build Arch Linux packages)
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

##### Common to `base*`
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

### 1. Overview of development and distribution of Archlinux packages

#### 1.1. Figures
- 1.1.a. Official maintainers
  Package Maintainer(prev. TU)
  Developer 
- 1.1.b. Users (`entities`)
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
  - are saved for every sync DB you download from
  - are not deleted even if they are removed from the configuration file pacman.conf(5).
  - 配下に、次のようなDBがある。ここには、tarアーカイブ(`bsdtar`で解凍できる)が置かれている。
  `bsdtar` したら、大量のパッケージ名のフォルダがおいてある。
  > Arch Linux Package Management: Library executed under the hood
A package management utility that tracks installed packages on a Linux system.
It features
  - dependency support
  - packagegroups
  - install and uninstall scripts
  - the ability to sync your local machine with a remote repository to automatically upgrade packages.
    - Pacman packages are a zipped tar format.
</details>
- 1.1.c. Servers
  - **build server**
  - **PGP server**
  - **master server**
    - The “master server” isn’t a single fixed URL or physical host for SSH uploads.
    - Arch Linux’s canonical repositories are served through GeoDNS and reverse proxies.
  - **mirror server**
    [bookmark](https://wiki.archlinux.org/title/Mirrors)
    [bookmark](https://archlinux.org/mirrors/)
    - [Tier1](https://archlinux.org/mirrors/tier/1/)
    - [Tier2](https://archlinux.org/mirrors/tier/2/)
    - When you want add a new mirror server…
      [https://wiki.archlinux.org/title/DeveloperWiki:NewMirrors](https://wiki.archlinux.org/title/DeveloperWiki:NewMirrors)
    - When you list all the available mirror servers…
      [https://archlinux.org/mirrorlist/](https://archlinux.org/mirrorlist/)
    - When you want to auto-optimize your mirrorlist (`reflector`)…
      - [Arch Wiki: Reflector](https://wiki.archlinux.org/title/Reflector)
      - [Package page: reflector](https://archlinux.org/packages/extra/any/reflector/)
      - [Mirror status](https://archlinux.org/mirrors/status/)
  - **DNS server**

#### 1.2. Flow
1. Official maintainers develop official repositories.
  - GitLab VS GitHub
    GitHub is flat (`org/repo`), while GitLab lets you nest groups to any depth (`group/subgroup/.../project`), with permissions inherited down the hierarchy
1. Official maintainers push official repositories to Git hosting server.
1. Official maintainers build packages/utilities on official build environment. Output is binary for distribution.
[https://gitlab.archlinux.org/groups/archlinux](https://gitlab.archlinux.org/groups/archlinux)
- 
```
<https://gitlab.archlinux.org/archlinux/packaging>
```
```
<https://geo.mirror.pkgbuild.com>
```

### 2. `pacman`

#### 2.1. SYNOPSIS
```bash
pacman <operation> [options] [targets]
```
- Since version 3.0.0, `pacman` has been the front-end to libalpm(3).
- You can write alternative front-ends with this.

#### 2.2. Operations (9pcs.)
##### 2.2.a. `/var/lib/pacman/` (6pcs.)
**`local/`**
- `D`: Operate on the package database.
- `Q`: Query the package database.
- `R`: Remove package(s) / group(s) from the system.
- `T`: Check dependencies
**`sync/`**
- `S`: Synchronize packages from the remote repositories, including all dependencies required to run the packages.
- `F`: Search for information on pacman DB files/Query the files database.
##### 2.2.b. `/var/cache/pacman/` (1pcs.)
- `U`: Upgrade or add package(s) to the system and install the required dependencies from sync repositories.
##### 2.2.c. pacman itself (2pcs.)
- `V`: Version
- `h`: Help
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

#### 2.3. Options (18pcs.)
##### 2.3.a. Permission specification (3pcs.)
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
##### 2.3.b. Output specification (6pcs.)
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
##### 2.3.c. Path specification (9pcs.)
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

#### What happens when you invoke `pacman`

Specifies an operation with any potential options and targets to operate on.

#### cache

**purpose**
When  pacman  downloads  packages, it  saves them in a cache directory.

- It allows downgrading a package without the need to retrieve the previous version through other means, such as the Arch Linux Archive.

- A package that has been uninstalled can easily be reinstalled directly from the cache directory, without requiring a new download from the repository.

```
/var/cache/pacman/pkg
```

- `desc` ファイルがあり、以下のようなことが書かれている。

#### `<operation>` and `[options]`

リモートサーバは、ただ静的なDBファイルがあるだけで、パッケージについて検索したり走査したりするものは、全てHTTPで取ってきたsync DBをローカルで検索してるだけ。

したがって;

- ミラーが成立する (静的ファイルをコピーするだけでミラーになる)

- pacman.conf の Server 行がただのURLで済む

- オフラインでも -Ss/-Qu/-F が動く(結果は最後の -y 時点のスナップショット)

- 逆に言うと -y を怠ると全操作が古い世界観で動く — "-Su の前に -y しろ" の理由もこれ

#### `[targets]`

- A `target` is usually a package name, file name, URL, or a search string, which can be provided as command line arguments.
Additionally, if stdin is not from a terminal and a single hyphen (-) is passed as an argument, targets will be read from stdin.

#### `pacman -S`

- 実例置き場
  任意依存は pacman -Si base の Optional Deps 欄でも確認できます。

- log
  

- `S`: `S`:

- You can specify:
  - the repository using a space- and/or comma-separated list of package numbers: pacman -S testing/qt.
  - version requirements with `"pkg-name>=X.X"`.
  - groups can be specified as well.
Sequential packages may be selected by specifying the first and last package numbers separated by a hyphen (-).
Excluding packages is achieved by prefixing a number or range of numbers with a caret (^).

Packages that provide other packages are also handled.
A selection prompt is provided if multiple packages providing foo are found.
パッケージの新旧を比較するときは、以下の基準で比較する。

```
Alphanumeric:
 1.0a < 1.0b < 1.0beta < 1.0p < 1.0pre < 1.0rc < 1.0 < 1.0.a < 1.0.1
Numeric:
 1 < 1.0 < 1.1 < 1.1.1 < 1.2 < 2.0 < 3.0.0
```

- `y`
Download a fresh copy of the master package databases (repo.db) from the server.
ダウンロード元のサーバのURLは、pacman.confで指定できる。
This should typically be used each time you use --sysupgrade or -u.
`yy`
全部最新に見えても、強制的にPKG DBの同期を矯正する

- `u`, --sysupgrade
core.db extra.dbなどのローカルDBと、

- `uu`
downgradeも含んで、remoteに同期する。

Additionally, version strings can have an epoch value defined that will overrule any version comparison, unless the epoch values are equal.

```
epoch:version-rel format.
i.e. 2:1.0-1 is always greater than 1:3.6-1.
```

---

- `c`: もう使われていないパッケージのキャッシュを削除する。
`cc`: 使われているものも含めて、すべてのパッケージのキャッシュを削除する。

- g, --groups
Display all the members for each package group specified.
If no group names are provided, all groups will be listed; pass the flag twice to view all groups and their members.

- i: Display information on a given sync database package.
-ii: will also display those packages in all repositories that depend on this package.

- l
List all packages in the specified repositories. Multiple repositories can be specified on the command line.

- q, --quiet

- s, --search <regexp>
This will search each package in the sync databases for names or descriptions that match regexp.
When you include multiple search terms, only packages with descriptions matching ALL of those terms will be returned.

#### `U`, `-upgrade`:

Either a URL or file path can  be specified. This is a “remove-then-add” process. See Upgrade Options below; also see Handling Config Files for an explanation on how pacman takes care of configuration files.

##### Options to apply to `S` and `U`

- w, --downloadonly
Retrieve all packages from the server, but do not install/upgrade anything.

- -asdeps / --asexplicit
Install packages non-explicitly / explicitly;

non-explicitly: fake their install reason to be installed as a dependency

> useful for makepkg and other build-from-source tools that need to install dependencies before building the package.

explicitly: fake their install reason to be explicitly installed.

> useful if  you  want to mark a dependency as explicitly installed so it will not be removed by the --recursive remove operation.

- -ignore <package> / --ignoregroup <group>
Directs pacman to ignore upgrades of package / all packages in group, even if there is one available even if there is one available. Multiple packages / groups can be specified by separating them with a comma.

- -needed
Do not reinstall the targets that are already up-to-date.

- -overwrite <glob>
Bypass file conflict checks and overwrite conflicting files. If the package that is about to be installed contains files that are already installed and match glob, this option will cause all those files to be overwritten. Using --overwrite will not allow overwriting a directory with a file or installing packages with conflicting files and directories. Multiple patterns can be specified by separating them with a comma. May be specified multiple times. Patterns can be negated, such that files matching them will not be overwritten, by prefixing them with an exclamation mark. Subsequent matches will override previous ones. A leading literal exclamation mark or backslash needs to be escaped.

#### `D`

Operates on the package database, modifies certain attributes of the installed packages in pacman’s database, and check the databases for internal consistency.

- -asdeps <package> / --asexplicit <package>
Mark a package as non-explicitly / explicitly installed; in other words, set their install reason to be installed "as a dependency" / "explicitly installed".

- k, --check (available in `D` and `Q`)
Check that the local package database is internally consistent and that all files owned by the given package(s) are present on the system.
If packages are not specified or filter flags are not provided, check all installed packages.
This will check all required files are present and that installed packages have the required dependencies, do not conflict and that multiple packages do not own the same file.
Specifying this option twice will perform:

- a check on the sync databases to ensure all specified dependencies are available

- more detailed file checking including:
  - permissions
  - file sizes
  - modification times
-> for packages that contain the needed mtree file.

- `q`, `-quiet`

#### `Q`

- 実例置き場
  実際に入っている一覧は、インストール後に pacman -Qe（明示的に入れたもの）や pacman -Q（全部）で確認できます。
  。pacman -Ql パッケージ名 でファイル一覧、pacman -Qo $(which コマンド名) でそのコマンドがどのパッケージ由来か確認できます。

View installed packages, their files, and meta information about individual packages (dependencies, conflicts, install date, build date, size).
Can be run against the local  package database or can be used on individual package files.
In the first case, if no package names are provided in the command line, all installed packages will be queried.

- c, --changelog
View the ChangeLog of a package if it exists.

- d, --deps / -e, --explicit
Restrict or filter output to packages installed as dependencies. This option can be combined with -t for listing real orphans packages that were installed as dependencies but are no longer required by any installed package.
Restrict or filter output to explicitly installed packages. This option can be combined with -t to list explicitly installed packages that are not required by any other package.

- g, --groups
Display all packages that are members of a named group. If a name is not specified, list all grouped packages.

- i, --info
Display information on a given package. The -p option can be used if querying a package file instead of the local database.
Passing two --info or -i flags will also display the list of backup files and their modification states.

- l, --list
List all files owned by a given package. Multiple packages can be specified on the command line.

- n, --native / -m, --foreign
Restrict or filter output to packages that were found / not-found in the sync database(s).

> Typically packages that were downloaded manually and installed with --upgrade.

- o, --owns <file>
Search for packages that own the specified file(s). The path can be relative or absolute, and one or more files can be speci‐
fied.

- p, --file
Signifies that the package supplied on the command line is a file and not an entry in the database. The file will be decom‐
pressed and queried. This is useful in combination with --info and --list.

- q, --quiet

- s, --search <regexp>
Search each locally-installed package for names or descriptions that match regexp. When including multiple search terms, only
packages with descriptions matching ALL of those terms are returned.

- t, --unrequired
Restrict or filter output to print only packages neither required nor optionally required by any currently installed package.
Specify this option twice to include packages which are optionally, but not directly, required by another package.

- u, --upgrades
Restrict or filter output to packages that are out-of-date on the local system. Only package versions are used to find outdated
packages; replacements are not checked here. This option works best if the sync database is refreshed using -Sy.

#### `R`: Remove package(s) / group(s) from the system.

Files  belonging  to  the specified package will be deleted, and the database will be updated.
Most configuration files will be saved with a .pacsave extension unless the --nosave option is used. See Remove Options below.

- n, --nosave
Instructs pacman to ignore file backup designations. Normally, when a file is removed from the system, the database is checked to see if the file should be renamed with a .pacsave extension.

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

> provided that
(A) they are not required by other packages
(B) they were not explicitly installed by the user
This operation is recursive and analogous to a backwards --sync operation.
It helps keep a clean system without orphans.
If you want to omit condition (B), pass this option twice (`pacman -Rss`)

##### Options to apply to `S`, `R` and `U` (transaction options)

- d, --nodeps
Skips dependency version checks. Package names are still checked. Normally, pacman will always check a package’s dependency
fields to ensure that all dependencies are installed and there are no package conflicts in the system. Specify this option
twice to skip all dependency checks.

- -assume-installed <package=version>
Add a virtual package "package" with version "version" to the transaction to satisfy dependencies. This allows disabling the
specific dependency checks without affecting all dependency checks. To disable all dependency checking, see the --nodeps option.

- -dbonly
Adds/removes the database entry only, leaving all files in place.

- -noscriptlet
If an install scriptlet exists, do not execute it. Do not use this unless you know what you are doing.

- p, --print
Only print the targets instead of performing the actual operation (sync, remove or upgrade). Use --print-format to specify how
targets are displayed. The default format string is "%l", which displays URLs with -S, file names with -U, and pkgname-pkgver
with -R.

- -print-format <format>
Specify a printf-like format to control the output of the --print operation. The possible attributes are: "%a" for arch, "%b"
for builddate, "%d" for description, "%e" for pkgbase, "%f" for filename, "%g" for base64 encoded PGP signature, "%h" for
sha256sum, "%m" for md5sum, "%n" for pkgname, "%p" for packager, "%v" for pkgver, "%l" for location, "%r" for repository, "%s"
for size, "%C" for checkdepends, "%D" for depends, "%G" for groups, "%H" for conflicts, "%L" for licenses, "%M" for makede‐
pends, "%O" for optional depends, "%P" for provides and "%R" for replaces. Implies --print.

- -noprogressbar
Do not show a progress bar when downloading files. This can be useful for scripts that call pacman and capture the output.

#### Test

- T, --deptest
Check dependencies; this is useful in scripts such as makepkg to check installed packages. This operation will check each dependency specified and return a list of dependencies that are not currently satisfied on the system. This operation accepts no other options. Example usage: pacman -T qt "bash>=3.2".

#### Search

- `F`:
This operation allows you to look for packages owning certain files or display files owned by certain packages.

- y
Download fresh package file databases (repo.files) from the server. Use twice to force a refresh even if databases are up to
date.

- l
List the files owned by the queried package.

- x, --regex
Interpret each query as a regular expression.

- q
--machinereadable
Print each match in a machine readable output format. The format is repository\0pkgname\0pkgver\0path\n with \0 being the NULL character and \n a linefeed.

### AUR

https://wiki.archlinux.org/title/AUR_helpers

paru

https://wiki.archlinux.org/title/Arch_User_Repository

#### AUR helpers

Official list: [AUR helpers - ArchWiki](https://wiki.archlinux.org/title/AUR_helpers)

| Helper | Language | Type | Notes | URL |
| --- | --- | --- | --- | --- |
| paru | Rust | pacman wrapper | Pacman-like UX, handles official repos and AUR together | [https://github.com/Morganamilo/paru](https://github.com/Morganamilo/paru) |
| yay | Go | pacman wrapper | Pacman-like UX, handles official repos and AUR together | [https://github.com/Jguer/yay](https://github.com/Jguer/yay) |
| pikaur | Python | pacman wrapper | Can isolate AUR builds with systemd dynamic users | [https://github.com/actionless/pikaur](https://github.com/actionless/pikaur) |
| aurutils | Shell | Separated (local repo) | Collection of scripts; build and install are separated via a local repository | [https://github.com/aurutils/aurutils](https://github.com/aurutils/aurutils) |
| trizen | Perl | pacman wrapper | Lightweight; development is less active | [https://github.com/trizen/trizen](https://github.com/trizen/trizen) |
| aura | Haskell | pacman wrapper | Handles AUR and pacman, good at downgrading | [https://github.com/fosskers/aura](https://github.com/fosskers/aura) |
| pamac-aur | Vala/C | GUI/CLI | From Manjaro; AUR support must be enabled | [https://aur.archlinux.org/packages/pamac-aur](https://aur.archlinux.org/packages/pamac-aur) |
| yup | Go | pacman wrapper | Less common | [https://github.com/ericm/yup](https://github.com/ericm/yup) |
| pacaur | Bash | pacman wrapper | Discontinued | [https://github.com/rmarquis/pacaur](https://github.com/rmarquis/pacaur) |
| aurman | Python | pacman wrapper | Discontinued | [https://github.com/polygamma/aurman](https://github.com/polygamma/aurman) |

Note: the repository URLs above were written from memory and not verified by search; cross-check with the ArchWiki list.

### alpm-hooks

### libalpm

### pacman-contrib

### makepkg

### pacman.conf

- cache
If you use a network shared cache, see the CleanMethod option in pacman.conf(5).

Pacman  uses  the same logic as rpm to determine action against files that are designated to be backed up. During an upgrade, three
MD5 hashes are used for each backup file to determine the required action: one for the original file installed,  one  for  the  new
file  that  is  about to be installed, and one for the actual file existing on the file system. After comparing these three hashes,
the following scenarios can result:

original=X, current=X, new=X
All three files are the same, so overwrites are not an issue. Install the new file.

original=X, current=X, new=Y
The current file is the same as the original, but the new one differs. Since the user did not ever modify the file, and the new
one may contain improvements or bug fixes, install the new file.

original=X, current=Y, new=X
Both package versions contain the exact same file, but the one on the file system has been modified. Leave the current file  in
place.

original=X, current=Y, new=Y
The new file is identical to the current file. Install the new file.

original=X, current=Y, new=Z
All  three files are different, so install the new file with a .pacnew extension and warn the user. The user must then manually
merge any necessary changes into the original file.

original=NULL, current=Y, new=Z
The package was not previously installed, and the file already exists on the file system. Install the new file with  a  .pacnew
extension and warn the user. The user must then manually merge any necessary changes into the original file.

## arch-linux/licenses

---

OSS licenses include the concept of **copyleft**. It allows you to use and modify OSS, but with the aim of promoting the spread and sharing of OSS, it requires that any source code you use or modify be released as OSS under the same license. **Copyleft licenses** include GPL and AGPL. **Weak (semi-) copyleft licenses** do not require you to release your code if you merely use the software, but do require it if you modify it; examples are LGPL and MPL. **Non-copyleft licenses** have none of these restrictions and impose few conditions; examples are MIT, BSD, and the Apache License.

| **Type** | **License** | **Disclose code to users** | **Disclose code of what you use** | **Disclose code of modifications** | **License notice** | **Modification, copying, redistribution, commercial use** |
| --- | --- | --- | --- | --- | --- | --- |
| Non-copyleft | MIT | Not required | Not required | Not required | Required | Allowed |
|  | BSD | Not required | Not required | Not required | Required | Allowed |
|  | Apache | Not required | Not required | Not required | Required | Allowed |
| Weak copyleft | MPL | Not required | Not required | ***Required*** | Required | Allowed |
|  | LGPL | Not required | Not required | ***Required*** | Required | Allowed |
| Copyleft | GPL | Not required | ***Required*** | ***Required*** | Required | Allowed |
|  | AGPL | ***Required*** | ***Required*** | ***Required*** | Required | Allowed |

### MIT License

Short for Massachusetts Institute of Technology License. It was established by MIT, which developed the X Window System among other things. As long as you include the copyright and permission notice, you may use, modify, copy, and redistribute the software, whether for non-commercial or commercial purposes. Like the 2-clause BSD License, it has few restrictions and is the most widely used license among open-source projects distributed on GitHub.

- [https://opensource.org/licenses/MIT](https://opensource.org/licenses/MIT) (English)

- [https://licenses.opensource.jp/MIT/MIT.html](https://licenses.opensource.jp/MIT/MIT.html) (Japanese)

### BSD Licenses

Short for Berkeley Software Distribution License. It was established by the University of California, Berkeley, which developed BSD-family UNIX. There are 4-clause, 3-clause, and 2-clause versions. You may use, modify, copy, and redistribute the software, whether for non-commercial or commercial purposes.

#### 4-Clause BSD License (Original BSD License)

This is the old BSD license, which required not only that the license be included with the product but also that an acknowledgment appear in advertising materials. It is rarely used today. It has the following terms:

1. When redistributing source code, you must retain the above copyright notice, this list of conditions, and the following disclaimer.

1. When redistributing in binary form, you must reproduce the above copyright notice, this list of conditions, and the following disclaimer in the documentation or other materials distributed with it.

1. All advertising materials mentioning features or use of this software must display the following acknowledgment: "This product includes software developed by ~."

1. The names of the (developer) and contributors may not be used to endorse or promote products derived from this software without specific prior written permission.

#### 3-Clause BSD License (Modified BSD License)

Announced on July 22, 1999, it removes the third clause (the advertising clause) from the 4-clause BSD License, so acknowledgment in advertising materials is no longer required. It is also called the Modified BSD License. It is the most commonly used license in the BSD family.

- [https://opensource.org/licenses/BSD-3-Clause](https://opensource.org/licenses/BSD-3-Clause) (English)

- [https://licenses.opensource.jp/BSD-3-Clause/BSD-3-Clause.html](https://licenses.opensource.jp/BSD-3-Clause/BSD-3-Clause.html) (Japanese)

#### 2-Clause BSD License

It further removes the (now-)third clause from the 3-clause BSD License; equivalently, it removes the third and fourth clauses from the 4-clause BSD License. The restriction on using the names of the (developer) and contributors is lifted.

- [https://opensource.org/licenses/BSD-2-Clause](https://opensource.org/licenses/BSD-2-Clause) (English)

- [https://licenses.opensource.jp/BSD-2-Clause/BSD-2-Clause.html](https://licenses.opensource.jp/BSD-2-Clause/BSD-2-Clause.html) (Japanese)

### Apache License

Like MIT and BSD, it is a permissive license. As long as you state the license, you may use, modify, copy, and redistribute the software, including commercially.

- [https://opensource.org/licenses/Apache-2.0](https://opensource.org/licenses/Apache-2.0) (English)

- [https://licenses.opensource.jp/Apache-2.0/Apache-2.0.html](https://licenses.opensource.jp/Apache-2.0/Apache-2.0.html) (Japanese)

### MPL (Mozilla Public License)

A license first published by Mozilla, sitting roughly between the MIT/BSD/Apache licenses and the GPL, at about the same level as the LGPL. Code that you merely use can be placed under your own license, but if you modify it, the modified version must also be released under the MPL.

- [https://opensource.org/licenses/MPL-1.1](https://opensource.org/licenses/MPL-1.1) (English)

- [https://opensource.org/licenses/MPL-2.0](https://opensource.org/licenses/MPL-2.0) (English)

- [https://licenses.opensource.jp/MPL-1.1/MPL-1.1.html](https://licenses.opensource.jp/MPL-1.1/MPL-1.1.html) (Japanese)

- [https://licenses.opensource.jp/MPL-2.0/MPL-2.0.html](https://licenses.opensource.jp/MPL-2.0/MPL-2.0.html) (Japanese)

### GPL-family Licenses

#### LGPL (GNU Lesser General Public License)

Based on the GPL. Under the GPL, merely calling a GPL module as a library requires you to disclose your development code to the recipients of your product (it "infects" your code). The LGPL relaxes this: merely calling an LGPL module as a library does not require disclosing your code. If you modify an LGPL module, however, you must release the modified source code.

- [https://opensource.org/licenses/LGPL-2.1](https://opensource.org/licenses/LGPL-2.1) (English)

- [https://opensource.org/licenses/LGPL-3.0](https://opensource.org/licenses/LGPL-3.0) (English)

- [https://licenses.opensource.jp/LGPL-2.1/LGPL-2.1.html](https://licenses.opensource.jp/LGPL-2.1/LGPL-2.1.html) (Japanese)

- [https://licenses.opensource.jp/LGPL-3.0/LGPL-3.0.html](https://licenses.opensource.jp/LGPL-3.0/LGPL-3.0.html) (Japanese)

#### GPL (GNU General Public License)

The GPL does not necessarily mean free of charge; you may provide GPL software for a fee. However, you must provide the source code free of charge if a recipient requests it. Also, if you modify GPL software, or even if your own program merely calls a GPL module as a library, the calling source code itself must also be licensed under the GPL, and you must disclose the source code to the recipients of your product. This is also called **copyleft**. Because the obligation to disclose source arises from mere use, it is sometimes said to "infect" you with the GPL. For library linking, static linking infects your code; whether dynamic linking does is disputed. Using a library in the ordinary way in C, Java, Python, PHP, etc. is generally regarded as static linking. Calling it as a command rather than as a library does not infect your code. Source code may be disclosed by publishing it on the web or by sending it on a medium, but you must not charge more than the actual cost of shipping. You must also provide all modules needed to compile the published source code.

- [https://opensource.org/licenses/GPL-2.0](https://opensource.org/licenses/GPL-2.0) (English)

- [https://opensource.org/licenses/GPL-3.0](https://opensource.org/licenses/GPL-3.0) (English)

- [https://licenses.opensource.jp/GPL-2.0/GPL-2.0.html](https://licenses.opensource.jp/GPL-2.0/GPL-2.0.html) (Japanese)

- [https://licenses.opensource.jp/GPL-3.0/GPL-3.0.html](https://licenses.opensource.jp/GPL-3.0/GPL-3.0.html) (Japanese)

#### AGPL (GNU Affero General Public License)

Based on the GPL. Under the GPL, the obligation to disclose applies only to those to whom you provide the binary; if you don't distribute binaries, for example when you embed the code in a web server and offer it as a web service, you have no obligation to disclose your code to its users. Under the AGPL, even merely offering the software as a service obliges you to license your development code under the AGPL and make it available to its users.

- [https://opensource.org/licenses/AGPL-3.0](https://opensource.org/licenses/AGPL-3.0) (English)

- [https://licenses.opensource.jp/AGPL-3.0/AGPL-3.0.html](https://licenses.opensource.jp/AGPL-3.0/AGPL-3.0.html) (Japanese)

### Links

- [https://opensource.org/licenses/alphabetical](https://opensource.org/licenses/alphabetical) (English)

- [https://licenses.opensource.jp/](https://licenses.opensource.jp/) (Japanese)

Boost Software License 1.0
Creative Commons Zero v1.0 Universal
Eclipse Public License 2.0
