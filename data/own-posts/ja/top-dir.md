---
title: Linux Top-Level Directories
genre: linux
---

## `/usr` "Unix Sytem Resources"

## `/bin` "Binary"

実行可能ファイルがたくさん入っています。
Some executable files which aren’t stored in `/bin` are used

## `/sbin`

## `/lib` "Libraries fr 32 bit architecture"

## `/lib64` "Libraries for 64 bit architecture"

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

| Name/Type | Description |
| :--- | :--- |
| `vmlinuz-linux` (or `vmlinuz-<version>`)| The **Linux kernel image** — this is the compressed binary of the Linux kernel that the bootloader loads into memory. |
| `initramfs-linux.img` (or similar, like `initramfs-linux-fallback.img`) | The **initial RAM filesystem (initramfs/initrd)** image — contains drivers and scripts needed to mount the real root filesystem during early boot. |
| `EFI/` (folder) | The **EFI System Partition (ESP) mount point** in some setups, contains EFI bootloaders and related firmware files (if `/boot` is mounted on ESP). |
| `loader/` (folder) | Used by **systemd-boot** (if installed) to hold bootloader config files and entries. |
| `grub/` (folder) | Contains **GRUB bootloader** configuration files and modules (if GRUB is installed). |
| `System.map-<version>` | A symbol table file for the kernel — useful for debugging and kernel development. |
| `config-<version>` | Kernel configuration file showing options used to build the kernel. |

vml — stands for Virtual Memory Linux

lin — from Linux

z — means the file is compressed (usually with gzip)

## `/root`

Home directory of `root` user.

```bash
whoami
root

echo $USER
root

echo $HOME
/root
```

## `/dev`

### Block Devices

SATA/SCSI Disks `/dev/sd[a-z]`, `/dev/sd[a-z][0-9]` `a-z = disk, number = partition`
NVMe Drives `/dev/nvme[0-9]n[0-9]p[0-9]` `High-speed SSDs`
MMC/SD Cards `/dev/mmcblkX`, `/dev/mmcblkXpY` `Used in embedded systems`
Loopback Devices `/dev/loopX` `Mount disk images as block devices`
Device Mapper `/dev/mapper/*` `LVM, cryptsetup, etc.`
Optical Drives `/dev/sr0`, `/dev/cdrom` `CD/DVD drives`
RAM Disks `/dev/ramX` `Simulated block devices`

### Character Devices

Virtual Consoles `/dev/tty[1-9]` `Ctrl+Alt+F1..F6 terminals`
Pseudo Terminals `/dev/pts/[0-9]+` `Used by terminal emulators`
Controlling Terminals `/dev/tty`, `/dev/console` `Bound to foreground session`
Serial Ports `/dev/ttyS[0-9]` `Hardware serial interfaces`
USB Serial `/dev/ttyUSB[0-9]` `USB-to-serial adapters`

### I/O Devices

Keyboards, Mice `/dev/input/eventX` `Low-level input events`
Joysticks `/dev/input/jsX` `Game controllers`
Touchpads `/dev/input/mouseX` `Often symlinked to mice`

ALSA Sound Devices `/dev/snd/*` `Audio input/output via ALSA`
OSS Devices `/dev/dsp`, `/dev/mixer` `Legacy interfaces`
Video Capture `/dev/videoX` `Webcams, capture cards (V4L2)`

### Network Devices

### Pseudo-devices

Null/Zero/Full `/dev/null`, `/dev/zero`, `/dev/full` `Always-empty, zeros, or errors`
Random Sources `/dev/random`, `/dev/urandom` `Entropy generators`
Time/Clock `/dev/rtc`, `/dev/ptmx` `Real-time clock, PTY master`

### Special Devices

## `/run`

`/run` is a RAM-based (`tmpfs`) filesystem, meaning it exists only in memory and is cleared on reboot.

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

# files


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

# filesystem hierarchy standard


## freedesktop.org(fd.o), X Desktop Group (XDG)


interoperability and shared base technology
[https://www.freedesktop.org/](https://www.freedesktop.org/)
[https://share.google/4MMnNQLn5RG3x3JDW](https://share.google/4MMnNQLn5RG3x3JDW)


## User-specific


### `$HOME`


Since `$HOME` might be shared between systems of different architectures, installing compiled binaries to `$HOME/.local/bin` could cause problems when used on systems of differing architectures.


### `$XDG_CONFIG_HOME`


`$HOME/.config`
configuration files


### `$XDG_DATA_HOME`


`$HOME/.local/share`
data files


### `$XDG_STATE_HOME`


`$HOME/.local/state`
state files
state data that

- should persist between (application) restarts
- is not important or portable enough to the user

actions history

- logs
- history
- recently used files

current state of the application that can be reused on a restart

- view
- layout
- open files
- undo history

### `$HOME/.local/bin` (`$PATH`)


executable files


### `$XDG_RUNTIME_DIR`


windowing system
Display server protocol


### $XDG_DATA_DIRS


the preference-ordered set of base directories to search for data files

- in addition to the $XDG_DATA_HOME
- should be separated with a colon ':'.
- /usr/local/share/:/usr/share/

### $XDG_CONFIG_DIRS


the preference-ordered set of base directories to search for configuration files

- in addition to the $XDG_CONFIG_HOME
- should be separated with a colon ':'.
- /etc/xdg

### X Window System (X11, or simply X)


A  for bitmap displaysa


### Wayland


that specifies the communication between a display server and its clients

## freedesktop.org(fd.o), X Desktop Group (XDG)
interoperability and shared base technology 
https://www.freedesktop.org/
https://share.google/4MMnNQLn5RG3x3JDW
## User-specific
### `$HOME`
Since `$HOME` might be shared between systems of different architectures, installing compiled binaries to `$HOME/.local/bin` could cause problems when used on systems of differing architectures.
### `$XDG_CONFIG_HOME` 
`$HOME/.config`
configuration files
### `$XDG_DATA_HOME` 
`$HOME/.local/share`
data files
### `$XDG_STATE_HOME` 
`$HOME/.local/state`
state files 
state data that
- should persist between (application) restarts
- is not important or portable enough to the user

actions history
- logs
- history
- recently used files

current state of the application that can be reused on a restart
- view
- layout
- open files
- undo history
### `$HOME/.local/bin` (`$PATH`)
executable files

### `$XDG_RUNTIME_DIR` 

windowing system
Display server protocol

### $XDG_DATA_DIRS
the preference-ordered set of base directories to search for data files
- in addition to the $XDG_DATA_HOME
- should be separated with a colon ':'.
- /usr/local/share/:/usr/share/

### $XDG_CONFIG_DIRS
the preference-ordered set of base directories to search for configuration files
- in addition to the $XDG_CONFIG_HOME
- should be separated with a colon ':'.
- /etc/xdg

### X Window System (X11, or simply X)
A  for bitmap displaysa
### Wayland 
that specifies the communication between a display server and its clients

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
## `/usr` "Unix Sytem Resources"

そして、
## `/bin` "Binary"
実行可能ファイルがたくさん入っています。
Some executable files which aren’t stored in `/bin` are used 

## `/sbin`

## `/lib` "Libraries fr 32 bit architecture"

## `/lib64` "Libraries for 64 bit architecture"
    
## `/root` Home directory of `root` user
    
    ```bash
    whoami
    root
    
    echo $USER
    root
    
    echo $HOME
    /root
    ```

## `/dev` 

### Block Devices
SATA/SCSI Disks	/dev/sd[a-z], /dev/sd[a-z][0-9]	a-z = disk, number = partition
NVMe Drives	/dev/nvme[0-9]n[0-9]p[0-9]	High-speed SSDs
MMC/SD Cards	/dev/mmcblkX, /dev/mmcblkXpY	Used in embedded systems
Loopback Devices	/dev/loopX	Mount disk images as block devices
Device Mapper	/dev/mapper/*	LVM, cryptsetup, etc.
Optical Drives	/dev/sr0, /dev/cdrom	CD/DVD drives
RAM Disks	/dev/ramX	Simulated block devices

### Character Devices
Virtual Consoles	/dev/tty[1-9]	Ctrl+Alt+F1..F6 terminals
Pseudo Terminals	/dev/pts/[0-9]+	Used by terminal emulators
Controlling Terminals	/dev/tty, /dev/console	Bound to foreground session
Serial Ports	/dev/ttyS[0-9]	Hardware serial interfaces
USB Serial	/dev/ttyUSB[0-9]	USB-to-serial adapters

### I/O Devices
Subtype	Examples	Notes
Keyboards, Mice	/dev/input/eventX	Low-level input events
Joysticks	/dev/input/jsX	Game controllers
Touchpads	/dev/input/mouseX	Often symlinked to mice
---
Subtype	Examples	Notes
ALSA Sound Devices	/dev/snd/*	Audio input/output via ALSA
OSS Devices	/dev/dsp, /dev/mixer	Legacy interfaces
Video Capture	/dev/videoX	Webcams, capture cards (V4L2)

### Network Devices

### Pseudo-devices
Subtype	Examples	Notes
Null/Zero/Full	/dev/null, /dev/zero, /dev/full	Always-empty, zeros, or errors
Random Sources	/dev/random, /dev/urandom	Entropy generators
Time/Clock	/dev/rtc, /dev/ptmx	Real-time clock, PTY master

### Special Devices

## `/run`
/run is a RAM-based (tmpfs) filesystem, meaning it exists only in memory and is cleared on reboot.

# Standard directory structure

**Conclusion: A site for learning computer science practically through OSS.**

### Reason 1: The foundation of computer science is reading source code

CS concepts tend to be abstract, making it hard to visualize concrete behavior through theory alone. Reading actual source code makes those concepts concrete.

### Reason 2: OSS is the ideal learning material

OSS (Open Source Software) is software whose source code anyone can freely download, read, and modify.

Why use OSS:

1. Source code is freely available to read and modify
2. Widely used in real business and development environments
3. Business-specific noise and complexity are stripped away
4. Refined over years by many expert contributors

### Scope: What This Site Covers

Within "computer science," coverage is limited to techniques up to the level of operating with source code. The OS covered is principally Linux and its distributions only.

### Reference: Key OSS Repositories

```sh
git clone --depth 1 <URL>
```

| Project | URL |
|---------|-----|
| Linux   | `https://github.com/torvalds/linux.git` |
| X11     | `https://gitlab.freedesktop.org/xorg/xserver.git` |
| Wayland | `https://gitlab.freedesktop.org/wayland/wayland.git` |

### Structure of this directory

- Modern Linux root directory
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

- This directory structure
| Dir | Maps to |
|-----|---------|
| `boot/` | `/boot` |
| `computer-science/` | — |
| `dev/` | `/dev` |
| `etc/` | `/etc` |
| `file-system/` | `/lost+found`, `/mnt`, `/tmp` |
| `opt/` | `/opt` |
| `proc-sys/` | `/proc`, `/sys` |
| `user-group/` | `/home`, `/root` |
| `usr-merge/` | `/bin`, `/lib`, `/lib64`, `/sbin`, `/usr`, `/var`, `/run`, `/srv` |

## History of the Linux Root Directory Structure

The structure is a layered archaeological site — each directory reflects a constraint or decision from a specific era of computing history.

### Phase 1 — Unix Origins (1969–1970s)

AT&T Bell Labs, PDP-7 then PDP-11. Two physical disk packs: a small boot disk (`/`) and a larger user disk (`/usr`). The split was forced by hardware, not design.

```
/
├── bin        essential binaries (on the boot disk)
├── etc        "et cetera" — miscellaneous config
├── lib        libraries for /bin
├── tmp        temporary files
└── usr        user home directories + less-critical binaries
```

- `/usr` meant "user files" — the backronym "Unix System Resources" came decades later
- `/dev` existed early too, as a mount point for device special files

---

### Phase 2 — BSD Growth (late 1970s–1980s)

Berkeley's BSD Unix expanded `/usr` into a second-tier hierarchy mirroring `/`, and separated user homes out of it.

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

The "split root" idiom (fast boot disk vs. large secondary disk) became cultural even after hardware constraints vanished.

---

### Phase 3 — Early Linux Chaos (1991–1993)

Linus Torvalds released Linux in 1991 with no prescribed layout. Each distro invented its own, making cross-distro scripting impossible.

```
/                   (no standard — varied wildly between distros)
├── bin   or  /usr/bin   (location inconsistent)
├── etc   or  /usr/etc
├── lib   or  /usr/lib
└── ...
```

- Config files scattered with no convention
- Binary paths differed between Slackware, SLS, MCC Interim, etc.

---

### Phase 4 — FSSTND (1993–1994)

The **Filesystem Standard** (Daniel Quinlan, 1993) was the first Linux-specific layout standard. It introduced the key separations still used today.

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

### Phase 5 — FHS Evolution (1994–2011)

FSSTND became the cross-Unix **Filesystem Hierarchy Standard (FHS)**. Additions were incremental over several versions.

| Version | Year | Key addition |
|---------|------|-------------|
| FHS 1.0 | 1994 | First cross-Unix standard |
| FHS 2.0 | 1997 | `/opt`, `/srv` |
| FHS 2.3 | 2004 | Most widely implemented |
| FHS 3.0 | 2015 | Minor clarifications, `/run` formalized |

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

### Phase 6 — The `/usr` Merge (2012–present)

Proposed by Lennart Poettering (~2010). The `/bin`/`/sbin`/`/lib` split from `/usr` was a hardware artifact from Phase 1 — no modern system needs it. Major distros collapsed the split by making top-level paths symlinks.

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


Adoption timeline: Fedora (2012) -> Arch -> Debian/Ubuntu.

---

### Summary Timeline
https://refspecs.linuxfoundation.org/FHS_3.0/fhs/index.html

| Year | Event | Purpose | Full root directory layout at that point |
|------|-------|---------|------------------------------------------|
| 1969 | Unix at Bell Labs; two-disk split creates `/` vs `/usr` | Fit the OS onto a small boot disk; overflow user files to a second larger disk | `/bin` `/dev` `/etc` `/lib`<br>`/tmp` `/usr` |
| 1970s–80s | BSD extends `/usr`; `/home`, `/usr/local` appear | Expand the secondary hierarchy; move user homes out of `/usr` | `/bin` `/dev` `/etc` **`/home`**<br>`/lib` `/tmp` `/usr` |
| 1991 | Linux created; no standard layout | Each distro self-organized; no cross-distro compatibility | *(no standard — varied by distro)* |
| 1993 | FSSTND: first Linux standard; `/var`, `/sbin`, `/proc` added | Unify Linux layouts across distributions to enable portable scripts | `/bin` **`/boot`** `/dev` `/etc`<br>`/home` `/lib` **`/proc`** **`/root`**<br>**`/sbin`** `/tmp` `/usr` **`/var`** |
| 1994 | FHS 1.0: extended to all Unix-likes | Extend the standard beyond Linux to all Unix-like systems | <- same as 1993 |
| 1997 | FHS 2.0: `/opt`, `/srv` added | Add dedicated slots for optional third-party packages and service data | `/bin` `/boot` `/dev` `/etc`<br>`/home` `/lib` **`/mnt`** **`/opt`**<br>`/proc` `/root` `/sbin` **`/srv`**<br>`/tmp` `/usr` `/var` |
| 2003 | Linux 2.6: `/sys` (sysfs) added | Expose kernel objects as a navigable virtual filesystem | + **`/sys`** |
| 2011 | `/run` replaces `/var/run` for early-boot data | Provide a tmpfs-backed directory available before `/var` is mounted | + **`/run`** |
| 2012+ | `/usr` merge adopted by major distros | Eliminate the historical `/bin` vs `/usr/bin` split — a hardware artifact with no modern rationale | `/bin→usr/bin` `/boot` `/dev`<br>`/etc` `/home` `/lib→usr/lib`<br>`/lib64→usr/lib64` `/mnt` `/opt`<br>`/proc` `/root` `/run`<br>`/sbin→usr/sbin` `/srv` `/sys`<br>`/tmp` `/usr` `/var` |
| 2015 | FHS 3.0 (current standard) | Minor clarifications; formally document `/run` | <- same as 2012+ |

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

lazy through.

### 要件

- 論理学
