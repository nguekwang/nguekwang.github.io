---
title: Arch Linuxにおける光ディスクの利用
genre: linux
---

**Arch Linux**でDVD（および場合によってはCDやBlu-ray）を読み込むには、**動画の再生、データのコピー、コンテンツのリッピング**のうち何を行いたいかに応じて、いくつかのパッケージと設定が必要となる。以下にその包括的な手順を示す。

---

## 1 必要なパッケージのインストール

### DVD/CD/Blu-rayの一般的なサポートのために：

```bash
sudo pacman -S dvd+rw-tools cdrtools cdrdao
```

### データディスク（例：CD-ROMやデータDVD）のマウントとアクセスのために：

```bash
sudo pacman -S udftools
```

---

## 2 メディア再生ツールのインストール（ビデオDVDまたはBlu-ray用）

### VLC（最も一般的な動画プレーヤー）：

```bash
sudo pacman -S vlc
```

### 暗号化されたDVD用にlibdvdライブラリを追加する：

```bash
sudo pacman -S libdvdread libdvdnav libdvdcss
```

これらは、特に暗号化された市販のDVD（映画DVDの大半）に必要である。

---

## 3 ディスクのマウント

GNOMEやKDEなどのデスクトップ環境を使用している場合、ディスクを挿入すると、通常はシステムが自動的に`/run/media/$USER/`以下にマウントする。

自動的にマウントされない場合：

```bash
sudo mount /dev/sr0 /mnt
```

必要に応じて、`/dev/sr0`を正しいデバイスに置き換える（`lsblk`または`dmesg | tail`で確認できる）。

---

## 4 DVD（動画）の再生

VLCを開いて、次のように選択するだけでよい。

```
Media → Open Disc → DVD
```

または、ターミナルから実行する：

```bash
vlc dvd://
```

特定のタイトルまたはチャプターを指定する場合：

```bash
vlc dvd://[device]@1:2
```

---

## 5 Blu-rayのサポート

DRMのためにより複雑であるが、基本的な（暗号化されていない）ディスクであれば動作する可能性がある。

```bash
sudo pacman -S libbluray
```

VLCは`libbluray`を使用して、保護されていないBlu-rayコンテンツを再生する。

**暗号化されたBlu-ray**には**MakeMKV**が必要であるが、これにはライセンス上の制約があり、公式リポジトリに含まれていない場合がある：

```bash
yay -S makemkv
```

その後、次のようにする。

* MakeMKVを使用してBlu-rayを復号し、ファイルにリッピングする。
* VLCまたは他のプレーヤーで再生する。

---

## 6 メディアのコピーまたはリッピング

* 生のISOイメージには**dd**を用いる：

```bash
dd if=/dev/sr0 of=disk.iso bs=2048 status=progress
```

* **K3b**（書き込み・リッピング用のGUI）：

```bash
sudo pacman -S k3b
```

---

## 7 トラブルシューティング

* ユーザーが`optical`グループに属していることを確認する：

```bash
sudo usermod -aG optical $USER
```

* グループへの追加後は、再起動または再ログインする。
* デバイスのパーミッション（`ls -l /dev/sr0`）が読み取り可能であることを確認する。

---

##  任意：自動マウントの有効化（必要な場合）

`udisks2`をインストールして有効化するか、自動マウントを管理するデスクトップ環境（GNOME、KDEなど）を使用する。

---

ディスクで具体的に**何をしたいのか**（動画の視聴、ファイルのコピー、音声のリッピングなど）を知らせてもらえれば、より的確に設定を調整できる。
