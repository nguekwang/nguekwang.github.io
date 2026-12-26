---
title: overview
genre: linux
---

## `/usr` "Unix Sytem Resources"


そして、


## `/bin` "Binary"


実行可能ファイルがたくさん入っています。
Some executable files which aren’t stored in `/bin` are used


## `/sbin`


## `/lib` "Libraries fr 32 bit architecture"


## `/lib64` "Libraries for 64 bit architecture"


## `/boot` "


## `/root` Home directory of `root` user


```plain text
```bash
whoami
root

echo $USER
root

echo $HOME
/root
```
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


## Subtype	Examples	Notes
Keyboards, Mice	/dev/input/eventX	Low-level input events
Joysticks	/dev/input/jsX	Game controllers
Touchpads	/dev/input/mouseX	Often symlinked to mice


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


# linux


## distros

## distros

# Linux Distribution


There are 2 types of Linux distribution; Arch linux and others ---


## Ubuntu


## I use Arch btw


## Nix

# Nix


[Nix (パッケージ管理システム)](https://ja.wikipedia.org/wiki/Nix_(パッケージ管理システム))


## installation

## burn iso to usb

### Ventoy


```shell
sudo ./Ventoy2Disk.sh -i -g /dev/sdX # Replace X with actual sd number
cp alpine-standard-*-x86_64.iso /run/media/$USER/Ventoy/ # Replace * with actual ISO version
```


### `dd`


```shell
# Coming soon...
```


## download iso

### Alpine


### Arch


Download image in [https://geo.mirror.pkgbuild.com/](https://geo.mirror.pkgbuild.com/) [https://geo.mirror.pkgbuild.com/](https://geo.mirror.pkgbuild.com/)


```plain text
# Arch Linux Mirror Comparison

## Overview
Comparison of three Arch Linux mirror sites and their characteristics for worldwide
```


usage.


```plain text
## Summary

| Mirror | Type | Coverage | Best Use Case |
|---|---|---|---|
| geo.mirror.pkgbuild.com | Smart redirector | Worldwide | Default choice for all users |
| infania.net | Direct mirror | Regional (Europe) | European users |
| rackspace.com | Direct mirror | Regional (AU/US) | Australian/US users |

## Recommendation

**For most users:** Use `geo.mirror.pkgbuild.com` as it provides intelligent routing to
```


the best available mirror based on your location and network conditions.


```plain text
**For specific regional preference:** Choose a direct mirror geographically close to
```


your location for potentially more predictable performance.


```plain text
## References
- [infania.net Mirror Details - Arch Linux](https://archlinux.org/mirrors/infania.net/)
- [All mirrors - Arch Linux](https://archlinux.org/mirrorlist/all/)
- [Mirrors - Arch Linux Wiki](https://wiki.archlinux.org/title/Mirrors)
```


## initial users

## By default, Arch only creates:

- A `root` account (with full privileges)
- `sudo`
    - `sudo` has to be installed manually.

    ```shell
    pacman -S sudo
    ```

    - `sudo` can be prefixed only in non-root users.

## 


## iso9660

```plain text
ISOファイル
├── System Area ← 最初の32KB（セクタ16まで）
├── PVD ← セクタ16 meta
├── Path Table ← dir structure list
├── dir record
├── file data
└── Terminator
```


### 確認方法


```shell
isoinfo -i <*.iso> -l
```


## Untitled

[https://chatgpt.com/share/6848fc59-7a84-8013-b754-834c41917fd2](https://chatgpt.com/share/6848fc59-7a84-8013-b754-834c41917fd2)


## ventoy

```shell
yay -S ventoy-bin
```


## os
1. Process management
2. Prcess scheduling
3. Memory management
4. Device access
5. File system
6. Memory hierarhcy
7. Block layer
8. Vitualization
9. Container

## types of oses

OS の種類(Android, DOS, iOS, Mac OS, Linux ディストリビューション)は [os-typology.md](../../../ja/blog/os-concepts-ja/) を参照。

## Linux command documentation e4f4e2df3d0e4c54ab1ceaa06540dbfc

# Linux command documentation


# Contents


### [A guide to the Kernel Development Process](https://docs.kernel.org/process/development-process.html#)

- [1. Introduction](https://docs.kernel.org/process/1.Intro.html)
- [2. How the development process works](https://docs.kernel.org/process/2.Process.html)
- [3. Early-stage planning](https://docs.kernel.org/process/3.Early-stage.html)
- [4. Getting the code right](https://docs.kernel.org/process/4.Coding.html)
- [5. Posting patches](https://docs.kernel.org/process/5.Posting.html)
- [6. Followthrough](https://docs.kernel.org/process/6.Followthrough.html)
- [7. Advanced topics](https://docs.kernel.org/process/7.AdvancedTopics.html)
- [8. For more information](https://docs.kernel.org/process/8.Conclusion.html)
- [9. Conclusion](https://docs.kernel.org/process/8.Conclusion.html#conclusion)
- [Submitting patches: the essential guide to getting your code into the kernel](https://docs.kernel.org/process/submitting-patches.html)
- [Code of conduct](https://docs.kernel.org/process/code-of-conduct.html)
- [Kernel Maintainer Handbook](https://docs.kernel.org/maintainer/index.html)
- [**All development-process docs**](https://docs.kernel.org/process/index.html)
    - [Linux kernel licensing rules](https://docs.kernel.org/process/license-rules.html)
    - [HOWTO do Linux kernel development](https://docs.kernel.org/process/howto.html)
    - [Contributor Covenant Code of Conduct](https://docs.kernel.org/process/code-of-conduct.html)
    - [Linux Kernel Contributor Covenant Code of Conduct Interpretation](https://docs.kernel.org/process/code-of-conduct-interpretation.html)
    - [**A guide to the Kernel Development Process**](https://docs.kernel.org/process/development-process.html#)
    - [1. Introduction](https://docs.kernel.org/process/1.Intro.html)
    - [2. How the development process works](https://docs.kernel.org/process/2.Process.html)
    - [3. Early-stage planning](https://docs.kernel.org/process/3.Early-stage.html)
    - [4. Getting the code right](https://docs.kernel.org/process/4.Coding.html)
    - [5. Posting patches](https://docs.kernel.org/process/5.Posting.html)
    - [6. Followthrough](https://docs.kernel.org/process/6.Followthrough.html)
    - [7. Advanced topics](https://docs.kernel.org/process/7.AdvancedTopics.html)
    - [8. For more information](https://docs.kernel.org/process/8.Conclusion.html)
    - [9. Conclusion](https://docs.kernel.org/process/8.Conclusion.html#conclusion)
    - [Submitting patches: the essential guide to getting your code into the kernel](https://docs.kernel.org/process/submitting-patches.html)
    - [Handling regressions](https://docs.kernel.org/process/handling-regressions.html)
    - [Programming Language](https://docs.kernel.org/process/programming-language.html)
    - [Linux kernel coding style](https://docs.kernel.org/process/coding-style.html)
    - [Subsystem and maintainer tree specific development process notes](https://docs.kernel.org/process/maintainer-handbooks.html)
    - [Kernel Maintainer PGP guide](https://docs.kernel.org/process/maintainer-pgp-guide.html)
    - [Email clients info for Linux](https://docs.kernel.org/process/email-clients.html)
    - [Linux Kernel Enforcement Statement](https://docs.kernel.org/process/kernel-enforcement-statement.html)
    - [Kernel Driver Statement](https://docs.kernel.org/process/kernel-driver-statement.html)
    - [Security bugs](https://docs.kernel.org/process/security-bugs.html)
    - [Embargoed hardware issues](https://docs.kernel.org/process/embargoed-hardware-issues.html)
    - [Minimal requirements to compile the Kernel](https://docs.kernel.org/process/changes.html)
    - [The Linux Kernel Driver Interface](https://docs.kernel.org/process/stable-api-nonsense.html)
    - [Linux kernel management style](https://docs.kernel.org/process/management-style.html)
    - [Everything you ever wanted to know about Linux -stable releases](https://docs.kernel.org/process/stable-kernel-rules.html)
    - [Linux Kernel patch submission checklist](https://docs.kernel.org/process/submit-checklist.html)
    - [Index of Further Kernel Documentation](https://docs.kernel.org/process/kernel-docs.html)
    - [Deprecated Interfaces, Language Features, Attributes, and Conventions](https://docs.kernel.org/process/deprecated.html)
    - [List of maintainers](https://docs.kernel.org/process/maintainers.html)
    - [Researcher Guidelines](https://docs.kernel.org/process/researcher-guidelines.html)
    - [Linux Kernel Contribution Maturity Model](https://docs.kernel.org/process/contribution-maturity-model.html)
    - [Applying Patches To The Linux Kernel](https://docs.kernel.org/process/applying-patches.html)
    - [Backporting and conflict resolution](https://docs.kernel.org/process/backporting.html)
    - [Adding a New System Call](https://docs.kernel.org/process/adding-syscalls.html)
    - [Linux magic numbers](https://docs.kernel.org/process/magic-number.html)
    - [Why the "volatile" type class should not be used](https://docs.kernel.org/process/volatile-considered-harmful.html)
    - [(How to avoid) Botching up ioctls](https://docs.kernel.org/process/botching-up-ioctls.html)
    - [clang-format](https://docs.kernel.org/process/clang-format.html)
    - [arch/riscv maintenance guidelines for developers](https://docs.kernel.org/arch/riscv/patch-acceptance.html)
    - [Unaligned Memory Accesses](https://docs.kernel.org/core-api/unaligned-memory-access.html)
- [Core API Documentation](https://docs.kernel.org/core-api/index.html)
- [Driver implementer's API guide](https://docs.kernel.org/driver-api/index.html)
- [Kernel subsystem documentation](https://docs.kernel.org/subsystem-apis.html)
- [Locking in the kernel](https://docs.kernel.org/locking/index.html)
- [Linux kernel licensing rules](https://docs.kernel.org/process/license-rules.html)
- [How to write kernel documentation](https://docs.kernel.org/doc-guide/index.html)
- [Development tools for the kernel](https://docs.kernel.org/dev-tools/index.html)
- [Kernel Testing Guide](https://docs.kernel.org/dev-tools/testing-overview.html)
- [Kernel Hacking Guides](https://docs.kernel.org/kernel-hacking/index.html)
- [Linux Tracing Technologies](https://docs.kernel.org/trace/index.html)
- [fault-injection](https://docs.kernel.org/fault-injection/index.html)
- [Kernel Livepatching](https://docs.kernel.org/livepatch/index.html)
- [Rust](https://docs.kernel.org/rust/index.html)
- [The Linux kernel user's and administrator's guide](https://docs.kernel.org/admin-guide/index.html)
- [The kernel build system](https://docs.kernel.org/kbuild/index.html)
- [Reporting issues](https://docs.kernel.org/admin-guide/reporting-issues.html)
- [User-space tools](https://docs.kernel.org/tools/index.html)
- [The Linux kernel user-space API guide](https://docs.kernel.org/userspace-api/index.html)
- [The Linux kernel firmware guide](https://docs.kernel.org/firmware-guide/index.html)
- [Open Firmware and Devicetree](https://docs.kernel.org/devicetree/index.html)
- [CPU Architectures](https://docs.kernel.org/arch/index.html)
- [Unsorted Documentation](https://docs.kernel.org/staging/index.html)
- [Translations](https://docs.kernel.org/translations/index.html)

シェル、プロンプト、ファイル内容の読み方などは [posix.md](../../../ja/blog/posix/) を参照。
