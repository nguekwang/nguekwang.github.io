---
title: 概要
genre: linux
---

## `/usr`「Unix Sytem Resources」


そして、


## `/bin`「Binary」


実行可能ファイルが多数格納されている。
`/bin`に格納されていない実行可能ファイルの一部が使用される


## `/sbin`


## `/lib`「32ビットアーキテクチャ用ライブラリ」


## `/lib64`「64ビットアーキテクチャ用ライブラリ」


## `/boot` "


## `/root` `root`ユーザーのホームディレクトリ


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


### ブロックデバイス


SATA/SCSIディスク	/dev/sd[a-z], /dev/sd[a-z][0-9]	a-z = ディスク、数字 = パーティション
NVMeドライブ	/dev/nvme[0-9]n[0-9]p[0-9]	高速SSD
MMC/SDカード	/dev/mmcblkX, /dev/mmcblkXpY	組込みシステムで使用
ループバックデバイス	/dev/loopX	ディスクイメージをブロックデバイスとしてマウント
デバイスマッパー	/dev/mapper/*	LVM、cryptsetupなど
光学ドライブ	/dev/sr0, /dev/cdrom	CD/DVDドライブ
RAMディスク	/dev/ramX	模擬的なブロックデバイス


### キャラクタデバイス


仮想コンソール	/dev/tty[1-9]	Ctrl+Alt+F1..F6の端末
疑似端末	/dev/pts/[0-9]+	端末エミュレータが使用
制御端末	/dev/tty, /dev/console	フォアグラウンドセッションに結び付けられる
シリアルポート	/dev/ttyS[0-9]	ハードウェアシリアルインタフェース
USBシリアル	/dev/ttyUSB[0-9]	USB-シリアル変換アダプタ


### 入出力デバイス


## 下位分類	例	備考
キーボード、マウス	/dev/input/eventX	低レベル入力イベント
ジョイスティック	/dev/input/jsX	ゲームコントローラ
タッチパッド	/dev/input/mouseX	マウスへのシンボリックリンクであることが多い


下位分類	例	備考
ALSAサウンドデバイス	/dev/snd/*	ALSAによる音声入出力
OSSデバイス	/dev/dsp, /dev/mixer	レガシーインタフェース
ビデオキャプチャ	/dev/videoX	ウェブカメラ、キャプチャカード（V4L2）


### ネットワークデバイス


### 疑似デバイス


下位分類	例	備考
Null/Zero/Full	/dev/null, /dev/zero, /dev/full	常に空、ゼロ、またはエラー
乱数源	/dev/random, /dev/urandom	エントロピー生成器
時刻/クロック	/dev/rtc, /dev/ptmx	リアルタイムクロック、PTYマスタ


### 特殊デバイス


## `/run`


/runはRAMベース（tmpfs）のファイルシステムであり、メモリ上にのみ存在し、再起動時に消去される。


# linux


## ディストリビューション

## ディストリビューション

# Linuxディストリビューション


Linuxディストリビューションには2種類ある。Arch linuxとそれ以外である ---


## Ubuntu


## ちなみに私はArchを使っている


## Nix

# Nix


[Nix (パッケージ管理システム)](https://ja.wikipedia.org/wiki/Nix_(パッケージ管理システム))


## インストール

## ISOをUSBに書き込む

### Ventoy


```shell
sudo ./Ventoy2Disk.sh -i -g /dev/sdX # Replace X with actual sd number
cp alpine-standard-*-x86_64.iso /run/media/$USER/Ventoy/ # Replace * with actual ISO version
```


### `dd`


```shell
# Coming soon...
```


## ISOのダウンロード

### Alpine


### Arch


[https://geo.mirror.pkgbuild.com/](https://geo.mirror.pkgbuild.com/) [https://geo.mirror.pkgbuild.com/](https://geo.mirror.pkgbuild.com/)でイメージをダウンロードする


```plain text
# Arch Linux Mirror Comparison

## Overview
Comparison of three Arch Linux mirror sites and their characteristics for worldwide
```


利用。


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


所在地とネットワーク状況に基づく、利用可能な最適なミラー。


```plain text
**For specific regional preference:** Choose a direct mirror geographically close to
```


所在地。より予測しやすい性能が得られる可能性がある。


```plain text
## References
- [infania.net Mirror Details - Arch Linux](https://archlinux.org/mirrors/infania.net/)
- [All mirrors - Arch Linux](https://archlinux.org/mirrorlist/all/)
- [Mirrors - Arch Linux Wiki](https://wiki.archlinux.org/title/Mirrors)
```


## 初期ユーザー

## Archがデフォルトで作成するのは以下のみである：

- `root`アカウント（全権限を持つ）
- `sudo`
    - `sudo`は手動でインストールする必要がある。

    ```shell
    pacman -S sudo
    ```

    - `sudo`を前置できるのは非rootユーザーのみである。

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


## 無題

[https://chatgpt.com/share/6848fc59-7a84-8013-b754-834c41917fd2](https://chatgpt.com/share/6848fc59-7a84-8013-b754-834c41917fd2)


## ventoy

```shell
yay -S ventoy-bin
```


## OS
1. プロセス管理
2. プロセススケジューリング
3. メモリ管理
4. デバイスアクセス
5. ファイルシステム
6. メモリ階層
7. ブロック層
8. 仮想化
9. コンテナ

## OSの種類

OS の種類(Android, DOS, iOS, Mac OS, Linux ディストリビューション)は [os-typology.md](../../../ja/blog/os-concepts-ja/) を参照。

## Linuxコマンドドキュメント e4f4e2df3d0e4c54ab1ceaa06540dbfc

# Linuxコマンドドキュメント


# 目次


### [カーネル開発プロセスガイド](https://docs.kernel.org/process/development-process.html#)

- [1. はじめに](https://docs.kernel.org/process/1.Intro.html)
- [2. 開発プロセスの仕組み](https://docs.kernel.org/process/2.Process.html)
- [3. 初期段階の計画](https://docs.kernel.org/process/3.Early-stage.html)
- [4. コードを正しく書く](https://docs.kernel.org/process/4.Coding.html)
- [5. パッチの投稿](https://docs.kernel.org/process/5.Posting.html)
- [6. フォロースルー](https://docs.kernel.org/process/6.Followthrough.html)
- [7. 高度なトピック](https://docs.kernel.org/process/7.AdvancedTopics.html)
- [8. 詳細情報](https://docs.kernel.org/process/8.Conclusion.html)
- [9. 結論](https://docs.kernel.org/process/8.Conclusion.html#conclusion)
- [パッチの提出：コードをカーネルに取り込むための必須ガイド](https://docs.kernel.org/process/submitting-patches.html)
- [行動規範](https://docs.kernel.org/process/code-of-conduct.html)
- [カーネルメンテナハンドブック](https://docs.kernel.org/maintainer/index.html)
- [**開発プロセスに関する全ドキュメント**](https://docs.kernel.org/process/index.html)
    - [Linuxカーネルのライセンス規則](https://docs.kernel.org/process/license-rules.html)
    - [Linuxカーネル開発のHOWTO](https://docs.kernel.org/process/howto.html)
    - [Contributor Covenant行動規範](https://docs.kernel.org/process/code-of-conduct.html)
    - [LinuxカーネルのContributor Covenant行動規範の解釈](https://docs.kernel.org/process/code-of-conduct-interpretation.html)
    - [**カーネル開発プロセスガイド**](https://docs.kernel.org/process/development-process.html#)
    - [1. はじめに](https://docs.kernel.org/process/1.Intro.html)
    - [2. 開発プロセスの仕組み](https://docs.kernel.org/process/2.Process.html)
    - [3. 初期段階の計画](https://docs.kernel.org/process/3.Early-stage.html)
    - [4. コードを正しく書く](https://docs.kernel.org/process/4.Coding.html)
    - [5. パッチの投稿](https://docs.kernel.org/process/5.Posting.html)
    - [6. フォロースルー](https://docs.kernel.org/process/6.Followthrough.html)
    - [7. 高度なトピック](https://docs.kernel.org/process/7.AdvancedTopics.html)
    - [8. 詳細情報](https://docs.kernel.org/process/8.Conclusion.html)
    - [9. 結論](https://docs.kernel.org/process/8.Conclusion.html#conclusion)
    - [パッチの提出：コードをカーネルに取り込むための必須ガイド](https://docs.kernel.org/process/submitting-patches.html)
    - [リグレッションへの対処](https://docs.kernel.org/process/handling-regressions.html)
    - [プログラミング言語](https://docs.kernel.org/process/programming-language.html)
    - [Linuxカーネルのコーディングスタイル](https://docs.kernel.org/process/coding-style.html)
    - [サブシステムおよびメンテナツリー固有の開発プロセスに関する注記](https://docs.kernel.org/process/maintainer-handbooks.html)
    - [カーネルメンテナのためのPGPガイド](https://docs.kernel.org/process/maintainer-pgp-guide.html)
    - [Linux向けメールクライアント情報](https://docs.kernel.org/process/email-clients.html)
    - [Linuxカーネル執行声明](https://docs.kernel.org/process/kernel-enforcement-statement.html)
    - [カーネルドライバ声明](https://docs.kernel.org/process/kernel-driver-statement.html)
    - [セキュリティバグ](https://docs.kernel.org/process/security-bugs.html)
    - [公開制限付きハードウェア問題](https://docs.kernel.org/process/embargoed-hardware-issues.html)
    - [カーネルのコンパイルに必要な最小要件](https://docs.kernel.org/process/changes.html)
    - [Linuxカーネルのドライバインタフェース](https://docs.kernel.org/process/stable-api-nonsense.html)
    - [Linuxカーネルの管理スタイル](https://docs.kernel.org/process/management-style.html)
    - [Linux -stableリリースについて知りたいことのすべて](https://docs.kernel.org/process/stable-kernel-rules.html)
    - [Linuxカーネルのパッチ提出チェックリスト](https://docs.kernel.org/process/submit-checklist.html)
    - [その他のカーネルドキュメントの索引](https://docs.kernel.org/process/kernel-docs.html)
    - [非推奨のインタフェース、言語機能、属性および慣習](https://docs.kernel.org/process/deprecated.html)
    - [メンテナ一覧](https://docs.kernel.org/process/maintainers.html)
    - [研究者向けガイドライン](https://docs.kernel.org/process/researcher-guidelines.html)
    - [Linuxカーネル貢献成熟度モデル](https://docs.kernel.org/process/contribution-maturity-model.html)
    - [Linuxカーネルへのパッチの適用](https://docs.kernel.org/process/applying-patches.html)
    - [バックポートとコンフリクトの解消](https://docs.kernel.org/process/backporting.html)
    - [新しいシステムコールの追加](https://docs.kernel.org/process/adding-syscalls.html)
    - [Linuxのマジックナンバー](https://docs.kernel.org/process/magic-number.html)
    - [「volatile」型クラスを使用すべきでない理由](https://docs.kernel.org/process/volatile-considered-harmful.html)
    - [ioctlの設計を誤る（のを避ける方法）](https://docs.kernel.org/process/botching-up-ioctls.html)
    - [clang-format](https://docs.kernel.org/process/clang-format.html)
    - [開発者向けarch/riscv保守ガイドライン](https://docs.kernel.org/arch/riscv/patch-acceptance.html)
    - [非整列メモリアクセス](https://docs.kernel.org/core-api/unaligned-memory-access.html)
- [コアAPIドキュメント](https://docs.kernel.org/core-api/index.html)
- [ドライバ実装者向けAPIガイド](https://docs.kernel.org/driver-api/index.html)
- [カーネルサブシステムのドキュメント](https://docs.kernel.org/subsystem-apis.html)
- [カーネルにおけるロック](https://docs.kernel.org/locking/index.html)
- [Linuxカーネルのライセンス規則](https://docs.kernel.org/process/license-rules.html)
- [カーネルドキュメントの書き方](https://docs.kernel.org/doc-guide/index.html)
- [カーネル向け開発ツール](https://docs.kernel.org/dev-tools/index.html)
- [カーネルテストガイド](https://docs.kernel.org/dev-tools/testing-overview.html)
- [カーネルハッキングガイド](https://docs.kernel.org/kernel-hacking/index.html)
- [Linuxのトレーシング技術](https://docs.kernel.org/trace/index.html)
- [フォールトインジェクション](https://docs.kernel.org/fault-injection/index.html)
- [カーネルライブパッチ](https://docs.kernel.org/livepatch/index.html)
- [Rust](https://docs.kernel.org/rust/index.html)
- [Linuxカーネル利用者・管理者向けガイド](https://docs.kernel.org/admin-guide/index.html)
- [カーネルビルドシステム](https://docs.kernel.org/kbuild/index.html)
- [問題の報告](https://docs.kernel.org/admin-guide/reporting-issues.html)
- [ユーザー空間ツール](https://docs.kernel.org/tools/index.html)
- [Linuxカーネルのユーザー空間APIガイド](https://docs.kernel.org/userspace-api/index.html)
- [Linuxカーネルのファームウェアガイド](https://docs.kernel.org/firmware-guide/index.html)
- [Open FirmwareとDevicetree](https://docs.kernel.org/devicetree/index.html)
- [CPUアーキテクチャ](https://docs.kernel.org/arch/index.html)
- [未分類のドキュメント](https://docs.kernel.org/staging/index.html)
- [翻訳](https://docs.kernel.org/translations/index.html)

シェル、プロンプト、ファイル内容の読み方などは [posix.md](../../../ja/blog/posix/) を参照。
