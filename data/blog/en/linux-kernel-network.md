---
title: 'Linux kernel: network'
genre: linux
---

## linux-kernel/network

## HTTPの疑問を書いていく。

- start with HTTP
バージョンは指定できる？→できる。

```bash
curl --http1.0      https://example.com
curl --http1.1      https://example.com
curl --http2        https://example.com
curl --http2-prior-knowledge        https://example.com
curl --http3        https://example.com
```

- WEBサーバとは何？
Only with `systemctl enable nginx`,
  ┌──────────┬──────┬───────────────┬───────────┐
│ Version │ Year │ RFC │ Transport │
├──────────┼──────┼───────────────┼───────────┤
│ HTTP/0.9 │ 1991 │ None │ TCP │
├──────────┼──────┼───────────────┼───────────┤
│ HTTP/1.0 │ 1996 │ RFC 1945 │ TCP │
├──────────┼──────┼───────────────┼───────────┤
│ HTTP/1.1 │ 1997 │ RFC 9110–9117 │ TCP │
├──────────┼──────┼───────────────┼───────────┤
│ HTTP/2 │ 2015 │ RFC 9113 │ TCP │
├──────────┼──────┼───────────────┼───────────┤
│ HTTP/3 │ 2022│ RFC 9114 │ QUIC/UDP │
└──────────┴──────┴───────────────┴───────────┘

TCP
QUIC vs UDP

- what is “redirect”?

- Is this one we can write on `/etc/hosts` ?

- What is difference b/n HTTP vs HTTPS?

- SSL certificate?

- I wanna create DNS server.

### remote login

### ssh

## SSH

Telenetの通信は暗号化されていない。

### telnet

## TELNET

### client

```bash
telnet host_name tcp_port_number
```

### host

[https://youtu.be/AdKBl5mQK_M?si=VWIgX-V3cL8AxhYb](https://youtu.be/AdKBl5mQK_M?si=VWIgX-V3cL8AxhYb)

TCP connection1つ使う

コマンドが相手のcomputerに文字列として送信され、相手のcomputerで実行される。

自分のcomputerのI/Oが相手のシェルに繋がっているイメージ

オプション機能

ネットワーク仮想端末

Router、高機能スイッチなどのネットワーク機器にログインしてその機器の設定を行う時にもよく使われます。TELNETでComputerやRouter等の機器にログインするには、自分のログイン名とパスワードがその機器に登録されている必要がある。

ルーター 屋 高機能 スイッチには キーボードがない。設定を行う時には…

- シリアルケーブルでコンピュータと繋ぐ。

または

- TELNET, HTTP, SNMPなどの方法によりネットワーク経由で接続する。

1. [I/O]キーボードから文字列input

1. モード処理（行モード、透過モード）

1. telnetdへ文字列送信

1. シェルに（OS経由して）command文字列送信(ポート間通信)

1. **OS：**シェルからのコマンド解釈、プログラ厶実行し、結果を得る

1. シェルから、コマンドの出力受け取る

1. モード処理（行モード、透過モード）

1. TELNET clientへ送信

1. [I/O]NVT設定に従い、画面へ出力する。

I/Oで入力した文字以外にも オプションをやり取りする機能が用意されている。

- NVT(network virtual terminal)を実現するための制御情報
  このオプションの機能を利用して送信される。

- Mode processing(オプション機能で設定変更)
  **行モード**:改行キー押す毎に送信
  **透過モード**:1文字入力毎に送信

## Gentoo Network Setup via Smartphone Tethering

To bring a fresh Gentoo machine online through a smartphone, share the phone’s
connection over USB. The phone then appears to Gentoo as an ordinary wired
interface that speaks DHCP, so the same `net-setup` / `dhcpcd` workflow used for
a LAN cable applies. The only Gentoo-specific catch is that the USB-network
drivers must be compiled into the kernel of the installed system, otherwise the
link works on the boot media but disappears after the first reboot.

This guide is ordered by installation phase, from the boot media to the
installed system.

---

### Prerequisites

| Item | Requirement |
| --- | --- |
| Boot media | Official Gentoo Minimal Installation CD or Admin CD, already booted |
| Phone | Android or iOS with a tethering plan |
| Cable | USB data cable (charge-only cables do not enumerate the network device) |
| Stage | Networking step of the Handbook, before `emerge` of the world set |

---

### Choosing the Tethering Mode

Use USB tethering. It needs no authentication secrets in the installer and the
host-side drivers are smaller, so it is the minimal and most reliable option for
a clean install. WiFi tethering is the fallback when no cable is available.

| Mode | Host interface | Auth | Kernel drivers needed |
| --- | --- | --- | --- |
| USB tethering | `usb0` (CDC/RNDIS) | None | `USBNET` + `CDCETHER` / `RNDIS_HOST` |
| WiFi tethering | `wlan0` / `wlp*` | WPA2 passphrase | WiFi chipset driver + `cfg80211` |

---

### Phase 1 — Network in the Installation Environment

The boot media kernel already includes the USB-network and common WiFi drivers,
so this phase needs no kernel work. The goal is only to obtain an address.

#### USB tethering

1. Connect the phone with the USB cable.

1. On the phone, enable USB tethering (Android: Settings, Network, Hotspot and
tethering, USB tethering).

1. Confirm the host sees a new interface.

```bash
ip link
```

The tethered link usually appears as `usb0`. Predictable naming may rename it
to a form like `enp0s20f0u1`; use whatever `ip link` reports below.

1. Bring it up with DHCP.

```bash
dhcpcd usb0
```

`net-setup usb0` runs the same step interactively if a guided prompt is
preferred.

#### WiFi tethering (fallback)

1. On the phone, enable the WiFi hotspot and note the SSID and passphrase.

1. Write a wpa_supplicant config from the credentials.

```bash
wpa_passphrase "<SSID>" "<PASSPHRASE>" > /etc/wpa_supplicant/wpa_supplicant.conf
```

1. Associate, then request an address.

```bash
wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf -D nl80211
dhcpcd wlan0
```

#### Test connectivity

```bash
ping -c 3 gentoo.org
```

A reply confirms address, gateway, and DNS are all working. Proceed with the
Handbook only after this succeeds.

---

### Phase 2 — Kernel Configuration of the Installed System

This phase is Gentoo-specific and is the step most often missed. The installer
kernel carries the tethering drivers, but the kernel you compile for the
installed system does not unless these options are set. Configure them during
the kernel step of the Handbook (`make menuconfig`, or the genkernel config).

#### USB tethering drivers

Location: Device Drivers, Network device support, USB Network Adapters.

| Option | Symbol | Purpose |
| --- | --- | --- |
| Multi-purpose USB Networking Framework | `CONFIG_USB_USBNET` | Base usbnet framework |
| CDC Ethernet support | `CONFIG_USB_NET_CDCETHER` | iOS and standards-compliant Android |
| Host for RNDIS and ActiveSync devices | `CONFIG_USB_NET_RNDIS_HOST` | Older / RNDIS-only Android |

Build them in (`y`) rather than as modules so the link is available at early
boot without an initramfs dependency.

```
CONFIG_USB_USBNET=y
CONFIG_USB_NET_CDCETHER=y
CONFIG_USB_NET_RNDIS_HOST=y
```

#### WiFi tethering drivers (only if WiFi is the chosen mode)

Enable `CONFIG_CFG80211` and the driver matching the WiFi chipset reported by
`lspci -k` or `lsusb`. Wireless firmware is often required; install it with
`emerge sys-kernel/linux-firmware` and reference it in the kernel firmware path.

---

### Phase 3 — Persistent Configuration in the Installed System

After the kernel boots, the interface exists but is not brought up
automatically. Make it persistent with one of the following, by init system.

#### Option A — dhcpcd (recommended, init-agnostic)

This is the minimal path. `dhcpcd` brings up any interface that gains a carrier,
including a tethered phone plugged in later, with no per-interface file.

OpenRC:

```bash
emerge --ask net-misc/dhcpcd
rc-update add dhcpcd default
rc-service dhcpcd start
```

systemd:

```bash
emerge --ask net-misc/dhcpcd
systemctl enable --now dhcpcd
```

#### Option B — netifrc (OpenRC, per-interface)

Use this for explicit, per-interface control. Replace `usb0` with the name from
`ip link`.

Edit `/etc/conf.d/net` — add one line declaring the interface as DHCP:

```bash
config_usb0="dhcp"
```

Create the OpenRC service for the interface and enable it at boot:

```bash
emerge --ask net-misc/netifrc
cd /etc/init.d
ln -s net.lo net.usb0
rc-update add net.usb0 default
rc-service net.usb0 start
```

#### Option C — systemd-networkd (systemd)

Create `/etc/systemd/network/10-tether.network` — a unit matching the tether
interface and requesting DHCP:

```
[Match]
Name=usb0

[Network]
DHCP=yes
```

Enable the stack:

```bash
systemctl enable --now systemd-networkd systemd-resolved
```

#### WiFi persistence (only if WiFi is the chosen mode)

Pair wpa_supplicant with whichever option above is in use.

```bash
emerge --ask net-wireless/wpa_supplicant
```

OpenRC with netifrc — set in `/etc/conf.d/net`:

```bash
modules_wlan0="wpa_supplicant"
config_wlan0="dhcp"
```

systemd — enable the per-interface service:

```bash
systemctl enable --now wpa_supplicant@wlan0.service
```

---

### Phase 4 — Verification

Reboot, reconnect the phone, enable tethering, then confirm each layer.

| Layer | Command | Expected |
| --- | --- | --- |
| Link present | `ip link show usb0` | State `UP` |
| Address assigned | `ip addr show usb0` | An `inet` in the phone’s subnet |
| Default route | `ip route` | A `default via` through the phone |
| DNS + reachability | `ping -c 3 gentoo.org` | Replies received |

---

### Phase 5 — Troubleshooting

| Symptom | Likely cause | Action |
| --- | --- | --- |
| No new interface in `ip link` | Charge-only cable, or tethering off on phone | Swap cable; re-enable USB tethering |
| Interface present, no address | DHCP client not running | Run `dhcpcd <iface>`, or start the service from Phase 3 |
| Works on installer, gone after reboot | USB-net drivers missing from kernel | Set the Phase 2 options and rebuild the kernel |
| Android link fails but iOS works | Device needs RNDIS | Confirm `CONFIG_USB_NET_RNDIS_HOST` is enabled |
| Address but no DNS | resolv.conf empty | Ensure `dhcpcd` or `systemd-resolved` manages `/etc/resolv.conf` |

---

### References

- Gentoo Handbook, Installation Networking: [https://wiki.gentoo.org/wiki/Handbook:AMD64/Installation/Networking](https://wiki.gentoo.org/wiki/Handbook:AMD64/Installation/Networking)

- Android USB Tethering: [https://wiki.gentoo.org/wiki/Android_USB_Tethering](https://wiki.gentoo.org/wiki/Android_USB_Tethering)

- Network management using DHCPCD: [https://wiki.gentoo.org/wiki/Network_management_using_DHCPCD](https://wiki.gentoo.org/wiki/Network_management_using_DHCPCD)

- Netifrc: [https://wiki.gentoo.org/wiki/Netifrc](https://wiki.gentoo.org/wiki/Netifrc)

- wpa_supplicant: [https://wiki.gentoo.org/wiki/Wpa_supplicant](https://wiki.gentoo.org/wiki/Wpa_supplicant)

## network

## network

ietf

rfc

プロトコルには様々な規模のものがあるが、階層化して人間にとって理解しやすすく整理している。

[tailscale · best vpn service for secure networks](https://tailscale.com/)

application_layer

transport_layer

network_layer [一番重い]

blockchain

clasificaron of communication

network%20b5ec9e90bcbf4ca8b9607f4aaf29490e/a6352bd1-66d4-4b48-9641-06027ddc9346.png

network%20b5ec9e90bcbf4ca8b9607f4aaf29490e/1000006141.jpg

local~~wide area-network: lan~~wan(no clear definition)

$$line\_speed*[transmission\_efficiency\_or\_line\_utilization]\\= data\_capacity / transmission\_time$$

- 無線lan内の情報をpskで暗号化する方法
  - 事前共有キー
  パスワードを事前に設定しておく方法
  事前に設定された暗号鍵
  - wep(しょぼい)
  - wpa(wepの代わり)
  - wpa2(wpaの進化版)
  - wpa3
  “wpa”, “wpa2”, “wpa3”は規格。
  “wpa personal”, “wpa2 personal”, “wpa3 personal”は「方法」

- classification of computers
  - classifiation_by_role
  - client
  - server
  - web server
  - mail server
  - ftp server
  - database server
  - dns server
  [サーバーとは？特徴やパソコンとの違いを解説](https://office-otasuke.com/archives/254)
  ローカルサーバ/レンタルサーバ

### protocol

**internet_protocol_suite > osi_reference_model**

node = host(ip_adressが付けられているが経路制御を行わない、end_nodeになる機器や機械・装置のこと) + router(ip_adressをつけられていて経路制御を行う機器)

conceptual framework for understanding networking

isoが統一した。あくまで概念的なもの。

practical protocol suite for implementing networks

## WWW

stands for World Wide Web, which is a system of interconnected hypertext documents that are accessed through the internet. The World Wide Web was created in 1989 by British computer scientist Sir Tim Berners-Lee while working at CERN, the European Organization for Nuclear Research.
The World Wide Web has transformed the way we access and share information. It allows people to easily access and share information and media from all over the world. Through the World Wide Web, people can communicate, learn, collaborate, and conduct business in ways that were once impossible.
The World Wide Web is made up of millions of websites, which are hosted on servers all around the world. Websites can contain text, images, audio, video, and other types of content. Users can access websites using a web browser, which is a software application that retrieves and displays web pages.
Overall, the World Wide Web has had a profound impact on society, revolutionizing the way we interact with each other and the world around us.

## websocket 2435483995d34e0f9f40529f7c4497c2

## websocket

一旦接続を確立した後はクライアント側からもサーバ側からも能動的にメッセージを送信することができる。

通信に使用するTCP_portや[**プロトコル**](https://e-words.jp/w/%E3%83%97%E3%83%AD%E3%83%88%E3%82%B3%E3%83%AB.html)（通信規約）、メッセージの形式などはHTTPの仕様を踏襲し、HTTPで確立した[**コネクション**](https://e-words.jp/w/%E3%82%B3%E3%83%8D%E3%82%AF%E3%82%B7%E3%83%A7%E3%83%B3.html)をWebSocketに切り替え（[**アップグレード**](https://e-words.jp/w/%E3%82%A2%E3%83%83%E3%83%97%E3%82%B0%E3%83%AC%E3%83%BC%E3%83%89.html)）ることでWebSocket用の通信路を確保する。

- URI scheme
  [URIスキームとは - IT用語辞典](https://e-words.jp/w/URI%E3%82%B9%E3%82%AD%E3%83%BC%E3%83%A0.html)
  「http:」「[https:」に代わる](https://xn--26j9jmdpa3399a/)[**URIスキーム**](https://e-words.jp/w/URI%E3%82%B9%E3%82%AD%E3%83%BC%E3%83%A0.html)として「`[ws:」および「wss](ws://xn--wss-d03be08arjwf/)`:」が用意されており、「`[ws://](ws://)`[**IPアドレス**](https://e-words.jp/w/IP%E3%82%A2%E3%83%89%E3%83%AC%E3%82%B9.html)や[**ドメイン名**](https://e-words.jp/w/%E3%83%89%E3%83%A1%E3%82%A4%E3%83%B3.html#Section_%E3%83%89%E3%83%A1%E3%82%A4%E3%83%B3%E5%90%8D):[**ポート**](https://e-words.jp/w/%E3%83%9D%E3%83%BC%E3%83%88.html)/[**API**](https://e-words.jp/w/API.html)の[**パス**](https://e-words.jp/w/%E3%83%91%E3%82%B9.html)」という記法で接続先を指定する。

- Ajax（[**XMLHttpRequest**](https://e-words.jp/w/XMLHttpRequest.html)）
  これまでの[**Webページ**](https://e-words.jp/w/Web%E3%83%9A%E3%83%BC%E3%82%B8.html)の受信完了後に任意のタイミングで通信する方式

- Comet（[**ロングポーリング**](https://e-words.jp/w/%E3%83%AD%E3%83%B3%E3%82%B0%E3%83%9D%E3%83%BC%E3%83%AA%E3%83%B3%E3%82%B0.html)）
  サーバ側からの擬似的なプッシュ通信を行う方式

↑双方向かつ[**リアルタイム**](https://e-words.jp/w/%E3%83%AA%E3%82%A2%E3%83%AB%E3%82%BF%E3%82%A4%E3%83%A0%E5%87%A6%E7%90%86.html)なシステムの構築にはいずれも不十分。

独自のプロトコルやネイティブクライアントでしか実現が難しかった効率的な双方向通信環境を[**Webアプリケーション**](https://e-words.jp/w/Web%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3.html)上でシンプルに実装することができるようになる。

- プロトコル仕様
  2011年に[**IETF**](https://e-words.jp/w/IETF.html)によってRFC 6455として標準化。

- API仕様
  2012年に[**W3C**](https://e-words.jp/w/W3C.html)によって「The WebSocket API」として標準化。
  API仕様は[**WHATWG**](https://e-words.jp/w/WHATWG.html)による「HTML Standard」の一部に移行したあと、
  2021年に改めて「WebSockets Standard」として発行された。
  現在は主要なWebブラウザ製品の大半が標準でWebSocket仕様に対応している。

The code of WebSocket is written in the form of JavaScript.

Code of WebSocket

## transport

## なぜトランスポート層が必要なのか?(インターネット層だけではだめな理由)

### 1. コンピュータで扱う通信の内容には様々なアプリケーションで使う情報が混ざっていて、アプリケーションで使う情報が分からないから。

### 2. パケットが経路上で破棄されるかもしれないから。

## インターネット層の欠点を補う方法

### 1. アプリケーションを区別する「ポート番号」

### 2.

以上のそれぞれの問題を
プッシュ通信ってこと?IP使ってデバイスに送信する時はプッシュ通信的な感じだよね。
アプリケーションとは?
「アプリケーション」と聞くと、LINEやGoogle Chrome, Microsoft Excelなどを思い浮かべると思います。しかし、コンピュータサイエンス、特にネットワーク分野においては「ソフトウェアに必要な通信処理の集合」と思ってください。

**SCTP/DCCP**

websocket
UDP lite

## nw

### layout: ‘@layout/Layout.astro’

## 通信はマジで面白い

細かな技術が継ぎ接ぎされて、より良い方へ、より良い方へ、と人間の通信をサポートして、人間の生産性の向上に凄まじく貢献している。

## 「ネットワーク」分野は「セキュリティ」分野と同時に学ぼう

多くのコンピュータサイエンスの専門書や情報技術関連の資格の参考書にいて、ネットワーク分野とセキュリティ分野は棲み分けがされています。
しかし、実際はこの2つの分野は密接に関わっており、分けて学習するのは本質的と言えません。
そこで、当サイトではこの2つを同時に学習します。

## ネットワークの学習の全体像

インターネット層は旅程表を作り、リンク層は切符を作る

## インターネット層で作った旅程表を元にトランスポート層が通信路を作る

## トランスポート層の通信路を元に実際にやりとりしたい内容を書く

## 学ぶ順番

### まずインターネット層とトランスポート層から

#### なぜ？

1. イメージがしやすいから。

1. ネットワークの本質だから。

1. インターネット層はノードの繋ぎ方を統一する。トランスポート層はそれらの情報のやり取り方法を統一する。

リンク層は、インターネット層で仮想的に扱えるようにするためにハード面を統一する。
アプリケーション層は「プログラミング」の領域で、サービスにおける通信の方法を統一する感じ。

### インターネット層

イーサネットに基づくリンク層(物理層/データリンク層)は単一のハブに繋がれたネットワーク(LAN)である。
ネットを跨ぐから、インターネット！インター(ネットワーク)。
The main difference between the intranet and the internet comes down to access. The internet is a global collection of computer networks. It’s an open network, accessible to anyone with a device and an internet connection. In contrast, the intranet is a closed, online network, only accessible to company employees.

### トランスポート層

インターネット層とトランスポート層の行き来を行う
ARP/RARP

/b/cs/network.png

- リンク層

- インターネット層

- トランスポート層

- アプリケーション層

通信形態

[OSI](https://opensource.org/licenses)

## security

## Security in network

- アクセス管理とそのためのユーザ認証
  - ユーザ認証(ログインとログアウト)
  - ID and password
  - biometrics
  - one time password
  - call back
  - Access permission
  - 不正アクセス
  - social engineering
  1000011708.png
  `[image: 1000011708.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000011708.png)`
  1000011709.png
  `[image: 1000011709.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000011709.png)`
  1000011710.png
  `[image: 1000011710.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000011710.png)`
  - 不正アクセスへの対策
  1000011711.png
  `[image: 1000011711.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000011711.png)`
  1000011712.png
  `[image: 1000011712.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000011712.png)`

3 threats in network

- Eavesdropping /ˈiːvzˌdrɒpɪŋ/
  盗聴
  データのやり取りを盗み読まれること

- Tampering /ˈtæmpərɪŋ/ or Data falsification /ˈdeɪtə ˌfɔːlsɪfɪˈkeɪʃən/
  改竄
  データをやり取り中に改ざんされること

- Impersonation /ɪmˌpɜːrsəˈneɪʃən/
  成りすまし
  第三者が正当な人物になりすまして データをやり取りすること

1. そもそもネットワークの仕組みを変える
  - ネットワークの内外を仕切る
  この機能のことをファイヤウォールという。
  ファイヤウォールを実現する仕組み
  パケットフィルタリング
  アプリケーションゲートウェイ(プロキシ)
  - ファイアウォールには、主に以下のような種類があります。
  それぞれ異なるレベルのセキュリティと監視機能を提供します.

1. データ自体を加工する
  - 暗号化(against eavesdropping)
  データを暗号化する
  1000011704.png
  `[image: 1000011704.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000011704.png)`
  1000008250.png
  `[image: 1000008250.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000008250.png)`
  - 共通鍵暗号方式
  [https://youtu.be/vmRkn5JNqa0?si=g17i39aL6dxkWz2j](https://youtu.be/vmRkn5JNqa0?si=g17i39aL6dxkWz2j)
  1. Encrypt plain text
  1000008248.png
  `[image: 1000008248.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000008248.png)`
  - 公開鍵暗号方式
  [https://youtu.be/1jbQTIuDW8g?si=hCc01AENibbL785Y](https://youtu.be/1jbQTIuDW8g?si=hCc01AENibbL785Y)
  1000008249.png
  `[image: 1000008249.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000008249.png)`
  - key pair
  - passphrase protection
  - ハッシュ関数(against tampering)
  - CA(Certification Authority)(against impersonation)

要は防災訓練

ペネトレーションテスト

ファジング

soap

## QUIC(+UDP) e656b8b96418440797259d539908def4

## QUIC(+UDP)

**q**uick **U**DP **i**nternet **c**onnections

UDP(port_numberでapplication識別、checksumでデータ破損チェック)+QUICで1つのtransport protocolの役割果たす。

- verification, encryption
  TCPより堅牢。

- low-latency_connection management
  TCP上で暗号化したHTTPを使う場合、TCPのconnection_managementをTLSのhandshakeが別々に必要だった。QUICではこの2つを同時に行う。

- multiplexing
  TCPで扱うのは1conection, 1streamだが、QUICでは1conectionでmultiple_streamを行う。
  UDPのport_numberを有効に利用でき、NATの負担を減らす

- retransmission
  TCPよりもきめ細かくラウンドトリップ時間を計画し、高精度な再送処理を行う。

- retransmission_control, connection_level-flow_control
  TCPは一つconectionで1つのstreamを扱うので、packetの喪失が起こると通信が止まる。
  QUICでは、1つのconectionでmultiple_streamをcontrolする。

- migration of connection
  IP_adressが変わった時にconectionが維持される。

QUIC(+UDP)%20e656b8b96418440797259d539908def4/image-1696690652441.jpg2067602120683881687.jpg

REST API

FTP, SFTP, FTPSを理解りたい

## SCTP 61c64e096fe6475bb4df6fb1865d5ddc

## SCTP

stream control transmission protocol

TCPと同様にdataの到達性に関する信頼性を提供する。

- message-unit communication

- multihoming available

- multiple-stream

- TTL of message difinable

## network

### application_layer

めっちゃきれい。この階層は全てのプロトコルが並列。
その理由は、TCP/IPレイヤーで抽象化してくれているから。

サーバ側から能動的に情報を送信する通信方式をプッシュ型という。
一方、クライアントからの要求に基づいてサーバが応答する方式はプル型という。

アプリケーションソフトが個別の具体的な目的のために利用するプロトコル群
アプリケーション間で交換するメッセージのデータ形式や、相手方への処理の依頼や応答の返送などの手順を定める。

#### URI scheme

インターネット上の資源の所在を表すURI/URLの先頭部分。
資源に到達するための手段を表したもの。
これに続けてコロン記号を挟んで資源の位置を続けて記述する。
資源の位置の表記法はスキームの種類ごとに個別に定められている。

URIおよびURLはネット上に存在する様々な対象（データ、サービス、機器など）の識別名や所在を書き表すための統一された書式。

`http:` : 資源の種類やアクセス方法などを表しており、HTTPでWeb上の資源にアクセスするためにある
`https:` : SSL/TLSで暗号化されたWebアクセス
`ftp:` : FTPでファイルを送受信する
`file:` : コンピュータ内のファイルシステムにアクセスする
`mailto:` : 電子メールの送信先を指定する

電子メール送信のためのSMTP（Simple Mail Transfer Protocol）
メール受信のためのpop（post office protocol）
IMAP（Internet Mail Access Protocol）

時刻同期を行うNTP（Network Time Protocol）

ネットワーク管理のためのSNMP（Simple Network Management Protocol）

上位の[**アプリケーション層**](https://e-words.jp/w/%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E5%B1%A4.html)（第7層/レイヤ7）からデータを受け取り、適切な形式のデータに変換して下位の[**セッション層**](https://e-words.jp/w/%E3%82%BB%E3%83%83%E3%82%B7%E3%83%A7%E3%83%B3%E5%B1%A4.html)（第5層/L5）へ渡す。また、セッション層から受け取ったデータを解釈し、適切な形式でアプリケーション層へ渡す。通信に用いられるデータの[**暗号化**](https://e-words.jp/w/%E6%9A%97%E5%8F%B7%E5%8C%96.html)や[**圧縮**](https://e-words.jp/w/%E3%83%87%E3%83%BC%E3%82%BF%E5%9C%A7%E7%B8%AE.html#Section_%E5%8F%AF%E9%80%86%E5%9C%A7%E7%B8%AE%E3%81%A8%E9%9D%9E%E5%8F%AF%E9%80%86%E5%9C%A7%E7%B8%AE)、[**ファイル形式**](https://e-words.jp/w/%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E5%BD%A2%E5%BC%8F.html)やデータ形式、[**文字コード**](https://e-words.jp/w/%E6%96%87%E5%AD%97%E3%82%B3%E3%83%BC%E3%83%89.html)の定義や形式間の変換などの役割を果たす。データ形式の規定や変換方法などを定義している

[**SSL**](https://e-words.jp/w/SSL.html)/[**TLS**](https://e-words.jp/w/TLS.html)のように[**トランスポート層**](https://e-words.jp/w/%E3%83%88%E3%83%A9%E3%83%B3%E3%82%B9%E3%83%9D%E3%83%BC%E3%83%88%E5%B1%A4.html)や[**ネットワーク層**](https://e-words.jp/w/%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%B1%A4.html)のプロトコルがアプリケーション層に対して透過的に暗号化や圧縮などの機能を提供する場合もある。

- session and connection
  session: link between applications
  connection: link between nodes.

[**認証**](https://e-words.jp/w/%E8%AA%8D%E8%A8%BC.html)や[**ログイン**](https://e-words.jp/w/%E3%83%AD%E3%82%B0%E3%82%A4%E3%83%B3.html)などセッションの開始・確立、[**ログアウト**](https://e-words.jp/w/%E3%83%AD%E3%82%B0%E3%82%A2%E3%82%A6%E3%83%88.html)などの終了、また、中断されたセッションの再確立などの手続きやデータ形式を定めている。

### arp

### layout: ‘@layout/Layout.astro’

MAC=ARP(IP)

## ARP(address_resolution_protocol)

TCP/IPネットワークでイーサネットフレームを送信するには、あて先のMACアドレスを指定する必要がある。ARPは、MACアドレスをあて先のIPアドレスから求めるためのプロトコル。

あて先MACアドレスが分からない場合、送信元はIPアドレスのMACアドレスを問い合わせるARPリクエストをブロードキャストで送信する。このリクエストに対して、指定されたIPアドレスを持っていないマシンは応答しないが、持っているマシンはMACアドレスを通知するARPリプライを返す。これにより、送信元はMACアドレスを入手でき、イーサネットフレームを作成できるようになる。

取得したMACアドレスは、IPアドレスとひも付けされてARPテーブルに保存される。以降のデータ通信は、ARPテーブルを参照して送信される。ただし、MACアドレスに割り振られたIPアドレスは変更されることがある。そこで、ARPテーブルでは保存する期間をARPキャッシュとして指定し、一定時間が経つとクリアして再度ARPリクエストを求める。ARPキャッシュのクリア時間はOSなどによって異なる。
　なお、ARPキャッシュの内容を表示するには、「arp -a」または「arp -e」のコマンドを、ARPキャッシュを強制的にクリアする場合は「arping -U IPアドレス」をWindowsのコマンドプロンプトなどで実行する。

IPv4ではARP

IPv6ではICMP.

Not only IP_adressMAC_adress is also necessay.

Destination_hostが同じdatalinkにないときはnext hopのrouterのmac_adressを調べることができる。

### System of ARP

How can MAC_adress be obtained?

**ARP_request**

1. Broadcast(to all hosts in that datalink) request_packet(知りたいhostのIP_adress) to destination

1. If

→自分のMAC_adressを埋め込んでresponse_packet送信
  1. 送られたIP_adressと一致する
  1. 送られたIP_adressと一致しない
→無視？

1. request_packet送った側もresponce_packet送った側も、お互いのMAC_adressはcacheする(毎回ARP通信しないで良くなる)。しばらくしてcacheを捨てる(MAC_adressが変わっても通信障害起こさないようになる)。

**ARP_responce**

### cidr

### layout: ‘@layout/Layout.astro’

## CIDR(classless_inter_domain_routing)

IPv4のaddress_asignmentを効率的に行う方式。subnet_maskを使ってどこまでがnetwork_adressなのかを示すことで、任意の長さの(1_bit単位での)network_adressを指定することができる。
CIDR記法では、IP_adressの後ろにnetwork_adressの長さのbit数を/で区切って記述。

1. ネットワークアドレス部の桁数(ビット数)を

```javascript
10101010.10101010.10101010.10101010/26
```

プレフィックス(prefix): IPアドレスの後ろに付け足すネットワークアドレス部の桁数のこと

### メリット

CIDRの場合は縮小もできるためネットワークを集約するなどの柔軟な構成が可能。IPv6でも可能。

### classful

### layout: ‘@layout/Layout.astro’

## IPアドレスのクラス

### 各クラスの説明

1. クラスにはA, B, C, D, Eの5種類あります。

1. 「IPアドレスの数字列の初めに、**0が何番目に来るか**」によってクラスが決まります。クラスを決定する最初の数ビットのことを上位ビット(leading bits)と言う。

- クラスA: 1番目に0が来る(`0...`)。0.0.0.0 – 127.255.255.255

- クラスB: 2番目に0が来る(`10...`)。128.0.0.0 – 191.255.255.255.

- クラスC: 3番目に0が来る(`110...`)。192.0.0.0 – 223.255.255.255.

- クラスD: 4番目に0が来る(`1110...`)。224.0.0.0 – 239.255.255.255.

- クラスE: 0が来ない(`1111...`)。240.0.0.0 – 255.255.255.255.

1. クラスA~Cが決まると、「IPアドレスをどこで分けるか」が決まります。クラスDはマルチキャストであることが決まります。クラスEは研究機関の実験用にとってあるIPアドレスです。研究機関のネットワーク研究者以外はこのクラスのIPアドレスを使えません。

- クラスA: 8/9

- クラスB: 16/17

- クラスC: 24/25

- クラスD: マルチキャスト

- クラスE: 研究機関の実験用

### Private

- Class A: 10.0.0.0 ~ 10.255.255.255

- Class B: 172.16.0.0 ~ 172.31.255.255

- Class C: 192.168.0.0 ~ 192.168.255.255

### クラスに分ける理由

クラスD/Eには特別な働きがあるので、クラスを分ける必要がありそうです。しかし、なぜクラスA/B/Cの違いは必要なのでしょうか。それは、あるネットワークにおいて、**接続できるホストの数(コンピュータの数)を調整するため**です。そしてそれによって、ネットワークの規模によって地球上で使える**IPアドレスを分類する**ためです。

- クラスA: **ホストアドレス部**が24ビット →　2^24-2(**16777214**)個のホストを設定可能

- クラスB: **ホストアドレス部**が16ビット →　2^16-2(**65534**)個のホストを設定可能

- クラスC: **ホストアドレス部**が8ビット →　2^8-2(**254**)個のホストを設定可能

つまり、クラスAは大規模、クラスBは中規模、クラスCは小規模なネットワークと言えます。

### IPアドレスの分布

[GeeksForGeeks](https://www.geeksforgeeks.org/introduction-of-classful-ip-addressing/)より

/b/cs/classful-ip-address-occupancy.png

- クラスAは2^7-2(126)

- クラスBは2^14-2(16382)

- クラスCは2^21-2(2097150)

## ネットワークを分割するサブネットマスク

### サブネットマスク

本来ホストアドレス部だった部分を一部使ってサブネット(更に分割されたネットワーク)を表すビットとして扱います。
サブネットマスクは、IPアドレスと対応しており、IPアドレスと一緒に使わないと意味がありません。そのため、32bitのbit列になります。

1. IPアドレスのクラスを確認します。ここでは、クラスBだと仮定します。

```javascript
10101010.10101010.10101010.10101010
```

1. そのクラスの、IPアドレスのネットワークアドレス部のビット数(桁数)を思い出します。クラスBなら16ビットですね。

```javascript
// ネットワークアドレス部(host_ID)
10101010.10101010.|10101010.10101010
```

1. サブネットマスクを作る。サブネットの識別子を含むホストアドレス部rest_bit(host_ID)サブネット(subnet_ID)に当たる部分を含めたネットワークアドレス部を全て`1`、ホストアドレス部を全て`0`。

```javascript
// サブネットマスク
11111111.11111111.11000000.00000000
```

1. サブネットマスクをIPアドレスと併記する

```javascript
10101010.10101010.10101010.10101010/11111111.11111111.11000000.00000000
```

### communication methods

### layout: ‘@layout/Layout.astro’

## 通信形態

クライアント/サーバ方式以外の通信形態には、以下のようなものがあります：

1. **ピアツーピア（P2P）**:
  - 参加者同士が直接接続し、リソースやデータを共有する形態。例として、ファイル共有ソフトウェア（BitTorrentなど）やVoIP（Skypeなど）がある。

1. **ブロードキャスト**:
  - 一つのデータを複数の受信者に同時に送信する方法。ネットワーク内のすべてのデバイスが受信できる。

1. **マルチキャスト**:
  - 特定のグループに対してデータを送信する方式。ブロードキャストよりも効率的で、IPマルチキャストを使用することが一般的。

1. **プッシュ型通信**:
  - サーバーがクライアントに対してデータを積極的に送信する形態。通知やリアルタイムデータの更新に使われる。

1. **イベント駆動型通信**:
  - 特定のイベントが発生したときに、システムが通知を送る形式。メッセージキューやWebhooksがこの例に該当する。

1. **データストリーミング**:
  - データを連続的に送信し、リアルタイムで処理する方法。音声や映像のストリーミングサービス（Netflix、Spotifyなど）に利用される。

1. **グリッドコンピューティング**:
  - 複数のコンピュータが協力して処理を行う方式。リソースを共有して分散処理を実現する。

これらの通信形態は、それぞれ異なる用途や利点を持っています。具体的なニーズや状況に応じて、適切な方法を選ぶことが重要です。さらに詳しい情報が必要であれば教えてください！

## 階層毎にどう関わるか

1. **リンク層**:
  - ネットワーク機器間の直接的な通信を管理します。ブロードキャストやマルチキャストなどの方式は、特にリンク層での通信に関連しています。

1. **インターネット層**:
  - IPアドレスを使ったルーティングやデータの転送を担当します。ピアツーピア通信やマルチキャストは、インターネット層でのアドレッシングやルーティングの要素と関わります。

1. **トランスポート層**:
  - データの送受信を制御し、信頼性やエラー処理を提供します。クライアント/サーバやP2P通信では、TCPやUDPなどのプロトコルが使用され、この層での制御が重要です。

1. **アプリケーション層**:
  - ユーザーが直接使用するアプリケーションの機能を提供します。すべての通信形態がアプリケーション層でのプロトコル（HTTP、FTP、VoIPなど）によって実現されます。

#### まとめ:

クライアント/サーバ方式以外の通信形態は、リンク層からアプリケーション層まで、すべての層に関与します。それぞれの層が協力して、異なる通信方式を支える役割を果たしています。特定の通信形態に焦点を当てた場合、それに関連する層が特に重要になりますが、全体としては満遍なく関わりがあります。さらに知りたい点があれば教えてください！

### curl

#### 1. Protocol Interaction

Use curl to communicate with a wide range of protocols.

HTTP / HTTPS (web requests)

FTP / FTPS (file transfer)

SFTP / SCP (secure file transfer)

SMB / SMBs (Windows shares)

FILE (local files)

LDAP / LDAPS

MQTT

IMAP / SMTP / POP3

RTMP (streaming)

GOPHER

#### 2. Request Types and Methods

Control the HTTP request method.

GET (default)

POST (-d or –data)

PUT (-T or –upload-file)

DELETE, PATCH, OPTIONS, etc. (-X)

HEAD request (-I or –head)

✅ 3. Data Handling

Send or receive data in specific ways.

Upload form data (-F)

Send raw body data (-d, –data-raw, –data-binary)

Download and save output (-o, -O)

Resume downloads (-C -)

Output to stdout, file, or pipe

✅ 4. Header & Cookie Management

Customize headers and session data.

Add custom headers (-H)

Include cookies (–cookie)

Save cookies to file (–cookie-jar)

Read headers only (-I)

Modify User-Agent (-A)

✅ 5. Authentication & Security

Secure your requests.

Basic auth (-u user:pass)

Bearer tokens (-H “Authorization: Bearer …”)

Client certificates (–cert, –key)

CA bundle or SSL control (–cacert, –insecure, etc.)

SSH keys for SFTP

✅ 6. Redirects and Connection Behavior

Control how curl connects and follows requests.

Follow redirects (-L)

Limit redirect depth (–max-redirs)

Timeout control (–connect-timeout, –max-time)

Retry on failure (–retry)

Limit rate (–limit-rate)

IPv4/IPv6 preference (-4, -6)

✅ 7. Debugging and Output Control

Help inspect and debug requests.

Verbose output (-v)

Show headers (-i)

Silent mode (-s)

Dump entire request/response (–trace, –trace-ascii)

Measure timings (-w)

✅ 8. Proxy & Network Options

Manage network routing.

Use HTTP/SOCKS proxy (-x, –socks5)

Set interface (–interface)

Use specific DNS servers (–dns-servers)

Use .netrc files for credentials

Let me know if you want a cheat sheet, diagram, or real-world examples for any of these categories!

### DCCP 938f2788f5f949c78ed67a0723efa5d6

## DCCP

datagram congestion control protocol

### E mail 72986e00b5464ef08241f94362bc93da

### SMTP 6c4321a943464ae482adb387e2e17eb3

## SMTP

### E mail 72986e00b5464ef08241f94362bc93da

## E-mail

SMTP

[メール設定で最初につまずく『SMTP』『POP』『IMAP』 その意味＆設定方法は？](https://time-space.kddi.com/ict-keywords/kaisetsu/20170824/2081.html)

### FTP b2b2e9b3af844d98abc2a76108ed672f

## FTP

### GraphQL

## GraphQL

[Streamlining APIs, Databases, & Microservices | Apollo GraphQL](https://www.apollographql.com/)

### HTTP (Hyper Text Transfer Protocol) 60e7f2630b654450b0954396ea0efc73

## HTTP (Hyper Text Transfer Protocol)

HTTP%20(Hyper%20Text%20Transfer%20Protocol)%2060e7f2630b654450b0954396ea0efc73/Untitled.png

Web上でデータをやりとりするためのプロトコルです。HTTPは、クライアントとサーバーの間で情報を送信するために使用されます。
HTTPは、クライアントとサーバーのやりとりがリクエストとレスポンスの形で行われます。クライアントは、HTTPリクエストを送信し、サーバーはそれに対するHTTPレスポンスを返します。

- request
  HTTPリクエストは、一般的に、HTTPメソッド（GET、POST、PUT、DELETEなど）と、要求するリソース（URI）などの情報を含みます。

- response
  HTTPレスポンスは、一般的に、ステータスコード（200 OK、404 Not Foundなど）と、要求されたリソースのコンテンツを含みます。

other versions of http

最近のバージョンのHTTPであるHTTP/2やHTTP/3では、性能やセキュリティに改良が加えられています。また、HTTPSというHTTPのセキュリティ拡張版が普及し、Web通信におけるデータの暗号化やセキュリティの向上に貢献しています。

- http/2

- http/3

- HTTPS

#### SPA

HTTP%20(Hyper%20Text%20Transfer%20Protocol)%2060e7f2630b654450b0954396ea0efc73/Untitled%201.png

#### Server-less

HTTP%20(Hyper%20Text%20Transfer%20Protocol)%2060e7f2630b654450b0954396ea0efc73/Untitled%202.png

#### JAMstack

HTTP%20(Hyper%20Text%20Transfer%20Protocol)%2060e7f2630b654450b0954396ea0efc73/Untitled%203.png

### HTTP efd18d23837b4861ad6cfbcb58bb8040

## HTTP

## Parse the url

## IP_adress in Cache? or DNS(Domain Name System)

https: 443

http: 80

## Request with IP_adress, asigning port_number

- synchronous_communication & asynchronous_communication
  - synchronous_communication
  **応答が来るまで、ぼーっと待つ**
  リクエストに対し、レスポンスの処理が完了するまで、「ユーザーは新たな操作を行うことができません」。処理の完了を待つ必要がある分、「通信に時間がかかりやすい」という特徴があります。より簡単に言えば、キャッチボールのように通信が行われるのが同期通信なのです。
  - asynchronous_communication
  **気にしないで、処理を進める**
  サーバ側がレスポンスの処理を行っている最中でもユーザーは新たな操作ができるので、スムーズな形でインターネット通信を行うことができます。わかりやすく言えば「さまざまな処理を並列に行える通信方法」という認識でも良いでしょう。

## HTML is responsed

#### Load HTML/CSS

#### Script JS

React, View

#### Web_Rendering

[**Webブラウザ**](https://e-words.jp/w/Web%E3%83%96%E3%83%A9%E3%82%A6%E3%82%B6.html)が[**HTML**](https://e-words.jp/w/HTML.html)や[**CSS**](https://e-words.jp/w/CSS.html)によるページ内容の記述、[**スクリプト**](https://e-words.jp/w/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%97%E3%83%88.html)による動作の記述、画像ファイルやフォントファイルなどの外部データを組み合わせ、一枚の[**Webページ**](https://e-words.jp/w/Web%E3%83%9A%E3%83%BC%E3%82%B8.html)を画面上の表示領域（[**ウィンドウ**](https://e-words.jp/w/%E3%82%A6%E3%82%A3%E3%83%B3%E3%83%89%E3%82%A6.html)）内に描画することを「[**Web**](https://e-words.jp/w/Web.html)レンダリング」という。

[**動的**](https://e-words.jp/w/%E5%8B%95%E7%9A%84.html)にWebページを生成する[**Webアプリケーション**](https://e-words.jp/w/Web%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3.html)の分野では、[**サーバ**](https://e-words.jp/w/%E3%82%B5%E3%83%BC%E3%83%90.html)側の元になるデータからWebブラウザに表示させるHTMLや[**スタイルシート**](https://e-words.jp/w/%E3%82%B9%E3%82%BF%E3%82%A4%E3%83%AB%E3%82%B7%E3%83%BC%E3%83%88.html)、スクリプトなどの記述を生成することを指してレンダリングと呼ぶ場合があり、紛らわしい。

その場合、サーバ側で元データからWebページを生成してWebブラウザに渡す（つまり、通常の[**静的**](https://e-words.jp/w/%E9%9D%99%E7%9A%84.html)なWebページと同じ流れとなる）方式を「サーバサイドレンダリング」（SSR：Server-Side Rendering）、[**ブラウザ**](https://e-words.jp/w/%E3%83%96%E3%83%A9%E3%82%A6%E3%82%B6.html)に元データを渡して[**クライアント**](https://e-words.jp/w/%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88.html)側スクリプトの処理でWebページ（を構成するHTML記述など）を生成する方式を「クライアントサイドレンダリング」（Client-Side Rendering）という。

### internet

### layout: ‘@layout/Layout.astro’

- designating IP address

- network_adress_part(LAN_id)

- host_adress_part(host_id)

- cf. datalink layer

designating Mac address

connecting one pair of node

## IPアドレス

AS(**a**utonomous_**s**ystem)
同じ運用ポリシーのもとで動作するnetworkの集合

routing_inside_AS

IGP(**i**nterior_**g**ateway_**p**rotocol)
RIP(**r**outing_**i**nformation_**p**rotocol)

one of the simplest and oldest routing protocol.

classfulIP has 3(or5)casses

[https://youtu.be/aNV4rVLa_sc?si=J4M6-qq9X6fCcUnV](https://youtu.be/aNV4rVLa_sc?si=J4M6-qq9X6fCcUnV)

- OSPF(**o**pen_**s**hortest_**p**ath_**f**irst)

OSPF （Open Shortest Path First）はリンクステート型ルーティングプロトコル。リンクステート型の　ルーティングプロトコルの特徴は、先に解説したリンクステート型ルーティングプロトコルの通りですが　この解説にOSPFを当てはめて詳細に解説します。OSPFには、IPv4対応の

OSPFv2

（ バージョン2 ）と　IPv6対応の

OSPFv3

（ バージョン3 ）の2種類ありますが、一般的にOSPFといえばOSPFv2を指します。

- EGP(**e**xterior_**g**ateway_**p**rotocol)

assign IP adress
DHCP

global IP address ↔︎ private IP address
NAT

domain → IP_adress

#### DNS

- Why is domain necessary?

Just for human to facilitate memorizing.

IPv4, IPv6どちらでも使われる。

### Hierarchical structure of DNS

Domainは後ろに行くほどDNS server内の階層は高くなる。

### Name server

Host, software which management domain names. Root name server - zone

`plain text host_name.organization_name.ac.jp`

[DNS CNAMEレコードとは？ | Cloudflare](https://www.cloudflare.com/ja-jp/learning/dns/dns-records/dns-cname-record/)

image

A(1)MX(15)x

#### Records

- rule on the name of record

When setting DNS records on Cloudflare or any other DNS management platform, there are specific rules and considerations for naming records. Here are some general rules and guidelines:

1. **Valid Characters:**

- Use letters (a-z, A-Z), numbers (0-9), hyphens (-), and underscores (_) in domain names.

- Avoid using spaces and special characters like !, @, #, $, %, ^, &, *, (, ), etc.

1. **Length Limitations:**

- Keep the total length of the record within reasonable limits. While DNS itself allows longer labels, some systems or applications may have limitations.

1. **Subdomain Hierarchy:**

- If you’re creating subdomains, maintain a hierarchical structure. For example, “`[subdomain.example.com](http://subdomain.example.com/)`” should follow the structure “subdomain” as a subdomain of “`[example.com](http://example.com/)`.”

1. **Starting and Ending Characters:**

- Avoid starting or ending a label with a hyphen (-) to prevent confusion and potential issues.

1. **Case Insensitivity:**

- DNS is generally case-insensitive, but it’s a good practice to use lowercase letters for DNS records. Some systems may display domain names in lowercase by default.

1. **Record Types:**

- Different record types (A, CNAME, MX, etc.) have specific naming conventions. For example, an A record typically points to an IP address, while a CNAME record is an alias for another domain.

1. **Wildcard Records:**

- Cloudflare supports wildcard DNS records, which use an asterisk (*) to match any subdomain. For example, “*.example.com” would match “`[sub1.example.com](http://sub1.example.com/)`” and “`[sub2.example.com](http://sub2.example.com/)`.”

1. **Zone Apex (Root) Record:**

- The zone apex record represents the bare domain (e.g., `[example.com](http://example.com/)`). Some DNS providers require it to be specified as “@” or may automatically handle it.

Always refer to the specific documentation provided by Cloudflare or your DNS provider for any additional rules or features specific to their platform. Additionally, consider DNS propagation time after making changes, as it may take some time for DNS records to be updated globally.

IPv4 ↔︎ IPv6
tunneling

monitoring & troubleshooting of network
ICMP
ICMPv6

ヘッダの構築・情報

VRRP
VRRP(**v**irtual_**r**outer_edundancy_**p**rotocol)

ネットワーク上で複数のルーターを束ね、一体的に運用するための制御情報を伝送するプロトコルの1つ。 複数のルーターを1台の仮想的なルーターとして利用する、予備のルーターにバックアップルーターの機能を持たせることが可能になる。万が一、マスタールーターが機能を停止しても、バックアップルーターが数秒以内に処理を引き継いでくれる。その間、マスタールーターを復帰させれば停止時間なく常時運用できる。

IETFが1998年、RFC2338として標準化（その後RFC5798で置き換え）した規格

シスコシステムズ社が開発したHSRP（Hot Standby Routing Protocol）は、同社のルーター同士の組み合わせを対象としたものだった。それに対し、異なるメーカーの機器を組み合わせて使用できるのがVRRPの最大の利点。
HSRP
IETF

IP単体では相手に届いたかどうかわからない。

経路選択(routing)機能也中継機能を持つ。通信を行うnode(end-system)に相手nodeの物理的な距離を意識させない透過的なデータ転送を行う。

node refers to any device that is connected to a network.

- **etwork_layer** router, L3_switch - LAN同士 - LANとWAN を中継/ルーティング。パケットの宛先IPを元にrouterが持つrouting_tableから転送先のrouter(next_hop)を決定。packetをtransfer.

routerおけるrouting動作。最適経路を動的に決定する、そして経路に関する情報を他のrouterと交換し合うことによって動的に作成・更新されたrouting_tableを使用するrouting。

routing_outside_AS

L3-switch

**d**ynamic_**r**outing_**p**rotocol

下位層のサービス品質の差異を吸収・補完し、上位層に高品質なデータを提供。

送る時にデータを分割してパケットにする

IP: end_nodeどうしの通信の全体を決める

🙅datalink_layerのlink-to-link_communication
(datalink(ノード間)毎に異なるprotocolで運営されている。)

🙆end-to-end_communication
(end_node同士の通信)

datalinkを超えた通信。通信経路となっているdatalinkの違いを覆い隠し、異なる種類のdatalinkであったとしても、その間の連携をとりながらpacketを配送することによって、別のdatalinkに接続されているcomputer間での通信を可能とする。

## **routing**

topology_map各ホストの状態と親子関係を確認できるマップ。

管理対象のネットワークがそれほど大規模でない場合でも、ネットワーク全体をカバーするマップを作ることは十分に役立ちます。例えばそこにノードを追加してネットワークを拡張する場合にも、そのマップはネットワーク全体を把握するために大いに役立ちます。ましてやエンタープライズ規模のネットワークでは、トポロジーマップは完全に必須項目になっています。なぜなら、マップ上のどのノードが動作していないかを示してくれるおかげでネットワークに起きた問題をトラブルシュートする時間と手間が大幅に削減されるのです。

**ネットワークのボトルネックを簡単に見つける**

トポロジーマップに、各ノードやリンクの状況をリアルタイムで表示する高度な機能がある場合（必ずしも世の中にある全ての監視製品にそれがあるとは限りませんが）、ネットワーク管理者は問題発生時にネットワークのボトルネックを簡単に見つけることができます。さらに、トポロジーマップがネットワーク監視ツールと統合されている場合は、アラートが届くよりも前に問題の根本原因を突き止めることができます。もちろんSolarWindsの監視製品なら、こうしたトラブルシュートが可能です。

**ネットワークの実体を理解しやすくする**

ネットワークトポロジマップにより、ネットワーク管理者は「ネットワークの実体」をより具体的に把握することが出来るようになります。ネットワークの実体は、なかなか目には見えにくいものですが、トポロジーマップでネットワーク内のデバイスの関係を視覚化することで、ネットワーク管理者はその実体を把握・理解しやすくなります。また、多数のデバイスやリンクを1つのマップ上に表示することは、それら多数のデバイスを個別に表示するよりも、視認性は明らかに良くなります。

**ネットワーク変更の影響が分かる**

ネットワーク管理者がユーザーの要件に基づいて新しいデバイスを追加したり、ネットワークの構造を変更するのはよくあることです。そして、これらの変更によって悪影響が出てしまうことも、（残念ながら）起こりうることです。それでもネットワークトポロジマップがあれば、デバイスの接続状況を正しく把握することで、間違った変更を避けやすくなりますし、さらに変更がどのような影響を及ぼしうるのかも把握できます。つまり、プロアクティブでいられると言うことです。

**より強力なネットワーク監視システム**

ネットワークトポロジマップとネットワーク監視ツールと組み合わせは、大規模なネットワークを管理する管理者にとって最強のツールとなります。利用可能なすべてのネットワークデバイスでデータを収集し、それをグラフィカル情報として表示することは、ネットワークトポロジマップを持つことの最大の利点です。ネットワークの経路と接続されているデバイスの状況を簡単に確認できます。例えば下記のマップからは、リンクがどんな状態にあるのか簡単に監視できます。遠方にあるサイトのネットワークを管理すること自体は、現代ではたいして難しいことではありませんが、リモートサイトへのリンクがダウンしていると、リモートサイトからデータを収集できなくなります。それでも、そのような問題がマップに反映され、管理者は問題発生場所を特定できます。

### ip address

### layout: ‘@layout/Layout.astro’

## IPアドレスについて

### IPアドレスが割り当てられるもの

IPアドレスは、すべての**ノード**(**ホスト/ルータ**)に割り当てられます。
逆に、リンク層でパケットを中継する機器(ハブ/ブリッジ/リピータ)には割り当てられない。
より厳密に言えば、全ての**インターネットインタフェース**にIPアドレスが割り当てられます。

#### ホスト(エンド)

ホストとは、パソコンのことです。

#### ルータ

ルータとは、ネットワークを繋ぐ機器です。

### MACアドレスとの違い

MACアドレスはリンク層におけるリンク内で機器を識別する。

## IPv4

### IPv4におけるIPアドレスの表し方

1. IPv4のIPアドレスは32ビットで表されます。

`plain text 101010101010101010101010`

1. 8ビットごとに`.`で区切ります。

`plain text 10101010.10101010.10101010.10101010`

1. 区切ったところをそれぞれ10進数で表します。

`plain text 170.170.170.170`

これが通常用いられるv4の**IPアドレス**です。

### IPアドレスの構造

IPアドレスは、実は以下の2つの部分に分けることができます。

#### ネットワーク部(**network number** bit field)

世界中には沢山のネットワーク(LAN)があります。そのうち、どのネットワーク(LAN)にあるのかを表します。

#### ホスト部(**rest** bit field)

一つのネットワーク(LAN)には、沢山のネットワーク(LAN)があります。そのうち、どのホスト(コンピュータ)なのかを表します。

> IPアドレスは、最終的にデータを届けるホスト(コンピュータ)を表すIDです。それを2段階に分けて探すイメージを持ってください。
1回目はネットワーク部を用いて「世界中のネットワークから1つのネットワーク」
2回目はホスト部を用いて「あるネットワークから1つのホスト(コンピュータ)」
と言うように、です。

#### 具体的に見てみる

1. もう一度先ほどのIPアドレスを見てみましょう。

`plain text 101010101010101010101010`

1. 次に、左から8ビット目の値と左から9ビット目の値の間で分けます。

`plain text 10101010|1010101010101010`

1. このうち、左側のパートが**ネットワークアドレス部**、右側が**ホストアドレス部**です。つまり、`10101010`というネットワークの中の、`1010101010101010`というホスト(コンピュータ)であると特定できます。

`plain text 10101010(ネットワークアドレス部)/1010101010101010(ホストアドレス部)`

1. 今回は左から8ビット目の値と左から9ビット目の値の間で分けました。しかしIPアドレスを区切る場所は他にもありえます。そして、この「どこで分けるか」を決める方法は以下の2つあります。

- クラスフルルーティング: 5つの「クラス」に基づいて、IPアドレスの区切る場所を決めます。

- CIDR: 「アドレスプレフィックス」に基づいて、IPアドレスの区切る場所を決めます。

### Private/Global IP address

## IPv6

43億個
全世界のインターネット接続人口を考えると枯渇することが予測される
10^36

### IPv6におけるIPアドレスの表し方

1. IPv6のIPアドレスは128ビットで表されます。

`plain text 10101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010101010`

1. 16ビットごとに`:`で区切ります。

`plain text 1010101010101010:1010101010101010:1010101010101010:1010101010101010:1010101010101010:1010101010101010:1010101010101010:1010101010101010`

1. 分けた16ビットを更に4ビットずつ4つに分けたものが1つの文字に対応します。

`plain text 1010/1010/1010/1010:1010/1010/1010/1010:1010/1010/1010/1010:1010/1010/1010/1010:1010/1010/1010/1010:1010/1010/1010/1010:1010/1010/1010/1010:1010/1010/1010/1010`

`plain text AAAA:AAAA:AAAA:AAAA:AAAA:AAAA:AAAA:AAAA 2001:0db8:ffff:ffff:0000:0000:0000:abcd`

1. 区切ったところをそれぞれ16進数で表します。

1. `0000`のフィールドは省略する

`plain text 2001:0db8:ffff:ffff::::abcd`

1. `0000`が連続したフィールドも1つの`::`で表す。

`plain text 2001:0db8:ffff:ffff::abcd`

1. 先頭の`0`は省略

`plain text 2001:db8:ffff:ffff::abcd`

これが通常用いられるv6の**IPアドレス**です。

### IS IS 8a40a8814e284ae2ab69d9de365d8595

## IS-IS

Intermediate System to Intermediate System

### link

機器とその規格

電装単位

プロトコルはイーサネットが大半。他にもあるにはあるけど、99%イーサネットだと思って間違いない。

1. Physical

1. Data_link

[USB-C](https://en.wikipedia.org/wiki/USB-C)

- MAC_adress
  先頭24bitがOUI(**o**rganizationally_**u**nique_**i**dentifier, vbender_id)
後半24bitがunique_serial_number
  ネットワーク上におけるノードのデバイスに割り当てられた番号。
  メデイアアクセスコントロール
  6B(48b)
  先頭24b OUI vender ID
  後続24b 固有製造番号
  隣接ノード(ケーブルで直結されている・routerを経由しない)間の伝送制御（誤り制御・再送制御）を行う。
MAC_adress: ネットワーク上の機器を識別するため、各機器に付けられている6byte(48bit)のid_number. datelink_layerのaddressにあたる。

無線LAN
スイッチ
VLAN
スパニングツリープロトコル
remote_access_VPN(virtual_private_network)

1. Physical layer

In the context of the OSI (Open Systems Interconnection) model, the physical layer is responsible for the transmission and reception of raw bitstreams over a physical medium. While the physical layer primarily deals with hardware components and physical media, several protocols and standards are associated with this layer to define how data is transmitted. Here is a list of some of the key protocols and standards relevant to the physical layer:

#### 1. **Ethernet (IEEE 802.3)** - Defines a variety of wired networking standards, such as 10Base-T, 100Base-TX, 1000Base-T (Gigabit Ethernet), etc. It specifies the physical media, signaling, and media access control methods.

#### 2. **Wi-Fi (IEEE 802.11)** - Covers a range of wireless networking protocols for local area networking, including Wi-Fi standards such as 802.11a, 802.11b, 802.11g, 802.11n, 802.11ac, and 802.11ax (Wi-Fi 6).

#### 3. **Bluetooth (IEEE 802.15.1)** - A short-range wireless communication protocol for personal area networks (PANs). It specifies how devices communicate over short distances.

#### 4. **SONET/SDH (Synchronous Optical Networking / Synchronous Digital Hierarchy)** - Used in fiber optic communication for high-speed data transmission. SONET is mainly used in North America, while SDH is used internationally.

#### 5. **DSL (Digital Subscriber Line)** - A family of technologies (such as ADSL, VDSL) that provide internet access by transmitting digital data over telephone lines.

#### 6. **PON (Passive Optical Network)** - A fiber-optic telecommunications technology used for delivering broadband network access to end-users.

#### 7. **ISDN (Integrated Services Digital Network)** - A set of communication standards for simultaneous digital transmission of voice, video, data, and other network services over traditional circuits of the public switched telephone network.

#### 8. **DOCSIS (Data Over Cable Service Interface Specification)** - A standard for high-speed data transfer over cable TV (CATV) systems.

#### 9. **Infrared (IrDA)** - A protocol used for short-range communication between devices using infrared light waves.

#### 10. **Fiber Channel** - A high-speed network technology primarily used for storage area networks (SANs). It provides standards for connecting data storage to servers.

#### 11. **Zigbee (IEEE 802.15.4)** - A low-power, low-data-rate wireless communication protocol used for IoT (Internet of Things) devices, smart home automation, and industrial control systems.

#### 12. **USB (Universal Serial Bus)** - A standard for communication between computers and peripheral devices, such as keyboards, mice, printers, and external storage devices.

#### 13. **RS-232/RS-485** - Standards for serial communication, often used in industrial control systems and legacy equipment.

#### 14. **Power Line Communication (PLC)** - A communication technology that uses electrical wiring to carry both data and electric power simultaneously.

#### 15. **NRZ (Non-Return to Zero) / RZ (Return to Zero) / Manchester Encoding** - Encoding schemes used to represent binary data over physical media by manipulating voltage levels.

These protocols and standards help define how physical connections are made, how data is transmitted, and how devices interpret the signals received at the physical layer of the OSI model.

**repeater**

**hub(repeater hub)**

伝送中に減衰した電気信号を再生・増幅する機能を持つ装置。単に伝送距離を延長する時に用いられる。複数の接続口(port)を持つものはリピータハブ。

/b/cs/repeater.jpeg

/b/cs/repeater-animation.gif

/b/cs/hub.jpeg

/b/cs/hub-animation.gif

repeater_hubは全てのportにframeを流す(2.datalink_layerではMAC_adressをもとに送信先のnodeがつながっているportだけにframeを送信する).

`[イーサーネット機器の種類（物理層とデータリンク層の機器）](http://manabu.quu.cc/up/6/e62480.htm)`

- **datelink_layer(node-to-node_communication)**

- **bridge**

OSI基本参照モデルのdatalink_layerのframe(network_layerではpacket)を中継する装置.

MAC_address_tableをもっている。

1. フレーム内のあて先MACアドレス(datalink_layerにおけるaddress)をチェック、そのフレームを他のセグメントに渡すかの判断(中継/フィルタリング)を行う。

1. 接続ノードのMACアドレスを学習して、MACアドレステーブルに記憶し、転送の必要が無いフレームをせき止ることで実現されます。

初期ブロードキャスト時に、応答したフレームからMACアドレスをMACアドレステーブルに追加記憶していきます。

フレームのヘッダ情報を読み取るので、リピータHUBに比べるとすこし通信速度が落ちることになります。しかし、不要な情報を遮断するので、フレームの衝突を軽減し、結果的に通信効率が上がることになります。

/b/cs/bridge-animation.gif

- **switching hub(L2 switch)**

リピータハブ（従来のハブ）と対比するとよい。

ネットワークの中継、集線機器の一種。

- 従来のハブつまりリピータハブの機能(受信したframe)を全て

- ブリッジとして働きます。

- ポート接続される機器のMACアドレスを記憶し、送るべきポートにだけフレームを送出します。

- 内部的にはこの送出切り替えのスイッチがあり、フレームの衝突を無くすことができます。そのため、ネットワーク全体の負荷が軽減し、セキュリティが向上します。なお、あて先を解析するために一時的にデータを蓄える機能があり、速度の違うネットワーク同士の接続にも使えます。

/b/cs/switching-hub.gif

同じ種類のデータリンクだけで接続されているノード間のpacket伝送を

**manner -physical**

- wire: Ethernet
  CSMA/CD(**c**arrier **s**ense **m**ultiple **a**ccess/**c**ollision **d**etection)
  回線を監視、空いている時を狙う。データのコリジョンが起きたらその後ランダムのタイミングで再送する。

**manner -process of data**

non-wire: Wi-Fi
security measure essential

電気信号を扱う。

物理的な通信媒体の特性の差を吸収し、上位層に透過的な伝送路を提供。

- ツイストペアケーブル カテゴリ 構造

- 光ファイバ - 種類 シングル マルチ - 構造

### multicast

### layout: ‘@layout/Layout.astro’

Cf.[良いサイト](https://www.infraexpert.com/study/multicastz03.html)

## Multicast IP Address

◆　マルチキャストアドレス

特定のグループを指定するアドレス、つまりマルチキャストアドレスについて詳細に解説していきます。
　マルチキャストアドレスではクラスDアドレス（224.0.0.0 ～ 239.255.255.255）を使用します。この
　マルチキャストアドレスは宛先アドレスとしてのみ使用され、送信元アドレスはユニキャストアドレスを
　使用します。なお、マルチキャストトラフィックはUDPを使用するので、マルチキャストトラフィックの
　信頼性を確保したい場合、それはアプリケーションやQoSで管理する必要があります。

◆　マルチキャストIPアドレスの構造

マルチキャストのIPアドレスは、32ビットのうち第1オクテットのトップビット「1110」を使用しますが、
　残りの28ビットはクラスA ～ C のように階層構造となっておらず、残りはマルチキャストのグループIDを
　識別するのに使用されます。マルチキャストのグループIDとは「受信するホストのグループ」のことです。

◆　マルチキャストIPアドレスの管理

マルチキャストアドレスは、マルチキャストパケットを送信するスコープ（範囲）により3つに分類されます。

種類 アドレス範囲 説明
リンクローカル 224.0.0.0 ～ 224.0.0.255

同一セグメント上で使用するアドレス。この範囲のアドレスは
　通常、TTL値「1」で送信されるため、ルータで転送されない。

グローバルスコープ 224.0.1.0 ～ 238.255.255.255

企業が、組織間やインターネットで使用するためのアドレス。
　アプリケーションは、アドレスの一部をICANNで予約して使用。

プライベートスコープ 239.0.0.0 ～ 239.255.255.255

企業が、組織内で使用するためのアドレス。
　「239.0.0.0/24」と「239.128.0.0/24」は使用しない事が推奨。

◆　マルチキャストIPアドレスの管理 - 予約済みリンクローカルアドレス

マルチキャストのアドレスの割り当ては ICANN により管理されています。マルチキャストアドレスは、動的
　または静的に割り当てることが可能です。動的なマルチキャストの割り当ては、マルチメディアのアプリケー
　ションがオンデマンドで割り当てます。静的に割り当てられた「Well-Knownアドレス」には以下があります。

マルチキャストアドレス 対象
224.0.0.1 　サブネット上の全てのマルチキャスト対応のホスト
224.0.0.2 　サブネット上の全てのマルチキャスト対応のルータ
224.0.0.5 　全てのOSPFルータ
224.0.0.6 　全てのOSPF DR/BDRルータ
224.0.0.9 　全てのRIPv2ルータ
224.0.0.10 　全てのEIGRPルータ
224.0.0.13 　全てのPIMルータ
224.0.0.18 　全てのVRRPルータ

マルチキャストの技術解説

ネットワークエンジニアとして

Copyright (C) 2002-2024 ネットワークエンジニアとして All Rights Reserved.

### network

## network

IETF

RFC

プロトコルには様々な規模のものがあるが、階層化して人間にとって理解しやすすく整理している。

[Tailscale · Best VPN Service for Secure Networks](https://tailscale.com/)

application_layer

transport_layer

network_layer [一番重い]

Blockchain

Clasificaron of communication

network%20b5ec9e90bcbf4ca8b9607f4aaf29490e/A6352BD1-66D4-4B48-9641-06027DDC9346.png

network%20b5ec9e90bcbf4ca8b9607f4aaf29490e/1000006141.jpg

local~~wide area-network: Lan~~Wan(no clear definition)

$$line\_speed*[transmission\_efficiency\_OR\_line\_utilization]\\= data\_capacity / transmission\_time$$

- 無線LAN内の情報をPSKで暗号化する方法
  - 事前共有キー
  パスワードを事前に設定しておく方法
  事前に設定された暗号鍵
  - WEP(しょぼい)
  - WPA(WEPの代わり)
  - WPA2(WPAの進化版)
  - WPA3
  “WPA”, “WPA2”, “WPA3”は規格。
  “WPA personal”, “WPA2 personal”, “WPA3 personal”は「方法」

- classification of computers
  - classifiation_by_role
  - client
  - server
  - Web server
  - mail server
  - FTP server
  - database server
  - DNS server
  [サーバーとは？特徴やパソコンとの違いを解説](https://office-otasuke.com/archives/254)
  ローカルサーバ/レンタルサーバ

### Protocol

**internet_protocol_suite > OSI_reference_model**

node = host(IP_adressが付けられているが経路制御を行わない、end_nodeになる機器や機械・装置のこと) + router(IP_adressをつけられていて経路制御を行う機器)

conceptual framework for understanding networking

ISOが統一した。あくまで概念的なもの。

practical protocol suite for implementing networks

### nw_security

## Security in network

- アクセス管理とそのためのユーザ認証
  - ユーザ認証(ログインとログアウト)
  - ID and password
  - biometrics
  - one time password
  - call back
  - Access permission
  - 不正アクセス
  - social engineering
  1000011708.png
  `[image: 1000011708.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000011708.png)`
  1000011709.png
  `[image: 1000011709.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000011709.png)`
  1000011710.png
  `[image: 1000011710.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000011710.png)`
  - 不正アクセスへの対策
  1000011711.png
  `[image: 1000011711.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000011711.png)`
  1000011712.png
  `[image: 1000011712.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000011712.png)`

3 threats in network

- Eavesdropping /ˈiːvzˌdrɒpɪŋ/
  盗聴
  データのやり取りを盗み読まれること

- Tampering /ˈtæmpərɪŋ/ or Data falsification /ˈdeɪtə ˌfɔːlsɪfɪˈkeɪʃən/
  改竄
  データをやり取り中に改ざんされること

- Impersonation /ɪmˌpɜːrsəˈneɪʃən/
  成りすまし
  第三者が正当な人物になりすまして データをやり取りすること

1. そもそもネットワークの仕組みを変える
  - ネットワークの内外を仕切る
  この機能のことをファイヤウォールという。
  ファイヤウォールを実現する仕組み
  パケットフィルタリング
  アプリケーションゲートウェイ(プロキシ)
  - ファイアウォールには、主に以下のような種類があります。
  それぞれ異なるレベルのセキュリティと監視機能を提供します.

1. データ自体を加工する
  - 暗号化(against eavesdropping)
  データを暗号化する
  1000011704.png
  `[image: 1000011704.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000011704.png)`
  1000008250.png
  `[image: 1000008250.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000008250.png)`
  - 共通鍵暗号方式
  [https://youtu.be/vmRkn5JNqa0?si=g17i39aL6dxkWz2j](https://youtu.be/vmRkn5JNqa0?si=g17i39aL6dxkWz2j)
  1. Encrypt plain text
  1000008248.png
  `[image: 1000008248.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000008248.png)`
  - 公開鍵暗号方式
  [https://youtu.be/1jbQTIuDW8g?si=hCc01AENibbL785Y](https://youtu.be/1jbQTIuDW8g?si=hCc01AENibbL785Y)
  1000008249.png
  `[image: 1000008249.png](/blog/cs/security/Security%20in%20network%20106496eb7c90808c8adbd066fb9eeb77/1000008249.png)`
  - key pair
  - passphrase protection
  - ハッシュ関数(against tampering)
  - CA(Certification Authority)(against impersonation)

要は防災訓練

ペネトレーションテスト

ファジング

### nw

### layout: ‘@layout/Layout.astro’

## 通信はマジで面白い

細かな技術が継ぎ接ぎされて、より良い方へ、より良い方へ、と人間の通信をサポートして、人間の生産性の向上に凄まじく貢献している。

## 「ネットワーク」分野は「セキュリティ」分野と同時に学ぼう

多くのコンピュータサイエンスの専門書や情報技術関連の資格の参考書にいて、ネットワーク分野とセキュリティ分野は棲み分けがされています。
しかし、実際はこの2つの分野は密接に関わっており、分けて学習するのは本質的と言えません。
そこで、当サイトではこの2つを同時に学習します。

## ネットワークの学習の全体像

インターネット層は旅程表を作り、リンク層は切符を作る

## インターネット層で作った旅程表を元にトランスポート層が通信路を作る

## トランスポート層の通信路を元に実際にやりとりしたい内容を書く

## 学ぶ順番

### まずインターネット層とトランスポート層から

#### なぜ？

1. イメージがしやすいから。

1. ネットワークの本質だから。

1. インターネット層はノードの繋ぎ方を統一する。トランスポート層はそれらの情報のやり取り方法を統一する。

リンク層は、インターネット層で仮想的に扱えるようにするためにハード面を統一する。
アプリケーション層は「プログラミング」の領域で、サービスにおける通信の方法を統一する感じ。

### インターネット層

イーサネットに基づくリンク層(物理層/データリンク層)は単一のハブに繋がれたネットワーク(LAN)である。
ネットを跨ぐから、インターネット！インター(ネットワーク)。
The main difference between the intranet and the internet comes down to access. The internet is a global collection of computer networks. It’s an open network, accessible to anyone with a device and an internet connection. In contrast, the intranet is a closed, online network, only accessible to company employees.

### トランスポート層

インターネット層とトランスポート層の行き来を行う
ARP/RARP

/b/cs/network.png

- リンク層

- インターネット層

- トランスポート層

- アプリケーション層

通信形態

[OSI](https://opensource.org/licenses)

### OSPF e921e395a1104798aa3376daf1774f03

## OSPF

OSPF ① Helloパケットによるネイバー関係の確立

OSPFでは隣接ルータとHelloパケットを交換することでネイバー関係を確立します。このHelloパケットは

マルチキャスト（224.0.0.5）で送信しています。ネイバーを認識するとネイバーテーブルに格納されます。

ネイバー確立後、ネイバー関係を維持する（存在を確認する）ために定期的にHelloパケットを送信します。

ルーティングプロトコルの特徴は、先に解説したリンクステート型ルーティングプロトコルの通りですが　この解説にOSPFを当てはめて詳細に解説します。

- OSPFv2(一般的にOSPFといえばこちらを指します)
  IPv4対応

- OSPFv3
  IPv6対応

### Port Number

### How to check port number be810988b6d64b79ab47c5146b8e2f37

## How to check port number

- Command Line
  Windowsの場合、コマンドプロンプトで「netstat -a」と入力すると、現在の接続先やリッスン中のポート番号を確認できます。
  MacやLinuxの場合、ターミナルで「sudo lsof -i -P -n」と入力すると、現在の接続先やリッスン中のポート番号を確認できます。

- 現在使われているポート番号の確かめ方
  コマンドプロンプトまたはターミナルを開きます。
  netstat -an または netstat -anp などのコマンドを入力して、ポート番号を表示します。
  これにより、現在オープンされているすべてのポートが一覧表示されます。
  lsof -i :ポート番号 コマンドを入力して、特定のポートが使用されているプロセスを特定します。
  このコマンドは、Mac OS XおよびLinuxベースのシステムで使用できます。
  また、オンラインでポート番号を確認することもできます。
  たとえば、IANA（Internet Assigned Numbers Authority）が公開しているポート番号リストを確認することができます。

- [**https://www.portcheckers.com/**](https://www.portcheckers.com/)

- use the tools
  Windowsでは「TCPView」というツールがあり、Macでは「PortsMonitor」というツールがあります。

### What is port number 686587a235d541e684edd28cc5620a8d

## What is port number

インターネット上で通信する際に使用される識別子の一種

a port number is a 16-bit unsigned integer that identifies a specific process to which a message or data packet is sent

ポート番号とは、メッセージやデータパケットを送信する特定のプロセスを識別するための16ビットの符号なし整数です。

a communication endpoint used by software processes to receive and send data over the network

ネットワーク経由でデータを送受信するためにソフトウェアプロセスによって使用される通信エンドポイント

### Port Number d24295c14fab4f24b1afd26de8cc7d32

## Port Number

[https://www.iana.org/](https://www.iana.org/)

How to check port number

What is port number

ポート番号の分布

### port

### layout: ‘@layout/Layout.astro’

What’s “**PORT**”?
Ports in the context of operating systems primarily relate to **Device Management** and **Network Communication**, but they can influence other functionalities as well. Here’s how ports interact with each of the functionalities you mentioned:

1. **Process Management**:
  - While ports themselves don’t directly manage processes, they enable inter-process communication (IPC). For example, processes can communicate over network sockets using specific ports, allowing them to send and receive data.

1. **Memory Management**:
  - Ports are not directly related to memory management. However, when processes communicate over network ports, the OS needs to allocate memory for the data being sent and received.

1. **File System Management**:
  - Similar to memory management, ports don’t directly manage files. However, network services (like FTP or HTTP servers) use ports to transfer files over the network, interacting with the file system to read/write files.

1. **Device Management**:
  - Ports are crucial here, as they allow the OS to communicate with hardware devices. For example, when a printer is connected to a computer, the OS uses a specific port to send print jobs to the printer.

1. **User Interface**:
  - While ports don’t directly relate to user interfaces, applications that users interact with may use network ports to connect to services (like online games or web applications). The UI of these applications manages user input/output through these connections.

1. **Security and Access Control**:
  - Ports are vital for security. The OS must manage which applications can use which ports, often employing firewalls to control access to these ports. This helps prevent unauthorized access to networked services.

#### Summary:

Ports are primarily involved in device management and network communication, enabling applications and processes to interact with each other and hardware. They indirectly influence other OS functionalities by facilitating data transfer and resource access. If you have further questions or want to dive deeper into any specific aspect, let me know!

### QUIC(+UDP) e656b8b96418440797259d539908def4

## QUIC(+UDP)

**q**uick **U**DP **i**nternet **c**onnections

UDP(port_numberでapplication識別、checksumでデータ破損チェック)+QUICで1つのtransport protocolの役割果たす。

- verification, encryption
  TCPより堅牢。

- low-latency_connection management
  TCP上で暗号化したHTTPを使う場合、TCPのconnection_managementをTLSのhandshakeが別々に必要だった。QUICではこの2つを同時に行う。

- multiplexing
  TCPで扱うのは1conection, 1streamだが、QUICでは1conectionでmultiple_streamを行う。
  UDPのport_numberを有効に利用でき、NATの負担を減らす

- retransmission
  TCPよりもきめ細かくラウンドトリップ時間を計画し、高精度な再送処理を行う。

- retransmission_control, connection_level-flow_control
  TCPは一つconectionで1つのstreamを扱うので、packetの喪失が起こると通信が止まる。
  QUICでは、1つのconectionでmultiple_streamをcontrolする。

- migration of connection
  IP_adressが変わった時にconectionが維持される。

QUIC(+UDP)%20e656b8b96418440797259d539908def4/image-1696690652441.jpg2067602120683881687.jpg

### rarp

### layout: ‘@layout/Layout.astro’

## RARP(reverse_adress_resolution_protocol)

IP = RARP(MAC)
MAC_adressからIP_adressを知りたい時に使う。

- 普通のComputer
  Asign IP_adress with DHCP server or server_computerなら手動で入力

- Built-in computer
  Asign IP-adress_input_interaceがなかったりDHCPに対応していなかったりする。

RARP serverを用意。

### REST

## REST

### routing table

### layout: ‘@layout/Layout.astro’

Routing_protocol(IPとは違う)が作る。

そのためnode(router & host)がrouting_tableを保持し、参照する。

受信したpacketをどこへ転送すべきか判断するための経路情報

それぞれのhostやrouterが経路選択を行う時に利用する経路情報の一覧のこと。

routing_tableに含まれる情報や形式はvenderによって異なるが、一般的には以下のようなものが含まれる。

- 宛先network_adress

- subnet_mask(or prefix_length)

- next_hop(中継を依頼するrouter)

- IP_datagramを送出するinterface(NICなど)

- metric(距離または経路の重み(?))

routerは送信先IP_adressとrouting_tableの宛先networkとを比較して転送先のrouter(next_hop)を決定してpacket送信。この時、IP_headerの生存時間(TTL)を一つ減らす。

Adressのbit_patternを考え、hierarchical_structureでdeployすると、
内部で複数のsubnetがあっても外部的には代表する1つのnetwork_adressでroutingできる。
Adressのbit_patternを考え、hierarchical_structureでdeployすると、
内部で複数のsubnetがあっても外部的には代表する1つのnetwork_adressでroutingできる。

↑In the above-mentioned manner, each router only has to consult with the information of adjacent router.

To make routing table smaller is the major benefit.

- To alleviate the pressure on memory space & CPU power

- To increase transmission capacity of IP packets

### routing

### layout: ‘@layout/Layout.astro’

IPは、routing_tableある前提のprotocolです。
IP_addressは住所です。
手紙(IP_datagram)は運ぶために、
地図(routing_table)
運び方のルール(routing_protocol(not IP))

hop_by_hop_routing
1hop: datalink_layer以下の機能のみを使って(source_mac/destination_macのみで)frameが伝送される1区間。つまり、あるhost/routerのNICからrouterの中継を経ずに到達できる隣接したhost/routerのNICまでの区間のこと。repeater/bridgeで繋げられることはあれど、router/gatewayで繋げられることはない。

AD HŌCな通信

IP_addressのnetwork_bitを利用してrouting

- Static_routing
  管理者が事前に設定

- Dynamic_routing
  Router同士が動的に設定

- IP_addressとの関係
  - Default_routing(ラストリゾート / last resort) `0.0.0.0/0` or `“default”`
  `0.0.0.0/0`Computer内部ではこのアドレスで処理される。
  `“default”`IP_adressと勘違いされないようにこのように書くこともある。
  すべてのネットワークを表しています。デフォルトルートをルーティングテーブルに登録しているルータには、未知のネットワークはありません。ただ、非常に大雑把な形で登録しています。
  そして、他に使えるルート情報がないときに最後にデフォルトルートを使ってパケットをルーティングします。
  - Host_route `IP_adress/32`
  - Loopback_adress`127.0.0.1`
  “localhost”
  同じComputer内Program間の通信
  - Link_local_adress`169.254/16`
  Routerを超えない同一Link内の通信のため
  或いはDHCP(**d**ynamic **h**ost **c**onfiguration **p**rotocol)が割り当てられなかったりした時に。

IP_packet(IP_datagram)を適切なtargeted_nodeまで転送するために最適な経路を選択して転送すること。routingでは、経路選択や経路制御を行う。

IPの経路制御では

[Aggregation of Routing table](https://www.notion.so/Aggregation-of-Routing-table-8a38210fad5542b98550425b16d4dd8d)

[RIP](https://www.notion.so/RIP-a9fd1b11340b4e9885b5172865511b14)

[OSPF](https://www.notion.so/OSPF-7c333123b62e4f6598a4e15891c62e6f)

[BGP](https://www.notion.so/BGP-5617127f4b53483d9edf21b6b49ae5da)

[MPLS](https://www.notion.so/MPLS-960c0b0152504dc0bd035880f28e42e3)

[GARP(Gratuitous ARP)](https://www.notion.so/GARP-Gratuitous-ARP-0610cb81cb2747e58c1aff6ff67f6301)

[Proxy ARP](https://www.notion.so/Proxy-ARP-7eef476f35534306bd6389b2beb90790)

### SCTP 61c64e096fe6475bb4df6fb1865d5ddc

## SCTP

stream control transmission protocol

TCPと同様にdataの到達性に関する信頼性を提供する。

- message-unit communication

- multihoming available

- multiple-stream

- TTL of message difinable

### SOAP

## SOAP

### transport

### layout: ‘@layout/Layout.astro’

## なぜトランスポート層が必要なのか?(インターネット層だけではだめな理由)

### 1. コンピュータで扱う通信の内容には様々なアプリケーションで使う情報が混ざっていて、アプリケーションで使う情報が分からないから。

### 2. パケットが経路上で破棄されるかもしれないから。

## インターネット層の欠点を補う方法

### 1. アプリケーションを区別する「ポート番号」

### 2.

以上のそれぞれの問題を
プッシュ通信ってこと?IP使ってデバイスに送信する時はプッシュ通信的な感じだよね。
アプリケーションとは?
「アプリケーション」と聞くと、LINEやGoogle Chrome, Microsoft Excelなどを思い浮かべると思います。しかし、コンピュータサイエンス、特にネットワーク分野においては「ソフトウェアに必要な通信処理の集合」と思ってください。

**SCTP/DCCP**

### UDP Lite 73680e1654f94eef91c35dfc53bd270a

## UDP-Lite

### von neuman 2

### layout: ‘@layout/Layout.astro’

## von Neumann architecture

前から一つずつ取り出して命令を実行していく。

### プログラム内蔵方式

CPUとやりとりを行うのは主記憶装置だけ。

プログラムは補助記憶装置に入れておく、という方式。

### 逐次制御方式

Quantum computer

### von neuman

### layout: ‘@layout/Layout.astro’

## von Neumann architecture

前から一つずつ取り出して命令を実行していく。

### プログラム内蔵方式

CPUとやりとりを行うのは主記憶装置だけ。

プログラムは補助記憶装置に入れておく、という方式。

### 逐次制御方式

Quantum computer

### websocket 2435483995d34e0f9f40529f7c4497c2

## websocket

一旦接続を確立した後はクライアント側からもサーバ側からも能動的にメッセージを送信することができる。

通信に使用するTCP_portや[**プロトコル**](https://e-words.jp/w/%E3%83%97%E3%83%AD%E3%83%88%E3%82%B3%E3%83%AB.html)（通信規約）、メッセージの形式などはHTTPの仕様を踏襲し、HTTPで確立した[**コネクション**](https://e-words.jp/w/%E3%82%B3%E3%83%8D%E3%82%AF%E3%82%B7%E3%83%A7%E3%83%B3.html)をWebSocketに切り替え（[**アップグレード**](https://e-words.jp/w/%E3%82%A2%E3%83%83%E3%83%97%E3%82%B0%E3%83%AC%E3%83%BC%E3%83%89.html)）ることでWebSocket用の通信路を確保する。

- URI scheme
  [URIスキームとは - IT用語辞典](https://e-words.jp/w/URI%E3%82%B9%E3%82%AD%E3%83%BC%E3%83%A0.html)
  「http:」「[https:」に代わる](https://xn--26j9jmdpa3399a/)[**URIスキーム**](https://e-words.jp/w/URI%E3%82%B9%E3%82%AD%E3%83%BC%E3%83%A0.html)として「`[ws:」および「wss](ws://xn--wss-d03be08arjwf/)`:」が用意されており、「`[ws://](ws://)`[**IPアドレス**](https://e-words.jp/w/IP%E3%82%A2%E3%83%89%E3%83%AC%E3%82%B9.html)や[**ドメイン名**](https://e-words.jp/w/%E3%83%89%E3%83%A1%E3%82%A4%E3%83%B3.html#Section_%E3%83%89%E3%83%A1%E3%82%A4%E3%83%B3%E5%90%8D):[**ポート**](https://e-words.jp/w/%E3%83%9D%E3%83%BC%E3%83%88.html)/[**API**](https://e-words.jp/w/API.html)の[**パス**](https://e-words.jp/w/%E3%83%91%E3%82%B9.html)」という記法で接続先を指定する。

- Ajax（[**XMLHttpRequest**](https://e-words.jp/w/XMLHttpRequest.html)）
  これまでの[**Webページ**](https://e-words.jp/w/Web%E3%83%9A%E3%83%BC%E3%82%B8.html)の受信完了後に任意のタイミングで通信する方式

- Comet（[**ロングポーリング**](https://e-words.jp/w/%E3%83%AD%E3%83%B3%E3%82%B0%E3%83%9D%E3%83%BC%E3%83%AA%E3%83%B3%E3%82%B0.html)）
  サーバ側からの擬似的なプッシュ通信を行う方式

↑双方向かつ[**リアルタイム**](https://e-words.jp/w/%E3%83%AA%E3%82%A2%E3%83%AB%E3%82%BF%E3%82%A4%E3%83%A0%E5%87%A6%E7%90%86.html)なシステムの構築にはいずれも不十分。

独自のプロトコルやネイティブクライアントでしか実現が難しかった効率的な双方向通信環境を[**Webアプリケーション**](https://e-words.jp/w/Web%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3.html)上でシンプルに実装することができるようになる。

- プロトコル仕様
  2011年に[**IETF**](https://e-words.jp/w/IETF.html)によってRFC 6455として標準化。

- API仕様
  2012年に[**W3C**](https://e-words.jp/w/W3C.html)によって「The WebSocket API」として標準化。
  API仕様は[**WHATWG**](https://e-words.jp/w/WHATWG.html)による「HTML Standard」の一部に移行したあと、
  2021年に改めて「WebSockets Standard」として発行された。
  現在は主要なWebブラウザ製品の大半が標準でWebSocket仕様に対応している。

The code of WebSocket is written in the form of JavaScript.

Code of WebSocket

### WWW d4e7c14a2f8d46d8926390c631249055

## WWW

stands for World Wide Web, which is a system of interconnected hypertext documents that are accessed through the internet. The World Wide Web was created in 1989 by British computer scientist Sir Tim Berners-Lee while working at CERN, the European Organization for Nuclear Research.
The World Wide Web has transformed the way we access and share information. It allows people to easily access and share information and media from all over the world. Through the World Wide Web, people can communicate, learn, collaborate, and conduct business in ways that were once impossible.
The World Wide Web is made up of millions of websites, which are hosted on servers all around the world. Websites can contain text, images, audio, video, and other types of content. Users can access websites using a web browser, which is a software application that retrieves and displays web pages.
Overall, the World Wide Web has had a profound impact on society, revolutionizing the way we interact with each other and the world around us.

## routing

### layout: ‘@layout/Layout.astro’

IPは、routing_tableある前提のprotocolです。
IP_addressは住所です。
手紙(IP_datagram)は運ぶために、
地図(routing_table)
運び方のルール(routing_protocol(not IP))

hop_by_hop_routing
1hop: datalink_layer以下の機能のみを使って(source_mac/destination_macのみで)frameが伝送される1区間。つまり、あるhost/routerのNICからrouterの中継を経ずに到達できる隣接したhost/routerのNICまでの区間のこと。repeater/bridgeで繋げられることはあれど、router/gatewayで繋げられることはない。

AD HŌCな通信

IP_addressのnetwork_bitを利用してrouting

- Static_routing
  管理者が事前に設定

- Dynamic_routing
  Router同士が動的に設定

- IP_addressとの関係
  - Default_routing(ラストリゾート / last resort) `0.0.0.0/0` or `“default”`
  `0.0.0.0/0`Computer内部ではこのアドレスで処理される。
  `“default”`IP_adressと勘違いされないようにこのように書くこともある。
  すべてのネットワークを表しています。デフォルトルートをルーティングテーブルに登録しているルータには、未知のネットワークはありません。ただ、非常に大雑把な形で登録しています。
  そして、他に使えるルート情報がないときに最後にデフォルトルートを使ってパケットをルーティングします。
  - Host_route `IP_adress/32`
  - Loopback_adress`127.0.0.1`
  “localhost”
  同じComputer内Program間の通信
  - Link_local_adress`169.254/16`
  Routerを超えない同一Link内の通信のため
  或いはDHCP(**d**ynamic **h**ost **c**onfiguration **p**rotocol)が割り当てられなかったりした時に。

IP_packet(IP_datagram)を適切なtargeted_nodeまで転送するために最適な経路を選択して転送すること。routingでは、経路選択や経路制御を行う。

IPの経路制御では

[Aggregation of Routing table](https://www.notion.so/Aggregation-of-Routing-table-8a38210fad5542b98550425b16d4dd8d)

[RIP](https://www.notion.so/RIP-a9fd1b11340b4e9885b5172865511b14)

[OSPF](https://www.notion.so/OSPF-7c333123b62e4f6598a4e15891c62e6f)

[BGP](https://www.notion.so/BGP-5617127f4b53483d9edf21b6b49ae5da)

[MPLS](https://www.notion.so/MPLS-960c0b0152504dc0bd035880f28e42e3)

[GARP(Gratuitous ARP)](https://www.notion.so/GARP-Gratuitous-ARP-0610cb81cb2747e58c1aff6ff67f6301)

[Proxy ARP](https://www.notion.so/Proxy-ARP-7eef476f35534306bd6389b2beb90790)

## routing table

### layout: ‘@layout/Layout.astro’

Routing_protocol(IPとは違う)が作る。

そのためnode(router & host)がrouting_tableを保持し、参照する。

受信したpacketをどこへ転送すべきか判断するための経路情報

それぞれのhostやrouterが経路選択を行う時に利用する経路情報の一覧のこと。

routing_tableに含まれる情報や形式はvenderによって異なるが、一般的には以下のようなものが含まれる。

- 宛先network_adress

- subnet_mask(or prefix_length)

- next_hop(中継を依頼するrouter)

- IP_datagramを送出するinterface(NICなど)

- metric(距離または経路の重み(?))

routerは送信先IP_adressとrouting_tableの宛先networkとを比較して転送先のrouter(next_hop)を決定してpacket送信。この時、IP_headerの生存時間(TTL)を一つ減らす。

Adressのbit_patternを考え、hierarchical_structureでdeployすると、
内部で複数のsubnetがあっても外部的には代表する1つのnetwork_adressでroutingできる。
Adressのbit_patternを考え、hierarchical_structureでdeployすると、
内部で複数のsubnetがあっても外部的には代表する1つのnetwork_adressでroutingできる。

↑In the above-mentioned manner, each router only has to consult with the information of adjacent router.

To make routing table smaller is the major benefit.

- To alleviate the pressure on memory space & CPU power

- To increase transmission capacity of IP packets

## E-mail

SMTP
[メール設定で最初につまずく『SMTP』『POP』『IMAP』 その意味＆設定方法は？](https://time-space.kddi.com/ict-keywords/kaisetsu/20170824/2081.html)

## HTTP (Hyper Text Transfer Protocol) 60e7f2630b654450b0954396ea0efc73

## HTTP (Hyper Text Transfer Protocol)

HTTP%20(Hyper%20Text%20Transfer%20Protocol)%2060e7f2630b654450b0954396ea0efc73/Untitled.png

Web上でデータをやりとりするためのプロトコルです。HTTPは、クライアントとサーバーの間で情報を送信するために使用されます。
HTTPは、クライアントとサーバーのやりとりがリクエストとレスポンスの形で行われます。クライアントは、HTTPリクエストを送信し、サーバーはそれに対するHTTPレスポンスを返します。

- request
  HTTPリクエストは、一般的に、HTTPメソッド（GET、POST、PUT、DELETEなど）と、要求するリソース（URI）などの情報を含みます。

- response
  HTTPレスポンスは、一般的に、ステータスコード（200 OK、404 Not Foundなど）と、要求されたリソースのコンテンツを含みます。

other versions of http

最近のバージョンのHTTPであるHTTP/2やHTTP/3では、性能やセキュリティに改良が加えられています。また、HTTPSというHTTPのセキュリティ拡張版が普及し、Web通信におけるデータの暗号化やセキュリティの向上に貢献しています。

- http/2

- http/3

- HTTPS

#### SPA

HTTP%20(Hyper%20Text%20Transfer%20Protocol)%2060e7f2630b654450b0954396ea0efc73/Untitled%201.png

#### Server-less

HTTP%20(Hyper%20Text%20Transfer%20Protocol)%2060e7f2630b654450b0954396ea0efc73/Untitled%202.png

#### JAMstack

HTTP%20(Hyper%20Text%20Transfer%20Protocol)%2060e7f2630b654450b0954396ea0efc73/Untitled%203.png

## HTTP efd18d23837b4861ad6cfbcb58bb8040

## HTTP

## Parse the url

## IP_adress in Cache? or DNS(Domain Name System)

https: 443

http: 80

## Request with IP_adress, asigning port_number

- synchronous_communication & asynchronous_communication
  - synchronous_communication
  **応答が来るまで、ぼーっと待つ**
  リクエストに対し、レスポンスの処理が完了するまで、「ユーザーは新たな操作を行うことができません」。処理の完了を待つ必要がある分、「通信に時間がかかりやすい」という特徴があります。より簡単に言えば、キャッチボールのように通信が行われるのが同期通信なのです。
  - asynchronous_communication
  **気にしないで、処理を進める**
  サーバ側がレスポンスの処理を行っている最中でもユーザーは新たな操作ができるので、スムーズな形でインターネット通信を行うことができます。わかりやすく言えば「さまざまな処理を並列に行える通信方法」という認識でも良いでしょう。

## HTML is responsed

#### Load HTML/CSS

#### Script JS

React, View

#### Web_Rendering

[**Webブラウザ**](https://e-words.jp/w/Web%E3%83%96%E3%83%A9%E3%82%A6%E3%82%B6.html)が[**HTML**](https://e-words.jp/w/HTML.html)や[**CSS**](https://e-words.jp/w/CSS.html)によるページ内容の記述、[**スクリプト**](https://e-words.jp/w/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%97%E3%83%88.html)による動作の記述、画像ファイルやフォントファイルなどの外部データを組み合わせ、一枚の[**Webページ**](https://e-words.jp/w/Web%E3%83%9A%E3%83%BC%E3%82%B8.html)を画面上の表示領域（[**ウィンドウ**](https://e-words.jp/w/%E3%82%A6%E3%82%A3%E3%83%B3%E3%83%89%E3%82%A6.html)）内に描画することを「[**Web**](https://e-words.jp/w/Web.html)レンダリング」という。

[**動的**](https://e-words.jp/w/%E5%8B%95%E7%9A%84.html)にWebページを生成する[**Webアプリケーション**](https://e-words.jp/w/Web%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3.html)の分野では、[**サーバ**](https://e-words.jp/w/%E3%82%B5%E3%83%BC%E3%83%90.html)側の元になるデータからWebブラウザに表示させるHTMLや[**スタイルシート**](https://e-words.jp/w/%E3%82%B9%E3%82%BF%E3%82%A4%E3%83%AB%E3%82%B7%E3%83%BC%E3%83%88.html)、スクリプトなどの記述を生成することを指してレンダリングと呼ぶ場合があり、紛らわしい。

その場合、サーバ側で元データからWebページを生成してWebブラウザに渡す（つまり、通常の[**静的**](https://e-words.jp/w/%E9%9D%99%E7%9A%84.html)なWebページと同じ流れとなる）方式を「サーバサイドレンダリング」（SSR：Server-Side Rendering）、[**ブラウザ**](https://e-words.jp/w/%E3%83%96%E3%83%A9%E3%82%A6%E3%82%B6.html)に元データを渡して[**クライアント**](https://e-words.jp/w/%E3%82%AF%E3%83%A9%E3%82%A4%E3%82%A2%E3%83%B3%E3%83%88.html)側スクリプトの処理でWebページ（を構成するHTML記述など）を生成する方式を「クライアントサイドレンダリング」（Client-Side Rendering）という。

The code of WebSocket is written in the form of JavaScript.

Code of WebSocket

### WWW d4e7c14a2f8d46d8926390c631249055

## WWW

stands for World Wide Web, which is a system of interconnected hypertext documents that are accessed through the internet. The World Wide Web was created in 1989 by British computer scientist Sir Tim Berners-Lee while working at CERN, the European Organization for Nuclear Research.
The World Wide Web has transformed the way we access and share information. It allows people to easily access and share information and media from all over the world. Through the World Wide Web, people can communicate, learn, collaborate, and conduct business in ways that were once impossible.
The World Wide Web is made up of millions of websites, which are hosted on servers all around the world. Websites can contain text, images, audio, video, and other types of content. Users can access websites using a web browser, which is a software application that retrieves and displays web pages.
Overall, the World Wide Web has had a profound impact on society, revolutionizing the way we interact with each other and the world around us.

## application_layer

めっちゃきれい。この階層は全てのプロトコルが並列。
その理由は、TCP/IPレイヤーで抽象化してくれているから。

サーバ側から能動的に情報を送信する通信方式をプッシュ型という。
一方、クライアントからの要求に基づいてサーバが応答する方式はプル型という。

アプリケーションソフトが個別の具体的な目的のために利用するプロトコル群
アプリケーション間で交換するメッセージのデータ形式や、相手方への処理の依頼や応答の返送などの手順を定める。

#### URI scheme

インターネット上の資源の所在を表すURI/URLの先頭部分。
資源に到達するための手段を表したもの。
これに続けてコロン記号を挟んで資源の位置を続けて記述する。
資源の位置の表記法はスキームの種類ごとに個別に定められている。

URIおよびURLはネット上に存在する様々な対象（データ、サービス、機器など）の識別名や所在を書き表すための統一された書式。

`http:` : 資源の種類やアクセス方法などを表しており、HTTPでWeb上の資源にアクセスするためにある
`https:` : SSL/TLSで暗号化されたWebアクセス
`ftp:` : FTPでファイルを送受信する
`file:` : コンピュータ内のファイルシステムにアクセスする
`mailto:` : 電子メールの送信先を指定する

電子メール送信のためのSMTP（Simple Mail Transfer Protocol）
メール受信のためのpop（post office protocol）
IMAP（Internet Mail Access Protocol）

時刻同期を行うNTP（Network Time Protocol）

ネットワーク管理のためのSNMP（Simple Network Management Protocol）

上位の[**アプリケーション層**](https://e-words.jp/w/%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E5%B1%A4.html)（第7層/レイヤ7）からデータを受け取り、適切な形式のデータに変換して下位の[**セッション層**](https://e-words.jp/w/%E3%82%BB%E3%83%83%E3%82%B7%E3%83%A7%E3%83%B3%E5%B1%A4.html)（第5層/L5）へ渡す。また、セッション層から受け取ったデータを解釈し、適切な形式でアプリケーション層へ渡す。通信に用いられるデータの[**暗号化**](https://e-words.jp/w/%E6%9A%97%E5%8F%B7%E5%8C%96.html)や[**圧縮**](https://e-words.jp/w/%E3%83%87%E3%83%BC%E3%82%BF%E5%9C%A7%E7%B8%AE.html#Section_%E5%8F%AF%E9%80%86%E5%9C%A7%E7%B8%AE%E3%81%A8%E9%9D%9E%E5%8F%AF%E9%80%86%E5%9C%A7%E7%B8%AE)、[**ファイル形式**](https://e-words.jp/w/%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E5%BD%A2%E5%BC%8F.html)やデータ形式、[**文字コード**](https://e-words.jp/w/%E6%96%87%E5%AD%97%E3%82%B3%E3%83%BC%E3%83%89.html)の定義や形式間の変換などの役割を果たす。データ形式の規定や変換方法などを定義している

[**SSL**](https://e-words.jp/w/SSL.html)/[**TLS**](https://e-words.jp/w/TLS.html)のように[**トランスポート層**](https://e-words.jp/w/%E3%83%88%E3%83%A9%E3%83%B3%E3%82%B9%E3%83%9D%E3%83%BC%E3%83%88%E5%B1%A4.html)や[**ネットワーク層**](https://e-words.jp/w/%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%B1%A4.html)のプロトコルがアプリケーション層に対して透過的に暗号化や圧縮などの機能を提供する場合もある。

- session and connection
  session: link between applications
  connection: link between nodes.

[**認証**](https://e-words.jp/w/%E8%AA%8D%E8%A8%BC.html)や[**ログイン**](https://e-words.jp/w/%E3%83%AD%E3%82%B0%E3%82%A4%E3%83%B3.html)などセッションの開始・確立、[**ログアウト**](https://e-words.jp/w/%E3%83%AD%E3%82%B0%E3%82%A2%E3%82%A6%E3%83%88.html)などの終了、また、中断されたセッションの再確立などの手続きやデータ形式を定めている。

## arp

### layout: ‘@layout/Layout.astro’

MAC=ARP(IP)

## ARP(address_resolution_protocol)

TCP/IPネットワークでイーサネットフレームを送信するには、あて先のMACアドレスを指定する必要がある。ARPは、MACアドレスをあて先のIPアドレスから求めるためのプロトコル。

あて先MACアドレスが分からない場合、送信元はIPアドレスのMACアドレスを問い合わせるARPリクエストをブロードキャストで送信する。このリクエストに対して、指定されたIPアドレスを持っていないマシンは応答しないが、持っているマシンはMACアドレスを通知するARPリプライを返す。これにより、送信元はMACアドレスを入手でき、イーサネットフレームを作成できるようになる。

取得したMACアドレスは、IPアドレスとひも付けされてARPテーブルに保存される。以降のデータ通信は、ARPテーブルを参照して送信される。ただし、MACアドレスに割り振られたIPアドレスは変更されることがある。そこで、ARPテーブルでは保存する期間をARPキャッシュとして指定し、一定時間が経つとクリアして再度ARPリクエストを求める。ARPキャッシュのクリア時間はOSなどによって異なる。
　なお、ARPキャッシュの内容を表示するには、「arp -a」または「arp -e」のコマンドを、ARPキャッシュを強制的にクリアする場合は「arping -U IPアドレス」をWindowsのコマンドプロンプトなどで実行する。

IPv4ではARP

IPv6ではICMP.

Not only IP_adressMAC_adress is also necessay.

Destination_hostが同じdatalinkにないときはnext hopのrouterのmac_adressを調べることができる。

### System of ARP

How can MAC_adress be obtained?

**ARP_request**

1. Broadcast(to all hosts in that datalink) request_packet(知りたいhostのIP_adress) to destination

1. If

→自分のMAC_adressを埋め込んでresponse_packet送信
  1. 送られたIP_adressと一致する
  1. 送られたIP_adressと一致しない
→無視？

1. request_packet送った側もresponce_packet送った側も、お互いのMAC_adressはcacheする(毎回ARP通信しないで良くなる)。しばらくしてcacheを捨てる(MAC_adressが変わっても通信障害起こさないようになる)。

**ARP_responce**

## rarp

### layout: ‘@layout/Layout.astro’

## RARP(reverse_adress_resolution_protocol)

IP = RARP(MAC)
MAC_adressからIP_adressを知りたい時に使う。

- 普通のComputer
  Asign IP_adress with DHCP server or server_computerなら手動で入力

- Built-in computer
  Asign IP-adress_input_interaceがなかったりDHCPに対応していなかったりする。

RARP serverを用意。

## 通信はマジで面白い

細かな技術が継ぎ接ぎされて、より良い方へ、より良い方へ、と人間の通信をサポートして、人間の生産性の向上に凄まじく貢献している。

## 「ネットワーク」分野は「セキュリティ」分野と同時に学ぼう

多くのコンピュータサイエンスの専門書や情報技術関連の資格の参考書にいて、ネットワーク分野とセキュリティ分野は棲み分けがされています。
しかし、実際はこの2つの分野は密接に関わっており、分けて学習するのは本質的と言えません。
そこで、当サイトではこの2つを同時に学習します。

## ネットワークの学習の全体像

インターネット層は旅程表を作り、リンク層は切符を作る

## インターネット層で作った旅程表を元にトランスポート層が通信路を作る

## トランスポート層の通信路を元に実際にやりとりしたい内容を書く

## 学ぶ順番

### まずインターネット層とトランスポート層から

#### なぜ？

1. イメージがしやすいから。

1. ネットワークの本質だから。

1. インターネット層はノードの繋ぎ方を統一する。トランスポート層はそれらの情報のやり取り方法を統一する。

リンク層は、インターネット層で仮想的に扱えるようにするためにハード面を統一する。
アプリケーション層は「プログラミング」の領域で、サービスにおける通信の方法を統一する感じ。

### インターネット層

イーサネットに基づくリンク層(物理層/データリンク層)は単一のハブに繋がれたネットワーク(LAN)である。
ネットを跨ぐから、インターネット！インター(ネットワーク)。
The main difference between the intranet and the internet comes down to access. The internet is a global collection of computer networks. It’s an open network, accessible to anyone with a device and an internet connection. In contrast, the intranet is a closed, online network, only accessible to company employees.

### トランスポート層

インターネット層とトランスポート層の行き来を行う
ARP/RARP

/b/cs/network.png

- リンク層

- インターネット層

- トランスポート層

- アプリケーション層

通信形態

[OSI](https://opensource.org/licenses)

### OSPF e921e395a1104798aa3376daf1774f03

## OSPF

OSPF ① Helloパケットによるネイバー関係の確立

OSPFでは隣接ルータとHelloパケットを交換することでネイバー関係を確立します。このHelloパケットは

マルチキャスト（224.0.0.5）で送信しています。ネイバーを認識するとネイバーテーブルに格納されます。

ネイバー確立後、ネイバー関係を維持する（存在を確認する）ために定期的にHelloパケットを送信します。

ルーティングプロトコルの特徴は、先に解説したリンクステート型ルーティングプロトコルの通りですが　この解説にOSPFを当てはめて詳細に解説します。

- OSPFv2(一般的にOSPFといえばこちらを指します)
  IPv4対応

- OSPFv3
  IPv6対応

### Port Number

### How to check port number be810988b6d64b79ab47c5146b8e2f37

## How to check port number

- Command Line
  Windowsの場合、コマンドプロンプトで「netstat -a」と入力すると、現在の接続先やリッスン中のポート番号を確認できます。
  MacやLinuxの場合、ターミナルで「sudo lsof -i -P -n」と入力すると、現在の接続先やリッスン中のポート番号を確認できます。

- 現在使われているポート番号の確かめ方
  コマンドプロンプトまたはターミナルを開きます。
  netstat -an または netstat -anp などのコマンドを入力して、ポート番号を表示します。
  これにより、現在オープンされているすべてのポートが一覧表示されます。
  lsof -i :ポート番号 コマンドを入力して、特定のポートが使用されているプロセスを特定します。
  このコマンドは、Mac OS XおよびLinuxベースのシステムで使用できます。
  また、オンラインでポート番号を確認することもできます。
  たとえば、IANA（Internet Assigned Numbers Authority）が公開しているポート番号リストを確認することができます。

- [**https://www.portcheckers.com/**](https://www.portcheckers.com/)

- use the tools
  Windowsでは「TCPView」というツールがあり、Macでは「PortsMonitor」というツールがあります。

### What is port number 686587a235d541e684edd28cc5620a8d

## What is port number

インターネット上で通信する際に使用される識別子の一種

a port number is a 16-bit unsigned integer that identifies a specific process to which a message or data packet is sent

ポート番号とは、メッセージやデータパケットを送信する特定のプロセスを識別するための16ビットの符号なし整数です。

a communication endpoint used by software processes to receive and send data over the network

ネットワーク経由でデータを送受信するためにソフトウェアプロセスによって使用される通信エンドポイント

### Port Number d24295c14fab4f24b1afd26de8cc7d32

## Port Number

[https://www.iana.org/](https://www.iana.org/)

How to check port number

What is port number

ポート番号の分布

### port

### 

What’s “**PORT**”?
Ports in the context of operating systems primarily relate to **Device Management** and **Network Communication**, but they can influence other functionalities as well. Here’s how ports interact with each of the functionalities you mentioned:

1. **Process Management**:
  - While ports themselves don’t directly manage processes, they enable inter-process communication (IPC). For example, processes can communicate over network sockets using specific ports, allowing them to send and receive data.

1. **Memory Management**:
  - Ports are not directly related to memory management. However, when processes communicate over network ports, the OS needs to allocate memory for the data being sent and received.

1. **File System Management**:
  - Similar to memory management, ports don’t directly manage files. However, network services (like FTP or HTTP servers) use ports to transfer files over the network, interacting with the file system to read/write files.

1. **Device Management**:
  - Ports are crucial here, as they allow the OS to communicate with hardware devices. For example, when a printer is connected to a computer, the OS uses a specific port to send print jobs to the printer.

1. **User Interface**:
  - While ports don’t directly relate to user interfaces, applications that users interact with may use network ports to connect to services (like online games or web applications). The UI of these applications manages user input/output through these connections.

1. **Security and Access Control**:
  - Ports are vital for security. The OS must manage which applications can use which ports, often employing firewalls to control access to these ports. This helps prevent unauthorized access to networked services.

#### Summary:

Ports are primarily involved in device management and network communication, enabling applications and processes to interact with each other and hardware. They indirectly influence other OS functionalities by facilitating data transfer and resource access. If you have further questions or want to dive deeper into any specific aspect, let me know!

### QUIC(+UDP) e656b8b96418440797259d539908def4

## QUIC(+UDP)

**q**uick **U**DP **i**nternet **c**onnections

UDP(port_numberでapplication識別、checksumでデータ破損チェック)+QUICで1つのtransport protocolの役割果たす。

- verification, encryption
  TCPより堅牢。

- low-latency_connection management
  TCP上で暗号化したHTTPを使う場合、TCPのconnection_managementをTLSのhandshakeが別々に必要だった。QUICではこの2つを同時に行う。

- multiplexing
  TCPで扱うのは1conection, 1streamだが、QUICでは1conectionでmultiple_streamを行う。
  UDPのport_numberを有効に利用でき、NATの負担を減らす

- retransmission
  TCPよりもきめ細かくラウンドトリップ時間を計画し、高精度な再送処理を行う。

- retransmission_control, connection_level-flow_control
  TCPは一つconectionで1つのstreamを扱うので、packetの喪失が起こると通信が止まる。
  QUICでは、1つのconectionでmultiple_streamをcontrolする。

- migration of connection
  IP_adressが変わった時にconectionが維持される。

QUIC(+UDP)%20e656b8b96418440797259d539908def4/image-1696690652441.jpg2067602120683881687.jpg

### rarp

### 

## RARP(reverse_adress_resolution_protocol)

IP = RARP(MAC)
MAC_adressからIP_adressを知りたい時に使う。

- 普通のComputer
  Asign IP_adress with DHCP server or server_computerなら手動で入力

- Built-in computer
  Asign IP-adress_input_interaceがなかったりDHCPに対応していなかったりする。

RARP serverを用意。

### routing table

### 

Routing_protocol(IPとは違う)が作る。

そのためnode(router & host)がrouting_tableを保持し、参照する。

受信したpacketをどこへ転送すべきか判断するための経路情報

それぞれのhostやrouterが経路選択を行う時に利用する経路情報の一覧のこと。

routing_tableに含まれる情報や形式はvenderによって異なるが、一般的には以下のようなものが含まれる。

- 宛先network_adress

- subnet_mask(or prefix_length)

- next_hop(中継を依頼するrouter)

- IP_datagramを送出するinterface(NICなど)

- metric(距離または経路の重み(?))

routerは送信先IP_adressとrouting_tableの宛先networkとを比較して転送先のrouter(next_hop)を決定してpacket送信。この時、IP_headerの生存時間(TTL)を一つ減らす。

Adressのbit_patternを考え、hierarchical_structureでdeployすると、
内部で複数のsubnetがあっても外部的には代表する1つのnetwork_adressでroutingできる。
Adressのbit_patternを考え、hierarchical_structureでdeployすると、
内部で複数のsubnetがあっても外部的には代表する1つのnetwork_adressでroutingできる。

↑In the above-mentioned manner, each router only has to consult with the information of adjacent router.

To make routing table smaller is the major benefit.

- To alleviate the pressure on memory space & CPU power

- To increase transmission capacity of IP packets

### routing

### 

IPは、routing_tableある前提のprotocolです。
IP_addressは住所です。
手紙(IP_datagram)は運ぶために、
地図(routing_table)
運び方のルール(routing_protocol(not IP))

hop_by_hop_routing
1hop: datalink_layer以下の機能のみを使って(source_mac/destination_macのみで)frameが伝送される1区間。つまり、あるhost/routerのNICからrouterの中継を経ずに到達できる隣接したhost/routerのNICまでの区間のこと。repeater/bridgeで繋げられることはあれど、router/gatewayで繋げられることはない。

AD HŌCな通信

IP_addressのnetwork_bitを利用してrouting

- Static_routing
  管理者が事前に設定

- Dynamic_routing
  Router同士が動的に設定

- IP_addressとの関係
  - Default_routing(ラストリゾート / last resort) `0.0.0.0/0` or `“default”`
  `0.0.0.0/0`Computer内部ではこのアドレスで処理される。
  `“default”`IP_adressと勘違いされないようにこのように書くこともある。
  すべてのネットワークを表しています。デフォルトルートをルーティングテーブルに登録しているルータには、未知のネットワークはありません。ただ、非常に大雑把な形で登録しています。
  そして、他に使えるルート情報がないときに最後にデフォルトルートを使ってパケットをルーティングします。
  - Host_route `IP_adress/32`
  - Loopback_adress`127.0.0.1`
  “localhost”
  同じComputer内Program間の通信
  - Link_local_adress`169.254/16`
  Routerを超えない同一Link内の通信のため
  或いはDHCP(**d**ynamic **h**ost **c**onfiguration **p**rotocol)が割り当てられなかったりした時に。

IP_packet(IP_datagram)を適切なtargeted_nodeまで転送するために最適な経路を選択して転送すること。routingでは、経路選択や経路制御を行う。

IPの経路制御では

[Aggregation of Routing table](https://www.notion.so/Aggregation-of-Routing-table-8a38210fad5542b98550425b16d4dd8d)

[RIP](https://www.notion.so/RIP-a9fd1b11340b4e9885b5172865511b14)

[OSPF](https://www.notion.so/OSPF-7c333123b62e4f6598a4e15891c62e6f)

[BGP](https://www.notion.so/BGP-5617127f4b53483d9edf21b6b49ae5da)

[MPLS](https://www.notion.so/MPLS-960c0b0152504dc0bd035880f28e42e3)

[GARP(Gratuitous ARP)](https://www.notion.so/GARP-Gratuitous-ARP-0610cb81cb2747e58c1aff6ff67f6301)

[Proxy ARP](https://www.notion.so/Proxy-ARP-7eef476f35534306bd6389b2beb90790)

## SCTP

stream control transmission protocol

TCPと同様にdataの到達性に関する信頼性を提供する。

- message-unit communication

- multihoming available

- multiple-stream

- TTL of message difinable

### transport

### 

## なぜトランスポート層が必要なのか?(インターネット層だけではだめな理由)

### 1. コンピュータで扱う通信の内容には様々なアプリケーションで使う情報が混ざっていて、アプリケーションで使う情報が分からないから。

### 2. パケットが経路上で破棄されるかもしれないから。

## インターネット層の欠点を補う方法

### 1. アプリケーションを区別する「ポート番号」

### 2.

以上のそれぞれの問題を
プッシュ通信ってこと?IP使ってデバイスに送信する時はプッシュ通信的な感じだよね。
アプリケーションとは?
「アプリケーション」と聞くと、LINEやGoogle Chrome, Microsoft Excelなどを思い浮かべると思います。しかし、コンピュータサイエンス、特にネットワーク分野においては「ソフトウェアに必要な通信処理の集合」と思ってください。

**SCTP/DCCP**

### UDP Lite 73680e1654f94eef91c35dfc53bd270a

## UDP-Lite

## サービス疎通確認とファイアウォールの基礎

### リダイレクトの確認

```bash
curl -iL <url>
```

- 「リダイレクト」とは？

### サービスの起動確認

```bash
systemctl start <service>
systemctl enable <service>
```

```bash
curl http://192.168.x.x
```

### 待受ポートの確認

```bash
ss -tlnp
netstat -tlnp
```

### inbound / outbound traffic

```
outbound traffic
  My machine ────────→ other machine

inbound traffic
  My machine ←──────── other machine
```

### パケットフィルタリング（カーネル空間）

```
iptables (old)
nftables (new)   } netfilter (kernel)
```

- `iptables` と `nftables` はどちらも `netfilter` フレームワークを操作するためのユーザー空間ツール

- `nftables` が `iptables` の後継

### application-layer(silver-lake/tech/net/app/`[application-layer.md](http://application-layer.md/)` から移行)
## application_layer
めっちゃきれい。この階層は全てのプロトコルが並列。
その理由は、TCP/IPレイヤーで抽象化してくれているから。
サーバ側から能動的に情報を送信する通信方式をプッシュ型という。
一方、クライアントからの要求に基づいてサーバが応答する方式はプル型という。
アプリケーションソフトが個別の具体的な目的のために利用するプロトコル群
アプリケーション間で交換するメッセージのデータ形式や、相手方への処理の依頼や応答の返送などの手順を定める。
#### URI scheme
インターネット上の資源の所在を表すURI/URLの先頭部分。
資源に到達するための手段を表したもの。
これに続けてコロン記号を挟んで資源の位置を続けて記述する。
資源の位置の表記法はスキームの種類ごとに個別に定められている。
URIおよびURLはネット上に存在する様々な対象(データ、サービス、機器など)の識別名や所在を書き表すための統一された書式。
`http:` : 資源の種類やアクセス方法などを表しており、HTTPでWeb上の資源にアクセスするためにある
`https:` : SSL/TLSで暗号化されたWebアクセス
`ftp:` : FTPでファイルを送受信する
`file:` : コンピュータ内のファイルシステムにアクセスする
`mailto:` : 電子メールの送信先を指定する
電子メール送信のためのSMTP(Simple Mail Transfer Protocol)
メール受信のためのpop(post office protocol)
IMAP(Internet Mail Access Protocol)
時刻同期を行うNTP(Network Time Protocol)
ネットワーク管理のためのSNMP(Simple Network Management Protocol)
上位のアプリケーション層(第7層/レイヤ7)からデータを受け取り、適切な形式のデータに変換して下位のセッション層(第5層/L5)へ渡す。また、セッション層から受け取ったデータを解釈し、適切な形式でアプリケーション層へ渡す。通信に用いられるデータの暗号化や圧縮、ファイル形式やデータ形式、文字コードの定義や形式間の変換などの役割を果たす。データ形式の規定や変換方法などを定義している
SSL/TLSのようにトランスポート層やネットワーク層のプロトコルがアプリケーション層に対して透過的に暗号化や圧縮などの機能を提供する場合もある。
- session and connection
  session: link between applications
  connection: link between nodes.
認証やログインなどセッションの開始・確立、ログアウトなどの終了、また、中断されたセッションの再確立などの手続きやデータ形式を定めている。

### communication-methods(silver-lake/tech/net/app/`[communication-methods.md](http://communication-methods.md/)` から移行)
## 通信形態
クライアント/サーバ方式以外の通信形態には、以下のようなものがあります:
1. **ピアツーピア(P2P)**:
  - 参加者同士が直接接続し、リソースやデータを共有する形態。例として、ファイル共有ソフトウェア(BitTorrentなど)やVoIP(Skypeなど)がある。
1. **ブロードキャスト**:
  - 一つのデータを複数の受信者に同時に送信する方法。ネットワーク内のすべてのデバイスが受信できる。
1. **マルチキャスト**:
  - 特定のグループに対してデータを送信する方式。ブロードキャストよりも効率的で、IPマルチキャストを使用することが一般的。
1. **プッシュ型通信**:
  - サーバーがクライアントに対してデータを積極的に送信する形態。通知やリアルタイムデータの更新に使われる。
1. **イベント駆動型通信**:
  - 特定のイベントが発生したときに、システムが通知を送る形式。メッセージキューやWebhooksがこの例に該当する。
1. **データストリーミング**:
  - データを連続的に送信し、リアルタイムで処理する方法。音声や映像のストリーミングサービス(Netflix、Spotifyなど)に利用される。
1. **グリッドコンピューティング**:
  - 複数のコンピュータが協力して処理を行う方式。リソースを共有して分散処理を実現する。
これらの通信形態は、それぞれ異なる用途や利点を持っています。具体的なニーズや状況に応じて、適切な方法を選ぶことが重要です。
## 階層毎にどう関わるか(アプリケーション層)
1. **アプリケーション層**:
  - ユーザーが直接使用するアプリケーションの機能を提供します。すべての通信形態がアプリケーション層でのプロトコル(HTTP、FTP、VoIPなど)によって実現されます。
#### まとめ:
クライアント/サーバ方式以外の通信形態は、リンク層からアプリケーション層まで、すべての層に関与します。それぞれの層が協力して、異なる通信方式を支える役割を果たしています。特定の通信形態に焦点を当てた場合、それに関連する層が特に重要になりますが、全体としては満遍なく関わりがあります。

### curl(silver-lake/tech/net/app/`[curl.md](http://curl.md/)` から移行)
## curl
#### 1. Protocol Interaction
Use curl to communicate with a wide range of protocols.
HTTP / HTTPS (web requests)
FTP / FTPS (file transfer)
SFTP / SCP (secure file transfer)
SMB / SMBs (Windows shares)
FILE (local files)
LDAP / LDAPS
MQTT
IMAP / SMTP / POP3
RTMP (streaming)
GOPHER
#### 2. Request Types and Methods
Control the HTTP request method.
GET (default)
POST (-d or --data)
PUT (-T or --upload-file)
DELETE, PATCH, OPTIONS, etc. (-X)
HEAD request (-I or --head)
✅ 3. Data Handling
Send or receive data in specific ways.
Upload form data (-F)
Send raw body data (-d, --data-raw, --data-binary)
Download and save output (-o, -O)
Resume downloads (-C -)
Output to stdout, file, or pipe
✅ 4. Header & Cookie Management
Customize headers and session data.
Add custom headers (-H)
Include cookies (--cookie)
Save cookies to file (--cookie-jar)
Read headers only (-I)
Modify User-Agent (-A)
✅ 5. Authentication & Security
Secure your requests.
Basic auth (-u user:pass)
Bearer tokens (-H "Authorization: Bearer ...")
Client certificates (--cert, --key)
CA bundle or SSL control (--cacert, --insecure, etc.)
SSH keys for SFTP
✅ 6. Redirects and Connection Behavior
Control how curl connects and follows requests.
Follow redirects (-L)
Limit redirect depth (--max-redirs)
Timeout control (--connect-timeout, --max-time)
Retry on failure (--retry)
Limit rate (--limit-rate)
IPv4/IPv6 preference (-4, -6)
✅ 7. Debugging and Output Control
Help inspect and debug requests.
Verbose output (-v)
Show headers (-i)
Silent mode (-s)
Dump entire request/response (--trace, --trace-ascii)
Measure timings (-w)
✅ 8. Proxy & Network Options
Manage network routing.
Use HTTP/SOCKS proxy (-x, --socks5)
Set interface (--interface)
Use specific DNS servers (--dns-servers)
Use .netrc files for credentials

### dhcp(silver-lake/tech/net/app/`[dhcp.md](http://dhcp.md/)` から移行)
## 5.5　DHCP（Dynamic Host Configuration Protocol）
### 5.5.1　プラグ＆プレイを可能にする DHCP
ホストごとに IP アドレスを設定するのは非常に面倒なことがあります。特に、ラップトップ型のコンピュータやスマートフォン、タブレット PC を持ち歩くなど、1 カ所に固定せずにコンピュータを使う場合はなおさらです。移動するたびに IP アドレスの設定を変更しなければなりません。
面倒な IP アドレスの設定を自動化したり、配布する IP アドレスの一括管理を行ったりするために DHCP（Dynamic Host Configuration Protocol）が利用されます。図 5.15 のように、コンピュータをネットワークに接続するだけで TCP/IP による通信ができるようになります。つまり、DHCP によってプラグ＆プレイ▼が実現されます。DHCP は IPv4 だけではなく IPv6 でも利用されます。
> ▼プラグ＆プレイ（Plug and Play）物理的に機器を接続するだけで、特別な設定をしなくてもその機器が利用可能になること。
**図 5.15　DHCP**
```mermaid
flowchart TB
    subgraph 上["DHCP サービスが行われていないネットワーク"]
        Admin["管理者が一台ずつ設定<br/>（IP アドレス・サブネットマスク・<br/>デフォルトルート・DNS サーバー …）"]
        Admin --> PC1["ホスト"]
        Admin --> PC2["ホスト"]
    end
    subgraph 下["DHCP サービスが行われているネットワーク"]
        DHCP["DHCP サーバー"]
        DHCP -->|"接続するだけで設定が行われる"| C1["DHCP クライアント"]
        DHCP --> C2["DHCP クライアント"]
    end
```
> 上：DHCP がない場合は、ユーザーが接続するたびに IP アドレスなどを手動設定し、管理者が重複しないよう管理する必要がある。下：DHCP があれば、ネットワークに接続するだけで TCP/IP 通信に必要な設定が自動的に行われ、ユーザーは管理をしなくてよい。（※概念図として再構成しています）
### 5.5.2　DHCP の仕組み
DHCP を利用するためには、まず、DHCP サーバーを立ち上げなければなりません▼。そして、DHCP で配布する IP アドレスを DHCP サーバーに設定する必要があります。ほかにも、サブネットマスクや経路制御の情報、DNS サーバーのアドレスなども、必要に応じて設定します。
> ▼そのセグメントのルーターが DHCP サーバーになることも多い。
DHCP で IP アドレスを取得するときの流れを簡単に説明すると、図 5.16 のように 2 段階で行われます▼。
> ▼DHCP 発見パケットや DHCP 要求パケットを送信するとき、DHCP クライアントの IP アドレスは決まっていない。このため、DHCP 発見パケットの宛先アドレスはブロードキャストアドレス 255.255.255.255 で、送信元アドレスは「分からない」という意味の 0.0.0.0 を送信する。
**図 5.16　DHCP の仕組み**
```mermaid
sequenceDiagram
    participant C as DHCP クライアント
    participant S as DHCP サーバー
    C->>S: ① DHCP 発見パケット（ブロードキャスト）<br/>ネットワークの設定を要求
    S->>C: ② DHCP 提供パケット<br/>IP アドレスなどの情報を提供
    C->>S: ③ DHCP 要求パケット<br/>提供された IP アドレスを使用すると伝える
    S->>C: ④ DHCP 応答パケット<br/>確認応答を返す
    Note over C,S: これで DHCP によるネットワーク設定が完了し<br/>TCP/IP 通信を開始できる
```
> ▼DHCP が配布する IP アドレスは、特定の IP アドレスの範囲から DHCP サーバーが自動的に選ぶ方法と、配布する IP アドレスを MAC アドレスごとに指定して固定的に割り当てる方法があり、両者を併用することもできる。
DHCP を使用している場合には、DHCP サーバーに障害が発生すると困ったことになります。IP アドレスが配られなくなるため、そのセグメント内のホストがすべて通信不能になってしまいます。この問題を避けるために複数の DHCP サーバーを起動することが奨励されています。しかし複数の DHCP サーバーを起動すると、それぞれの DHCP サーバー内部に記録されている IP アドレスの配布情報が同じにならず、片一方の DHCP サーバーが割り当てた IP アドレスを別の DHCP サーバーが配布してしまう危険性があります▼。
> ▼これを避けるため DHCP サーバーが配布するアドレスが重複しないように分ける場合がある。
配布する IP アドレスや配布される IP アドレスがすでに使用されているかどうかを調べるため、DHCP サーバーや DHCP クライアントには次のような機能を付けることになっています。
- **DHCP サーバー**：IP アドレスを配布する前に ICMP エコー要求パケットを送信し、返事がこないことを確認する。
- **DHCP クライアント**：DHCP サーバーから配布された IP アドレスに対して ARP 要求パケットを送信し、応答がこないことを確認する。
事前にこの処理を行うと、IP アドレスが設定されるまでに時間がかかることになりますが、IP アドレスの設定を安全に行うことができます。
### 5.5.3　DHCP リレーエージェント
一般家庭で構築されるネットワークの場合、イーサネット（無線 LAN）のセグメントは 1 つであることが多く、接続されるホストの台数もそれほど多くないため、DHCP サーバーは 1 台あれば十分です。そしてその DHCP サーバーは、インターネットの接続に使用するブロードバンドルーターが担うのが普通です。
これに対して、企業や学校など、大きな組織で構築されるネットワークの場合、1 つではなく複数のイーサネット（無線 LAN）セグメントで構築されるのが普通です。このような環境では、それぞれのセグメントごとに DHCP サーバーを設置して個別に設定するのはたいへんです。ルーターが DHCP サーバーの役割をするように、たとえば 100 台のルーターがあったときに、100 台のルーターのすべてに、それぞれのルーターが配布する IP アドレスの範囲を設定したり、構成が変わったときに配布する範囲を変更したりするのは、管理も作業もたいへんです。つまり、DHCP サーバーの設定を個々のルーターにてバラバラに行うのは、管理・運用がたいへんになります。
> ▼DHCP サーバーが配布する IP アドレスの範囲は、サーバーやプリンタなど固定 IP の機器が増減すると変更しなければならなくなることがある。
そこで、このような環境では DHCP の設定を一元管理する方法が利用されます。それが図 5.17 に示す DHCP リレーエージェントを使った DHCP の運用方法です。これにより、複数の異なるセグメントの IP アドレスの割り当てを 1 つの DHCP サーバーで管理・運用できます。
この方法では、それぞれのセグメントに DHCP サーバーを置く代わりに、DHCP リレーエージェントを設置します▼。DHCP リレーエージェントには DHCP サーバーの IP アドレスを設定します。そして DHCP サーバーには、それぞれのセグメントごとに配布する IP アドレスの範囲を登録します。
> ▼DHCP リレーエージェントはルーターであることが多いが、ホストにソフトウェアを追加して実現することもできる。
DHCP リレーエージェントは、DHCP クライアントが送信した DHCP 要求パケットなどのブロードキャストパケットを受信すると、ユニキャストパケットにして DHCP サーバーに転送します。DHCP サーバーは、転送された DHCP パケットを処理し、DHCP リレーエージェントに応答を返します。DHCP リレーエージェントは、DHCP サーバーから送られてきた DHCP パケットを、DHCP クライアントに転送します。これにより、DHCP リレーエージェントが同一リンク内になくても、DHCP による IP アドレスの配布・管理ができるようになります。
> ▼DHCP パケットには、DHCP リクエストをした端末の MAC アドレスが書かれている。DHCP リレーエージェントの中に書かれている MAC アドレスを使って、DHCP クライアントにパケットを返す。
**図 5.17　DHCP リレーエージェント**
```mermaid
flowchart TB
    S["DHCP サーバー<br/>（各サブネットごとに配布する IP アドレス範囲・<br/>サブネットマスク・デフォルトルート・DNS を管理）"]
    S --- R["ルーター"]
    R --- RA1["リレーエージェント"]
    R --- RA2["リレーエージェント"]
    R --- RA3["リレーエージェント"]
    RA1 --- C1["DHCP クライアント"]
    RA2 --- C2["DHCP クライアント"]
    RA3 --- C3["DHCP クライアント"]
```
> ① ブロードキャスト　②（リレーによる）ユニキャスト　③ ユニキャスト。DHCP クライアントのブロードキャストをリレーエージェントがユニキャストに変換して DHCP サーバーへ転送する。（※トポロジは概念図として再構成しています）

### dns(silver-lake/tech/net/app/`[dns.md](http://dns.md/)` から移行)
## DNS
domain → IP_adress
- Why is domain necessary?
Just for human to facilitate memorizing.
IPv4, IPv6どちらでも使われる。
### Hierarchical structure of DNS
Domainは後ろに行くほどDNS server内の階層は高くなる。
### Name server
Host, software which management domain names. Root name server - zone
```
host_name.organization_name.ac.jp
```
[DNS CNAMEレコードとは?  | Cloudflare](https://www.cloudflare.com/ja-jp/learning/dns/dns-records/dns-cname-record/)
A(1)MX(15)x
#### Records
- rule on the name of record
When setting DNS records on Cloudflare or any other DNS management platform, there are specific rules and considerations for naming records. Here are some general rules and guidelines:
1. **Valid Characters:**
- Use letters (a-z, A-Z), numbers (0-9), hyphens (-), and underscores (_) in domain names.
- Avoid using spaces and special characters like !, @, #, $, %, ^, &, *, (, ), etc.
1. **Length Limitations:**
- Keep the total length of the record within reasonable limits. While DNS itself allows longer labels, some systems or applications may have limitations.
1. **Subdomain Hierarchy:**
- If you're creating subdomains, maintain a hierarchical structure. For example, "`[subdomain.example.com](http://subdomain.example.com/)`" should follow the structure "subdomain" as a subdomain of "`[example.com](http://example.com/)`."
1. **Starting and Ending Characters:**
- Avoid starting or ending a label with a hyphen (-) to prevent confusion and potential issues.
1. **Case Insensitivity:**
- DNS is generally case-insensitive, but it's a good practice to use lowercase letters for DNS records. Some systems may display domain names in lowercase by default.
1. **Record Types:**
- Different record types (A, CNAME, MX, etc.) have specific naming conventions. For example, an A record typically points to an IP address, while a CNAME record is an alias for another domain.
1. **Wildcard Records:**
- Cloudflare supports wildcard DNS records, which use an asterisk (*) to match any subdomain. For example, "*.`[example.com](http://example.com/)`" would match "`[sub1.example.com](http://sub1.example.com/)`" and "`[sub2.example.com](http://sub2.example.com/)`."
1. **Zone Apex (Root) Record:**
- The zone apex record represents the bare domain (e.g., `[example.com](http://example.com/)`). Some DNS providers require it to be specified as "@" or may automatically handle it.
Always refer to the specific documentation provided by Cloudflare or your DNS provider for any additional rules or features specific to their platform. Additionally, consider DNS propagation time after making changes, as it may take some time for DNS records to be updated globally.
---
## 5.2　DNS（Domain Name System）
私たちがふだんインターネットにアクセスするときは IP アドレスを使わずローマ字とピリオドを使った名前を使います。ここで活躍するのが DNS（Domain Name System）です。DNS が、ローマ字とピリオドを使った名前から IP アドレスへと自動的に変換を行ってくれます。
この DNS は、IPv4、IPv6 の両方で利用されます。
### 5.2.1　IP アドレスを覚えるのはたいへん
TCP/IP ではネットワークに接続されているコンピュータを識別するために、各ホストにユニークな IP アドレスを設定し、その IP アドレスをもとに通信が行われます。しかし、IP アドレスを使用するのが不便な場合もあります。それは、ユーザーがアプリケーションを利用するときに通信相手を直接指定しなければならない場合です。IP アドレスは数字の列で表されるため、人間にとってはとても覚えにくいものです▼。
> ▼電話番号は数字の羅列になっている。引っ越しなどで電話番号が変わったときに番号をなかなか覚えられない人もいる。それと比べると、英文字や漢字のメールアドレスは比較的、覚えやすいものといえるだろう。
そこで、TCP/IP の世界では古くからホスト名と呼ばれる識別子が利用されてきました。一つひとつのコンピュータに名前を付けて、通信したい場合には IP アドレスではなくホスト名を入力します。そうすると、自動的に IP アドレスに変換されて通信が行われます。この機能を実現するために、ホスト名と IP アドレスの対応を定義する hosts▼と呼ばれるデータベースファイルが利用されていました。
> ▼hosts：スマートフォンでいえば「名前」と「電話番号」の対応が書かれている「連絡先」や「電話帳」のようなもの。電話番号を知らなくても、相手に電話をかけられるように、hosts に登録されていたら、相手の IP アドレスを知らなくてもホスト名で通信が可能になる。
**図 5.1　ホスト名を IP アドレスに変換**
```mermaid
flowchart LR
    User["ユーザーは簡単な<br/>ホスト名を入力<br/>&quot;host-a&quot;"] --> PC["コンピュータ<br/>（hosts ファイルを参照）"]
    PC --> IP["IP アドレス<br/>172.20.0.1"]
```
| ホスト名 | IP アドレス |
| --- | --- |
| host-a | 172.20.0.1 |
| host-b | 172.20.0.2 |
> ホスト名を入力すると、hosts ファイルを参照して対応する IP アドレスへ変換される。
インターネットの起源といわれる ARPANET では、当初は hosts ファイルをネットワークインフォメーションセンター（SRI-NIC）で一括管理していました。ARPANET にコンピュータが接続されたり、IP アドレスが変更されたりした場合にはセンターのデータベースが更新され、ほかのコンピュータは定期的にセンターからデータベースをダウンロードしながら運用していました。
しかし、ネットワークの規模が大きくなり、接続するコンピュータの数が増えてくると、ホスト名や IP アドレスの登録・変更処理を 1 カ所で集中管理するのは不可能になりました。
### 5.2.2　DNS の登場
そこで、ホスト名と IP アドレスの対応関係を効率よく管理するための手段として、DNS が考えられました。このシステムではホストを管理している組織が、データの設定や変更を行うことができます。
つまり、組織内でホスト名と IP アドレスの関係を表すデータベースを管理できるのです。
DNS では通信したいユーザーがホスト名（おもにドメイン名）を入力すると、自動的にホスト名や IP アドレスが登録されているデータベースサーバーが検索され、そこから IP アドレスの情報を得るようになっています▼。これにより、ホスト名や IP アドレスの登録や変更をした場合でもその組織内だけで処理をすればすむし、ほかの機関に報告や申請をする必要はなくなりました。さらに、IP アドレスが変化しても同じホスト名を利用できるダイナミック DNS という仕組みも登場しました。
> ▼Windows や UNIX の場合、ドメイン名から IP アドレスを表示するには、コマンドプロンプトやターミナルから「nslookup ホスト名」と入力する。
この DNS によって初期の ARPANET で発生した問題は解決されました。この DNS はネットワークがどんなに拡大しても対応できるようになっています。現在私たちが Web ブラウザなどのアプリケーションを利用するときにホスト名を入力するだけで通信できるのは、この DNS のおかげです。
### 5.2.3　ドメイン名の構造
DNS の仕組みを理解するには、まず、ドメイン名を理解する必要があります。ドメイン名は、ホストの名前や組織の名前を識別するための階層的な名前のことです。たとえば、倉敷芸術科学大学のドメイン名は次のようになります。
```javascript
kusa.ac.jp
```
ドメイン名は複数の短い英字がピリオドによってつながれた構造を持っています。このドメイン名は、いちばん左の「kusa」が倉敷芸術科学大学（Kurashiki University of Science and the Arts）固有のドメイン名を表しており、次の「ac」は大学（academy）や高専、専門学校などの高等教育機関を表し、その次の「jp」は日本（japan）を表しています。
ドメイン名を使用した場合には、それぞれのホスト名の後ろにその組織のドメイン名を付けます。たとえば、pepper、piyo、kinoko というホストがあった場合には次のようになります▼。
> ▼ドメイン名を持つ組織の中で、独自の「サブドメイン」を設定し、運用することも可能。サブドメインは、ホスト名とドメイン名の間に入る。
```javascript
pepper.kusa.ac.jp
piyo.kusa.ac.jp
kinoko.kusa.ac.jp
```
ドメイン名を利用する前は単なるホスト名だけで IP アドレスが管理されていたため、たとえ異なる組織であっても同じホスト名を付けることができませんでした。階層的なドメイン名の登場により各組織単位で自由にホスト名を付けることができるようになりました。
DNS は図 5.2 の A に示すような階層構造になっています。これは、木をひっくり返したような構造になっているため、木構造とも呼ばれます。頂点にルート（根）があり、その下に複数に分かれた枝があります。頂点の次には第 1 レベルのドメイン▼があり、「jp」（日本）や「uk」（英国）のような国を表すドメイン▼と、「edu」（米国の教育機関）や「com」（米国の企業）などのドメイン▼があります。この形は企業内の組織階層と似ています。
> ▼トップレベルドメイン（TLD：Top Level Domain）と呼ぶ。▼国コードトップレベルドメイン（ccTLD：country code TLD）▼分野別トップレベルドメイン（gTLD：generic TLD）
**図 5.2　ドメインの階層構造**
A：ドメインの階層構造
```mermaid
flowchart TD
    root["(root)"]
    root --- jp["jp"]
    root --- com["com / edu …"]
    root --- uk["uk"]
    jp --- ac["ac"]
    jp --- co["co"]
    ac --- kusa["kusa"]
    co --- org1["（各組織）"]
```
B：企業内の組織の階層構造
```mermaid
flowchart TD
    company["マスタリング株式会社"]
    company --- soumu["総務部"]
    company --- eigyo["営業部"]
    soumu --- soumuka["総務課"]
    soumu --- jinji["人事課"]
    soumu --- keiri["経理課"]
```
> ドメイン名の階層構造（A）は、ルートを頂点に枝分かれする木構造であり、企業内の組織階層（B）と似た形をしている。（※両ツリーとも図中の細部のノードは判読が難しいため、概念図として再構成しています）
jp ドメイン▼の下には、図 5.3 に示すような種類があります。「jp」の下の第 2 レベルのドメイン名には、「ac」や「co」などの属性（組織種別）や「tokyo」などの地域・組織名を表す汎用ドメインがあります。さらに属性（組織種別）ドメインや地域ドメインの場合には、第 3 レベルに組織を表すドメイン名があります。
> ▼jp ドメインの登録管理・運用サービスは 2002 年 4 月 1 日より株式会社日本レジストリサービス（JPRS）が行っている。
> ▼ドメイン名は長い間 ASCII 文字▼しか使えませんでしたが、現在では日本語などの多言語にも対応しています。
> ▼ASCII：American Standard Code for Information Interchange の略。「アスキー」と発音する。英字、数字、!、@ などの記号を表示できる 7 ビットの文字コード。
**図 5.3　.jp のドメイン名*
| 第 2 レベルドメイン | 内容 |
| --- | --- |
| ac | 大学 |
| co | 企業 |
| ed | 学校（幼稚園、小中高校、各種学校） |
| go | 政府機関 |
| or | 法人（財団法人、社団法人 など…） |
| ne | ネットワークサービスの提供組織 |
| ad | JPNIC の会員 |
| gr | 法人格を持たない任意団体、個人 |
| lg | 地方公共団体 |
| 都道府県型 JP ドメイン | tokyo、osaka など |
| 汎用 JP ドメイン | netone、naist などの組織名のドメイン名 |
#### ■ ネームサーバー
ネームサーバーは、ドメイン名を管理しているホストやソフトウェアのことです。ネームサーバーは、そのネームサーバーが設置された階層のドメインに関する情報を管理します。管理する範囲のことをゾーンと呼びます。図 5.4 に示すように、階層ごとにネームサーバーが置かれています。
**図 5.4　ネームサーバー**
```mermaid
flowchart TD
    Root["ルートネームサーバー"]
    Root --- JP["jp の DNS サーバー<br/>（日本国内のドメイン管理サーバー）"]
    Root --- ORG["org の DNS サーバー"]
    JP --- KUSA["kusa.ac.jp の DNS サーバー<br/>（倉敷芸術科学大学）"]
    JP --- NETONE["netone.ac.jp の DNS サーバー<br/>（ネットワンシステムズ）"]
    ORG --- IETF["ietf.org の DNS サーバー"]
    KUSA --- kusa["kusa（ホスト）"]
    KUSA --- pepper["pepper（ホスト）"]
```
> ・それぞれのドメインに関するネームサーバーが配置される。・それぞれのネームサーバーは下位のネームサーバーの IP アドレスを知っているため、ルートネームサーバーに問い合わせることで目的のネームサーバーを見つけることができる。（※トポロジは概念図として再構成しています）
ルートの部分に設置されているサーバーをルートネームサーバーといいます。このルートネームサーバーは、DNS によるデータの検索でもっとも重要な役割を担っています▼。その次のレベルのネームサーバーの IP アドレスが登録されています。図 5.4 でいえば、ルートネームサーバーには、jp や org を管理しているネームサーバーの IP アドレスが登録されています。逆にいえば、jp や org の階層のドメイン名を新設したり変更したりする場合には、ルートネームサーバーに設定を追加したり、変更したりしてもらわなければならなくなります。
> ▼DNS のプロトコルの制約により、ルートネームサーバーは 13 個の IP アドレスで提供される。A から M までの名前が付いている。しかし現在では、1 つの IP アドレスを複数のノードに設定できる IP エニーキャストにより、ルートネームサーバーの数を増やし、耐障害性の向上、負荷分散を行っている。IP エニーキャストについては 5.8.3 項を参照。
ルートネームサーバーの次の階層のネームサーバーには、さらにその下位のネームサーバーやホストの IP アドレスが登録されます。管理しているドメインより下の階層ならば、ホスト名と IP アドレスの対応関係▼やサブドメインを自由に設定することができます。ただし、ネームサーバーを新設したりネームサーバーの IP アドレスを設定（変更）したりする場合には、上位の階層のネームサーバーに設定を追加したり、変更したりしてもらわなければいけなくなります。
> ▼1 つのホスト名（ドメイン名）に複数の IP アドレスを割り当てることもできる。これは「ラウンドロビン DNS」と呼ばれ、Web サーバーなどの負荷分散に利用されることがある。この場合、nslookup コマンドで複数の IP アドレスが表示される。
このように、ドメイン名とネームサーバーは階層的に配置されています。ネームサーバーがダウンすると、そのドメインに対する DNS 問い合わせができなくなります。このため、耐障害性を向上させるために通常は 2 つ以上のネームサーバーを設置することになっています。DNS の問い合わせに対する応答がない場合には、2 番目のネームサーバー、3 番目のサーバーというように、順番にサーバーに問い合わせが行われます。
すべてのネームサーバーには、ルートネームサーバーの IP アドレスを登録しなければなりません。DNS による IP アドレスの検索はルートネームサーバーから順番に行われるのです。ルートネームサーバーの IP アドレスの最新情報は次のところから入手できます。
```javascript
https://www.internic.net/zones/named.root
```
#### ■ リゾルバ（Resolver）
DNS に問い合わせを行うホストやソフトウェアをリゾルバといいます。ユーザーが利用するワークステーションやパソコンはリゾルバにあたります。リゾルバは最低でも 1 つ以上のネームサーバーの IP アドレスを知らなければなりません。通常はその組織内のネームサーバーの IP アドレスを登録します。
### 5.2.4　DNS による問い合わせ
では、DNS の具体的な問い合わせ処理▼を説明していきましょう。図 5.5 は、`[kusa.ac.jp](http://kusa.ac.jp/)` ドメインの中のコンピュータが、`[www.ietf.org](http://www.ietf.org/)` のサーバーにアクセスしようとしたときの、DNS の問い合わせの流れを示しています。
> ▼DNS の問い合わせ処理のことをクエリ（query）という。
**図 5.5　DNS による問い合わせ**
```mermaid
sequenceDiagram
    participant P as pepper（クライアント）
    participant R as kusa.ac.jp の DNS サーバー
    participant Root as ルートネームサーバー
    participant Org as ietf.org（org）の DNS サーバー
    P->>R: ① www.ietf.org の IP アドレスを問い合わせる
    R->>Root: ② www.ietf.org を問い合わせる
    Root-->>R: ③ org の DNS サーバーの IP アドレスを答える
    R->>Org: ④ www.ietf.org を問い合わせる
    Org-->>R: ⑤ www.ietf.org の IP アドレスを答える
    R-->>P: ⑥ www.ietf.org の IP アドレスを答える
```
> クライアント（pepper）が `[www.ietf.org](http://www.ietf.org/)` と通信したい場合の流れ。kusa の DNS サーバーは `[www.ietf.org](http://www.ietf.org/)` を知らないため、ルートネームサーバーをたどって org の DNS サーバーを見つけ、目的の IP アドレスを得る。（※トポロジ・問い合わせ順序は概念図として再構成しています）
> ▼通常、DNS の問い合わせや応答は UDP を使って行われる。しかし、DNS のメッセージは 512 バイト以下に制限されており、IPv6 などで扱う情報も増える可能性が大きくなる。この場合には EDNS0（Extension mechanisms for DNS）と呼ばれるメカニズムを使って、TCP で問い合わせ処理が行われる。
リゾルバは、IP アドレスを調べるためにネームサーバー▼に問い合わせを開始します。それを受けたネームサーバーは自分のデータベースに情報があればそれを返しますが、情報がない場合にはルートネームサーバーに問い合わせ処理を行います▼。そして図のように、ドメインの木構造を上から順番にたどることで、目的の宛先となるネームサーバーを見つけ、そこから必要な情報を得ます。
> ▼この図では、同じドメイン内のネームサーバーに問い合わせている。
リゾルバやネームサーバーは、新たに知った情報をしばらくの間キャッシュします▼。これにより、毎回問い合わせることによるパフォーマンスの低下を防ぎます。
> ▼このキャッシュの期間は、情報を提供するネームサーバーによって設定される。
### 5.2.5　DNS はインターネットに広がる分散データベース
DNS は、ホスト名から IP アドレスを検索するシステムであると説明しました。しかし、管理しているのはそれだけではありません。さまざまな情報を管理しています。DNS が管理する情報を表 5.1 に示します。
たとえば、ホスト名と IP アドレスの対応は A レコードと呼ばれます。逆に、IP アドレスからホスト名を検索するときの情報が PTR です。そして、上位や下位のネームサーバーの IP アドレスの対応が NS レコードです。
特に重要なのが MX レコードです。ここには、メールアドレスと、そのメールを受信するメールサーバーのホスト名が登録されます。詳しくは、8.4 節の電子メールで説明します。
**表 5.1　DNS の主なレコード**
| タイプ | 番号 | 内容 |
| --- | --- | --- |
| A | 1 | ホストの IP アドレス（IPv4） |
| NS | 2 | ネームサーバー |
| CNAME | 5 | ホストの別名に対する正式名 |
| SOA | 6 | ゾーン内の登録データの開始マーク |
| WKS | 11 | ウェルノウンサービス |
| PTR | 12 | IP アドレスの逆引き用のポインタ |
| HINFO | 13 | ホストに関する追加の情報 |
| MINFO | 14 | メールボックスやメーリングリストの情報 |
| MX | 15 | メールサーバー（Mail Exchange） |
| TXT | 16 | テキスト文字列 |
| SIG | 24 | セキュリティの署名 |
| KEY | 25 | セキュリティの鍵 |
| GPOS | 27 | 地理的な位置 |
| AAAA | 28 | ホストの IPv6 アドレス |
| NXT | 30 | 次のドメイン |
| SRV | 33 | サーバーの選択 |
| * | 255 | すべてのレコードの要求 |

### http の未掲載分(silver-lake/tech/net/app/`[web-http.md](http://http.md/)` から移行。他の行は既にこのページにある)
- what is "redirect"?
HTTPリクエストは、一般的に、HTTPメソッド(GET、POST、PUT、DELETEなど)と、要求するリソース(URI)などの情報を含みます。
HTTPレスポンスは、一般的に、ステータスコード(200 OK、404 Not Foundなど)と、要求されたリソースのコンテンツを含みます。
[**Webブラウザ**](https://e-words.jp/w/Web%E3%83%96%E3%83%A9%E3%82%A6%E3%82%B6.html)が[**HTML**](https://e-words.jp/w/HTML.html)や[**CSS**](https://e-words.jp/w/CSS.html)によるページ内容の記述、[**スクリプト**](https://e-words.jp/w/%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%97%E3%83%88.html)による動作の記述、画像ファイルやフォントファイルなどの外部データを組み合わせ、一枚の[**Webページ**](https://e-words.jp/w/Web%E3%83%9A%E3%83%BC%E3%82%B8.html)を画面上の表示領域(**ウィンドウ**)内に描画することを「Webレンダリング」という。
[**動的**](https://e-words.jp/w/%E5%8B%95%E7%9A%84.html)にWebページを生成する[**Webアプリケーション**](https://e-words.jp/w/Web%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3.html)の分野では、サーバ側の元になるデータからWebブラウザに表示させるHTMLやスタイルシート、スクリプトなどの記述を生成することを指してレンダリングと呼ぶ場合があり、紛らわしい。
その場合、サーバ側で元データからWebページを生成してWebブラウザに渡す(つまり、通常の静的なWebページと同じ流れとなる)方式を「サーバサイドレンダリング」(SSR: Server-Side Rendering)、ブラウザに元データを渡してクライアント側スクリプトの処理でWebページ(を構成するHTML記述など)を生成する方式を「クライアントサイドレンダリング」(Client-Side Rendering)という。

### network-notes(silver-lake/tech/net/app/`[network-notes.md](http://network-notes.md/)` から移行)
## network — サーバの分類
- classification of computers
  - classifiation_by_role
    - client
    - server
      - Web server
      - mail server
      - FTP server
      - database server
      - DNS server
      [サーバーとは？特徴やパソコンとの違いを解説](https://office-otasuke.com/archives/254)
      ローカルサーバ/レンタルサーバ

### nw-security(silver-lake/tech/net/app/`[nw-security.md](http://nw-security.md/)` から移行)
## Security in network — アプリケーション層ゲートウェイ
- 
  1. アプリケーション層ゲートウェイ(プロキシ型ファイアウォール)
  概要: アプリケーション層で動作し、特定のアプリケーション通信を仲介する。
特徴: アプリケーションレベルでのセキュリティを強化し、通信内容を詳細に検査可能。
欠点: パフォーマンスが低下しやすい。また、設定が複雑。

### websocket(silver-lake/tech/net/app/`[websocket.md](http://websocket.md/)` から移行)
## websocket
一旦接続を確立した後はクライアント側からもサーバ側からも能動的にメッセージを送信することができる。
通信に使用するTCP_portやプロトコル(通信規約)、メッセージの形式などはHTTPの仕様を踏襲し、HTTPで確立したコネクションをWebSocketに切り替え(アップグレード)ることでWebSocket用の通信路を確保する。
- URI scheme
  [URIスキームとは - IT用語辞典](https://e-words.jp/w/URI%E3%82%B9%E3%82%AD%E3%83%BC%E3%83%A0.html)
  「http:」「https:」に代わるURIスキームとして「ws:」および「wss:」が用意されており、「ws://IPアドレスやドメイン名:ポート/APIのパス」という記法で接続先を指定する。
- Ajax(XMLHttpRequest)
  これまでのWebページの受信完了後に任意のタイミングで通信する方式
- Comet(ロングポーリング)
  サーバ側からの擬似的なプッシュ通信を行う方式
↑双方向かつリアルタイムなシステムの構築にはいずれも不十分。
独自のプロトコルやネイティブクライアントでしか実現が難しかった効率的な双方向通信環境をWebアプリケーション上でシンプルに実装することができるようになる。
- プロトコル仕様
  2011年にIETFによってRFC 6455として標準化。
- API仕様
  2012年にW3Cによって「The WebSocket API」として標準化。
  API仕様はWHATWGによる「HTML Standard」の一部に移行したあと、
  2021年に改めて「WebSockets Standard」として発行された。
  現在は主要なWebブラウザ製品の大半が標準でWebSocket仕様に対応している。
The code of WebSocket is written in the form of JavaScript.

### internet の未掲載分(silver-lake/tech/net/in/`[internet.md](http://internet.md/)` から移行。他の行は既にこのページにある)
OSPF (Open Shortest Path First)はリンクステート型ルーティングプロトコル。リンクステート型の　ルーティングプロトコルの特徴は、先に解説したリンクステート型ルーティングプロトコルの通りですが　この解説にOSPFを当てはめて詳細に解説します。OSPFには、IPv4対応の( バージョン2 )と　IPv6対応の( バージョン3 )の2種類ありますが、一般的にOSPFといえばOSPFv2を指します。
global IP address ↔ private IP address
IPv4 ↔ IPv6
IETFが1998年、RFC2338として標準化(その後RFC5798で置き換え)した規格
シスコシステムズ社が開発したHSRP(Hot Standby Routing Protocol)は、同社のルーター同士の組み合わせを対象としたものだった。それに対し、異なるメーカーの機器を組み合わせて使用できるのがVRRPの最大の利点。
トポロジーマップに、各ノードやリンクの状況をリアルタイムで表示する高度な機能がある場合(必ずしも世の中にある全ての監視製品にそれがあるとは限りませんが)、ネットワーク管理者は問題発生時にネットワークのボトルネックを簡単に見つけることができます。さらに、トポロジーマップがネットワーク監視ツールと統合されている場合は、アラートが届くよりも前に問題の根本原因を突き止めることができます。もちろんSolarWindsの監視製品なら、こうしたトラブルシュートが可能です。
ネットワーク管理者がユーザーの要件に基づいて新しいデバイスを追加したり、ネットワークの構造を変更するのはよくあることです。そして、これらの変更によって悪影響が出てしまうことも、(残念ながら)起こりうることです。それでもネットワークトポロジマップがあれば、デバイスの接続状況を正しく把握することで、間違った変更を避けやすくなりますし、さらに変更がどのような影響を及ぼしうるのかも把握できます。つまり、プロアクティブでいられると言うことです。

### ip-command(silver-lake/tech/net/in/`[ip-command.md](http://ip-command.md/)` から移行)
## `ip` Command Reference
The `ip` command from iproute2 controls the Linux network stack.
It replaces the legacy `net-tools` suite (`ifconfig`, `route`, `arp`, `netstat`).
General syntax:
```javascript
ip [ OPTIONS ] OBJECT { COMMAND | help }
```
`OBJECT` is the resource class (`link`, `address`, `route`, ...).
`COMMAND` is the verb acting on that object (`add`, `show`, `del`, ...).
When `COMMAND` is omitted, most objects default to `show`.
This document follows two top-level categories.
meta / config covers the tool itself and its environment.
manipulation covers operations on resources, split by CRUD.
---
### meta / config
Commands and options that inspect or configure the tool and the namespace it runs in, not a specific network resource.
#### `ip help`
- `ip help` — list all objects
- `ip OBJECT help` — list commands for one object, e.g. `ip link help`
- `-V`, `--version` — print iproute2 version
#### Global options
Placed before `OBJECT`. They change output or execution context for any command.
| Option | Description |
| --- | --- |
| `-s`, `-stats` | Show statistics; repeat (`-s -s`) for more detail |
| `-d`, `-details` | Show full details (e.g. link type parameters) |
| `-h`, `-human` | Human-readable numbers |
| `-br`, `-brief` | Brief, one-line-per-device tabular output |
| `-c`, `-color` | Colorize output |
| `-j`, `-json` | Emit JSON (pair with `-p` to pretty-print) |
| `-p`, `-pretty` | Pretty-print (mainly with `-j`) |
| `-o`, `-oneline` | Collapse each record onto a single line |
| `-4` / `-6` | Restrict to IPv4 / IPv6 |
| `-f`, `-family` | Force protocol family (`inet`, `inet6`, `link`, `bridge`) |
| `-r`, `-resolve` | Resolve addresses to names via DNS |
| `-n`, `-netns NAME` | Run the command inside network namespace `NAME` |
#### `ip netns`
Network namespaces are the environment in which resources live, so namespace lifecycle is config rather than per-resource manipulation.
- `ip netns list` — list named namespaces
- `ip netns add NAME` — create a namespace
- `ip netns delete NAME` — remove a namespace
- `ip netns exec NAME CMD` — run `CMD` inside the namespace
- `ip netns pids NAME` — list PIDs in the namespace
- `ip netns identify PID` — show the namespace of a PID
- `ip netns set NAME NSID` — assign a numeric id
---
### manipulation
Operations on network resources. Each primary object — address, route, neighbour, rule, tunnel — supports the CRUD verbs below. (`link` is covered separately below.)
#### Create
##### `ip address add`
- Assign an address to a device
- `dev DEV` — target interface
- `brd +` — auto-compute broadcast address
- example: `ip address add 192.0.2.10/24 dev eth0`
##### `ip route add`
- Add a routing-table entry
- `via GATEWAY` — next hop
- `dev DEV` — output interface
- `metric N` — route preference
- example: `ip route add default via 192.0.2.1`
- example: `ip route add 10.0.0.0/8 via 192.0.2.1 dev eth0`
##### `ip neighbour add`
- Add a static ARP / NDP entry (`neigh` for short)
- `lladdr MAC` — link-layer address
- `dev DEV` / `nud STATE` — device and state (`permanent`, `reachable`)
- example: `ip neigh add 192.0.2.20 lladdr 52:54:00:aa:bb:cc dev eth0 nud permanent`
##### `ip rule add`
- Add a routing-policy rule
- `from PREFIX` / `to PREFIX` — selectors
- `table TABLE` — target routing table
- `priority N` — rule order
- example: `ip rule add from 192.0.2.0/24 table 100`
##### `ip tunnel add`
- Create a tunnel interface
- `mode MODE` — `gre`, `ipip`, `sit`, ...
- `remote ADDR` / `local ADDR` — endpoints
- example: `ip tunnel add tun0 mode gre remote 203.0.113.1 local 192.0.2.10`
#### Read
##### `ip address show`
- List addresses per interface (`ip a`, or just `ip addr`)
- `dev DEV` / `scope SCOPE` / `up` — filters
- example: `ip -br address show`
##### `ip route show`
- Dump a routing table (`ip r`, default table `main`)
- `table TABLE` — choose table (`all`, `local`, `main`, id)
- `ip route get ADDR` — show the route the kernel would pick for `ADDR`
- example: `ip route get 8.8.8.8`
##### `ip neighbour show`
- Show the ARP / NDP cache (`ip n`)
- `dev DEV` — restrict to one device
##### `ip rule show`
- List routing-policy rules (`ip rule list`)
##### `ip tunnel show`
- List configured tunnels
##### `ip maddress show`
- List multicast addresses (`ip maddr`)
#### Update
##### `ip address change` / `replace`
- Modify an existing address, or add-or-replace in one step
- example: `ip address replace 192.0.2.10/24 dev eth0`
##### `ip route change` / `replace`
- Modify an existing route, or add-or-replace in one step
- example: `ip route replace default via 192.0.2.254`
##### `ip neighbour change` / `replace`
- Update a neighbour entry, or add-or-replace in one step
#### Delete
##### `ip address del`
- Remove one address from a device
- example: `ip address del 192.0.2.10/24 dev eth0`
##### `ip route del`
- Remove a route
- example: `ip route del default`
##### `ip neighbour del`
- Remove a neighbour entry
##### `ip rule del`
- Remove a routing-policy rule
##### `ip tunnel del`
- Remove a tunnel interface
##### Bulk delete (`flush`)
- `ip address flush dev DEV` — drop all addresses on a device
- `ip route flush table TABLE` — drop all routes in a table
- `ip neighbour flush dev DEV` — drop all neighbour entries on a device
---
### auxiliary
Commands that do not map onto a single resource lifecycle.
#### `ip monitor`
- Continuously print state changes (`link`, `address`, `route`, `neigh`, ...)
- `ip monitor all` — watch every object class
- Read-like but never returns; used for live observation, so it sits outside CRUD.
---
### Object aliases
`ip` accepts unambiguous abbreviations. Common short forms:
| Object | Aliases |
| --- | --- |
| `address` | `addr`, `a` |
| `link` | `l` |
| `route` | `r` |
| `neighbour` | `neigh`, `n` |
| `maddress` | `maddr` |
| `rule` | (none common) |

### ip-etc(silver-lake/tech/net/in/`[ip-etc.md](http://ip-etc.md/)` から移行)
IP（Internet Protocol）はパケットを目的のホストまで届けることはできますが、IP だけで通信ができない。
ホスト名や MAC アドレスの解決をする機能や、IP によるパケット配送に問題が起きた場合の補助をする機能などが必要です。また、IP には欠けている機能もあります。
この章では、IP を補助したり拡張したりする仕組みとして、DNS、ARP、ICMP、DHCP といった機能について説明します。
## 5.1　IP だけでは通信できない
OSI 参照モデルの各層と、そこで使われる代表的なプロトコルの対応は次のとおりです。
```mermaid
flowchart LR
    subgraph OSI参照モデル
        L7["7 アプリケーション層"]
        L6["6 プレゼンテーション層"]
        L5["5 セッション層"]
        L4["4 トランスポート層"]
        L3["3 ネットワーク層"]
        L2["2 データリンク層"]
        L1["1 物理層"]
    end
    L7 -.- A["＜アプリケーション層＞<br/>TELNET, SSH, HTTP, SMTP, POP,<br/>SSL/TLS, FTP, MIME, HTML,<br/>SNMP, MIB, SIP, …"]
    L4 -.- T["＜トランスポート層＞<br/>TCP, UDP, UDP-Lite, SCTP, DCCP"]
    L3 -.- N["＜ネットワーク層＞<br/>ARP, IPv4, IPv6, ICMP, IPsec"]
    L2 -.- D["イーサネット、無線 LAN、PPP、…<br/>（ツイストペアケーブル、無線、光ファイバー、…）"]
```
第 4 章までで、IP を使って、目的のホストまでパケットが届くことは理解できたと思います。
しかし、ふだん、私たちがネットを利用するときに、IP アドレスを入力しているかといえば、そういうことはほとんどありません。
Web や電子メールを使うときには、IP アドレスではなく、Web サイトのアドレスや電子メールのアドレスを使います。これはネットワーク層ではなく、アプリケーション層で決められているからです。つまり IP パケットで通信するためには、アプリケーションで使用するアドレスから対応する IP アドレスを知る必要があります。
また、データリンクには IP アドレスは使われません▼。イーサネットなどの場合には MAC アドレスを使ってパケットを伝えます。実際に IP パケットをネットワーク上で運ぶのはデータリンクなので、送り先の MAC アドレスの情報が分かる必要があります。IP アドレスが分かっても MAC アドレスが分からなければ通信できないのです。
このように、実際の通信は、IP だけでは実現できず、IP を支えるさまざまな関連技術によって実現されるのです。
この章では IP を補助する技術について説明します。具体的には、DNS、ARP、ICMP、ICMPv6、DHCP、NAT といった機能や、IP トンネリング、IP マルチキャスト、IP エニーキャスト、品質制御（QoS）、明示的なふくそう通知、Mobile IP についても説明します。
## 5.4　ICMP（Internet Control Message Protocol）
### 5.4.1　IP を補助する ICMP
IP ネットワークを構築したときにたいせつになるのが、ネットワークが正常に動作しているかどうかの確認と、異常が発生したときのトラブルシューティング（障害対策）です。
たとえば、ネットワークを構築したときには、設定が正しいかどうかを確認する手段が必要です▼。また、ネットワークがうまく動作しない場合に、何が問題なのかを突き止める手段も必要になります。管理者の苦労を減らすためには、これらの機能が必要になるのです。
> ▼ネットワークの設定は、ケーブルの種類から、IP アドレスやサブネットマスクの設定、ルーティングテーブルの設定、DNS サーバーの設定、メールサーバーやプロキシサーバーの設定など多岐にわたるが、ICMP はこの中の少し限定された部分だけを担う。
これを実現してくれるのが ICMP です。
ICMP には、IP パケットが目的のホストまで届くかどうかを確認する機能や、何らかの原因で IP パケットが廃棄されたときにその原因を通知してくれる機能、不十分な設定をよりよい設定に変更してくれる機能などがあります。これらの機能により、ネットワークが正常かどうか、設定や機器の異常がないかを知ることができ、トラブルシューティングが楽になります▼。
たとえば IP パケットが何らかの障害によって到達できなかったときに、ICMP を使って障害の通知が行われます。図 5.9 は、ホスト A が ホスト B 宛にパケットを送信したものの、障害のためにルーター 2 がホスト B を見つけることができなかった場合の動作の例です。このときルーター 2 はホスト A に対して、ホスト B へパケットが到達しなかったことを ICMP で通知します。
> ▼ただし、この ICMP はベストエフォートの IP 上で動作するため保証はなく、また、利便性よりもセキュリティ対策を優先する環境では ICMP が利用されない場合もある。信用しすぎるのは問題がある。
この ICMP による情報の通知は IP を使って配送されます▼。このためルーター 2 から返ってくる ICMP パケットは、ルーター 1 により通常どおりの経路制御が行われ、ホスト A に中継されます。受信したホスト A は ICMP のヘッダやデータ部分を解析して、どのような障害があったのかを知ることができます。
> ▼ICMP の、見かけのパケットの形式は、TCP や UDP と同じように IP によって運ばれる。しかし、ICMP が担っている機能はトランスポート層ではなくネットワーク層の機能であり、IP の一部と考えるべきである。
ICMP には、大きく分類すると、エラー通知のためのエラーメッセージと診断を行う問い合わせメッセージの 2 種類があります（表 5.2）。
**図 5.9　ICMP 到達不能メッセージ**
```mermaid
sequenceDiagram
    participant A as ホスト A
    participant R1 as ルーター 1
    participant R2 as ルーター 2
    participant B as ホスト B（電源 OFF）
    A->>R2: ① パケット送信
    Note over R2: ② ホスト B の MAC アドレスを<br/>入手しようと ARP 発信
    R2->>B: ③ ARP リクエスト
    R2->>B: ④ ARP リクエスト（再送）※ホスト B は電源 OFF
    R2->>B: ⑤ ARP リクエスト（再送）
    Note over R2,B: ⑥ 届かず
    R2->>A: ⑦ ホスト B に到達できなかったので<br/>ICMP（Destination Unreachable）をホスト A に返す
```
> （※トポロジ・手順は概念図として再構成しています）
**表 5.2　ICMP メッセージのタイプ**
| タイプ（10 進数） | 内容 |
| --- | --- |
| 0 | エコー応答（Echo Reply） |
| 3 | 到達不能（Destination Unreachable） |
| 5 | リダイレクト（Redirect） |
| 8 | エコー要求（Echo Request） |
| 9 | ルーター広告（Router Advertisement） |
| 10 | ルーター請願（Router Solicitation） |
| 11 | 時間超過（Time Exceeded） |
| 12 | パラメータ異常（Parameter Problem） |
| 13 | タイムスタンプ応答（Timestamp） |
| 14 | タイムスタンプ要求（Timestamp Reply） |
| 42 | 拡張エコー要求（Extended Echo Request） |
| 43 | 拡張エコー応答（Extended Echo Reply） |
### 5.4.2　主な ICMP メッセージ
#### ■ ICMP 到達不能メッセージ（タイプ 3）
IP ルーターが IP データグラムを宛先に配送できない場合、送信元に対して ICMP 到達不能メッセージ（ICMP Destination Unreachable Message）を送信します。このメッセージでは、配送できなかった理由を示すようになっています（表 5.3）。
実際に到達できなかったときのエラーはコード 0 の「Network Unreachable」とコード 1 の「Host Unreachable」です。「Network Unreachable」はその IP アドレスへの経路を持っていないことを意味し、「Host Unreachable」は、そのコンピュータがネットワークに接続されていなかったことを意味します▼。また、コード 4 の「Fragmentation Needed and Don't Fragment was Set」は 4.5.3 項で説明した経路 MTU 探索で使われます。このように ICMP 到達不能メッセージにより、送信元ホストはどのような理由でデータが宛先に到達できなかったかを知ることができます。
> ▼クラス分けが廃止になったことに伴い、ICMP メッセージだけでは不足している経路制御情報を完全に特定することはできない。
**表 5.3　ICMP 到達不能メッセージ**
| コード番号 | ICMP 到達不能メッセージ |
| --- | --- |
| 0 | ネットワーク到達不能（Network Unreachable） |
| 1 | ホスト到達不能（Host Unreachable） |
| 2 | プロトコル到達不能（Protocol Unreachable） |
| 3 | ポート到達不能（Port Unreachable） |
| 4 | 分割処理が必要だが、分割禁止フラグが設定されている（Fragmentation Needed and Don't Fragment was Set） |
| 5 | ソースルートに失敗（Source Route Failed） |
| 6 | 宛先ネットワーク不明（Destination Network Unknown） |
| 7 | 宛先ホスト不明（Destination Host Unknown） |
| 8 | 送信元ホストは孤立している（Source Host Isolated） |
| 9 | 宛先ネットワークとの通信は管理上禁止（Communication with Destination Network is Administratively Prohibited） |
| 10 | 宛先ホストとの通信は管理上禁止（Communication with Destination Host is Administratively Prohibited） |
#### ■ ICMP リダイレクトメッセージ（タイプ 5）
送信元ホストが最適ではない経路を使用しているのをルーターが検知したときに、ICMP リダイレクトメッセージ（ICMP Redirect Message）をそのホストに対して送信します。これはルーターがホストよりもよい経路情報を持っている場合に動作します。
図 5.10 を見てください。ホスト A のルーティングテーブルを見ると、ルーター 2 の先にあるネットワークの経路情報がありません。ホスト A がホスト C にパケットを送るときデフォルトルートのルーター 1 に送ってしまいます。ルーター 1 はルーティングテーブルに従ってルーター 2 に転送しますが、このとき、同じパケットが同じ回線を 2 度通ることになり、むだが生じてしまいます。そこでルーター 1 からホスト A に ICMP リダイレクトメッセージが流れて、ホスト A のルーティングテーブルが更新されます。すると、その後の通信ではホスト A はホスト C 宛のパケットをルーター 2 に送るようになり、むだが減ることになります。
**図 5.10　ICMP リダイレクトメッセージ**
```mermaid
flowchart LR
    HostA["ホスト A<br/>192.168.1.1"]
    R1["ルーター 1<br/>（デフォルトルート）"]
    R2["ルーター 2<br/>192.168.2.0/24 方面"]
    HostC["ホスト C<br/>192.168.2.0/24"]
    HostA -->|"① ホスト C 宛をルーター 1 へ送信"| R1
    R1 -->|"② ルーター 2 へ転送（同じ回線を 2 度通る）"| R2
    R2 --> HostC
    R1 -.->|"③ ICMP リダイレクト：次回はルーター 2 へ"| HostA
    HostA -.->|"④ 以後はルーター 2 へ直接送信"| R2
```
> ホスト A 〜ルーター 1 〜ルーター 2 は同一セグメント上にあり、ルーター 2 のほうがホスト C への最適経路を持つ。
（※トポロジ・アドレスは概念図として再構成しています）
> ▼ICMP リダイレクトメッセージではネットワーク部の長さ（サブネットマスク）を伝えることができないため、/32 のホストルートとして経路が追加される。
> ▼「自動的に追加された情報は一定時間後に消去する」という考え方に基づき、ICMP リダイレクトメッセージによって追加された経路情報は、一定時間経過すると自動的に消去される。
ただし、このリダイレクトメッセージはトラブルの原因になるため、動作しないように設定されている場合もあります▼。
> ▼たとえば、送信ホストではなく、途中のルーターの経路制御表がおかしい場合には、この ICMP はうまく機能しない。
#### ■ ICMP 時間超過メッセージ（タイプ 11）
IP パケットには、生存時間（TTL：Time To Live）というフィールドがあります。この値は、パケットがルーターを 1 つ通過するたびに 1 ずつ減らされ▼、0 になると IP データグラムは破棄されます。このとき IP ルーターは、ICMP 時間超過メッセージ（ICMP Time Exceeded Message）のコード 0▼を送信元に送り返し、パケットが破棄されたことを通知します。
> ▼その IP パケットがルーターに 1 秒以上留まっていた場合は、さらにその留まっていた秒数を引くことになっているが、ほとんどの場合 1 ずつ減らしていく処理は行われている。
▼コード 1 は分割したパケットの再構築処理がタイムアウトしたときに送られる。
IP に生存時間が決められているのは、経路制御にトラブルが発生して経路がループしているときなど、パケットが永久にネットワークを回り続けてネットワークが麻痺した状態になるのを防ぐためです。また、パケットの到達範囲を限定したい場合には、あらかじめ TTL を小さな値にしてからパケットを送る方法も使われます。
**図 5.11　ICMP 時間超過メッセージ**
```mermaid
flowchart LR
    HostA["ホスト A"] --> R1["ルーター 1"]
    R1 --> R2["ルーター 2"]
    R2 --> R3["ルーター …"]
    R3 -.->|"経路制御表の異常で<br/>経路にループが発生"| R1
    R3 -->|"TTL が 0 になると<br/>ICMP Time Exceeded を返す"| HostA
```
> ルーターの経路制御表に異常があると経路にループが発生する。TTL が 0 になるとパケットは破棄され、ICMP 時間超過メッセージが送信元に返される。
（※トポロジは概念図として再構成しています）
#### ■ 便利な traceroute
ICMP 時間超過メッセージをうまく応用したアプリケーションに traceroute▼があります。これは、プログラムを実行したホストから特定の宛先のホストに到達するまでに、どのようなルーターを通過するかを表示してくれるプログラムです。仕組みは、IP の生存時間を 1 から順番に増やしながら UDP パケットを送信し、ICMP 時間超過メッセージを無理矢理返させるものです。そして、通過するルーターの IP アドレスを 1 つずつ知ることができます。これは、障害の発生時などに特に威力を発揮するプログラムで、UNIX の場合には「traceroute 宛先」と入力することで実行できます▼。
> ▼UNIX、macOS の場合。Windows では、tracert というコマンドになっている。
traceroute のオリジナルのソースプログラムは次のところから配布されています。
```javascript
https://ee.lbl.gov/
```
#### ■ ICMP エコーメッセージ（タイプ 0、8）
通信したいホストやルーターなどに IP パケットが到達するかどうかを確認したいときに利用されます。相手先ホストに対して ICMP エコー要求メッセージ（ICMP Echo Request Message、タイプ 8）を送信し、相手先ホストから ICMP エコー応答メッセージ（ICMP Echo Reply Message、タイプ 0）が返ってくれば到達可能です。ping コマンド▼はこのメッセージを使用しています。
> ▼ping（Packet InterNetwork Groper）
相手先ホストへの到達可能性を調べるコマンド。Windows や UNIX の場合、ping コマンドを使うには、コマンドプロンプトやターミナルから「ping ホスト名」や「ping IP アドレス」と入力する。
**図 5.12　ICMP エコーメッセージ**
```mermaid
sequenceDiagram
    participant A as ホスト A
    participant Net as ルーター 1 〜 2 〜 3
    participant B as ホスト B
    A->>B: ① ICMP Echo Request
    B->>A: ② ICMP Echo Reply
    Note over A,B: Reply が返ってくれば OK
```
#### ■ ICMP ルーター探索メッセージ（タイプ 9、10）
自分がつながっているネットワークのルーターを見つけたいときに利用されます。ホストが ICMP ルーター請願メッセージ（Router Solicitation、タイプ 10）を送信すると、ルーターは ICMP ルーター広告メッセージ（Router Advertisement、タイプ 9）を返します。
#### ■ ICMP 拡張エコーメッセージ（タイプ 42、43）
ping で使われる ICMP エコーメッセージ（タイプ 0、8）よりも便利な機能を実現するために、ICMP 拡張エコーメッセージ（タイプ 42、43）が定義されました▼。
> ▼RFC8335
ICMP エコーメッセージは、パケットの送信元ノードと宛先ノード（ネットワークインタフェース）で双方向の疎通確認を行うものでした。これに対して、ICMP 拡張エコーメッセージは次のことを可能にします。
1. パケットの宛先ノードの、別のインタフェースの状態を確認
1. パケットの宛先ノードから、別のノードに通信可能か確認
1 は、複数のネットワークインタフェースが接続された機器の管理に役立ちます。指定した別のインタフェースが IPv4 で通信可能か、IPv6 で通信可能かを調べることもできます。
2 は、問い合わせたその機器の ARP テーブル（5.3.2 項参照）や近隣キャッシュ（5.4.3 項参照）の状態から、指定した別のノードと通信可能かどうかを知らせてくれます。
これは、ネットワーク管理をする上で役立つ仕組みです。その機器にログインして管理コマンドを入力しないとわからないような情報を、ログインせずに得ることができるからです▼。
> ▼無差別に利用できるようにするとセキュリティ上の問題を発生させるため、送信元 IP アドレスの制限などが行われる。
### 5.4.3　ICMPv6
#### ■ ICMPv6 の役割
IPv4 の ICMP は IPv4 を補助する役割しか持たず、仮に ICMP がなくても IP で通信することができました。しかし IPv6 となると、ICMP の役割が非常に大きくなり、ICMPv6 がなければ IPv6 による通信ができなくなります。
特に IPv6 では、IP アドレスから MAC アドレスを調べるプロトコルが ARP から ICMP の近隣探索メッセージ（Neighbor Discovery）に変更されます。この近隣探索メッセージは IPv4 の ARP と ICMP リダイレクト、ICMP ルーター選択メッセージなどの機能を組み合わせたものになり、さらに IP アドレスの自動設定などの機能も提供します▼。
> ▼ICMPv6 では、DNS サーバーを通知する機能がないため、実際には DHCPv6 と組み合わせて使う必要がある。
ICMPv6 では、ICMP を大きく 2 つに分類しています。エラーメッセージと情報メッセージです。タイプ 0〜127 までがエラーメッセージで、タイプ 128〜255 までが情報メッセージになっています。
**表 5.4　ICMPv6 エラーメッセージ**
| タイプ（10 進数） | 内容 |
| --- | --- |
| 1 | 終点到達不能（Destination Unreachable） |
| 2 | パケット過大（Packet Too Big） |
| 3 | 時間超過（Time Exceeded） |
| 4 | パラメータ問題（Parameter Problem） |
0〜127 までのエラーメッセージは、IP パケットが宛先ホストまで到達しなかった場合に、エラーが発生したホストやルーターによって送信されます。また、タイプ 133〜137 までを近隣探索メッセージと呼び、ほかのメッセージと区別しています。
**表 5.5　ICMPv6 情報メッセージ**
| タイプ（10 進数） | 内容 |
| --- | --- |
| 128 | エコー要求メッセージ（Echo Request） |
| 129 | エコー応答メッセージ（Echo Reply） |
| 130 | マルチキャストリスナー問い合わせ（Multicast Listener Query） |
| 131 | マルチキャストリスナー報告（Multicast Listener Report） |
| 132 | マルチキャストリスナー終了（Multicast Listener Done） |
| 133 | ルーター要請メッセージ（Router Solicitation） |
| 134 | ルーター告知メッセージ（Router Advertisement） |
| 135 | 近隣要請メッセージ（Neighbor Solicitation） |
| 136 | 近隣告知メッセージ（Neighbor Advertisement） |
| 137 | リダイレクトメッセージ（Redirect Message） |
| 138 | ルーターリナンバリング（Router Renumbering） |
| 141 | 逆近隣探索要請メッセージ（Inverse Neighbor Discovery Solicitation） |
| 142 | 逆近隣探索告知メッセージ（Inverse Neighbor Discovery Advertisement） |
| 143 | バージョン 2 マルチキャストリスナー報告（Version 2 Multicast Listener Report） |
| 144 | ホームエージェントアドレス検出要求メッセージ（Home Agent Address Discovery Request Message） |
| 145 | ホームエージェントアドレス検出応答メッセージ（Home Agent Address Discovery Reply Message） |
| 146 | モバイルプレフィックス要請（Mobile Prefix Solicitation） |
| 147 | モバイルプレフィックス告知（Mobile Prefix Advertisement） |
| 148 | 認証パス要請メッセージ（Certification Path Solicitation Message） |
| 149 | 認証パス広告メッセージ（Certification Path Advertisement Message） |
| 151 | マルチキャストルーター告知（Multicast Router Advertisement） |
| 152 | マルチキャストルーター要請（Multicast Router Solicitation） |
| 153 | マルチキャストルーターの終了（Multicast Router Termination） |
| 154 | FMIPv6 メッセージ（FMIPv6 Messages） |
| 155 | RPL 制御メッセージ（RPL Control Message） |
| 157 | 重複アドレス要求（Duplicate Address Request） |
| 158 | アドレス重複確認（Duplicate Address Confirmation） |
| 159 | MPL 制御メッセージ（MPL Control Message） |
| 160 | 拡張エコー送信（Extended Echo Request） |
| 161 | 拡張エコー要求（Extended Echo Reply） |
#### ■ 近隣探索
ICMPv6 ではタイプ 133〜137 までのメッセージを近隣探索メッセージと呼びます。この近隣探索メッセージは、IPv6 による通信で重要な役割を担います。IPv6 アドレスと MAC アドレスの対応関係を調べるときには、近隣要請メッセージで MAC アドレスを問い合わせ、近隣告知メッセージで MAC アドレスを通知してもらいます▼。近隣要請メッセージは、IPv6 のマルチキャストアドレスを使用して▼送信されます。
> ▼IPv4 アドレスと MAC アドレスの対応を調べるのに ARP が使われる場合、MAC アドレスを一時的に記憶する領域を ARP では「ARP テーブル」、近隣探索では「近隣キャッシュ」と呼ぶ。
▼IPv4 で使われている ARP はブロードキャストを使用するため、IPv6 にも対応していないノードにもパケットを処理する必要が生じる。
**図 5.13　IPv6 での MAC アドレスの問い合わせ**
```mermaid
flowchart LR
    HostA["ホスト A"]
    HostB["ホスト B"]
    HostC["ホスト C<br/>（IPv6 RFC 対応）"]
    HostD["ホスト D"]
    R["IPv6 ルーター"]
    HostA -->|"① ホスト D を対象とした近隣要請メッセージを<br/>マルチキャストで送り、ホスト D の MAC アドレスを問い合わせる"| HostD
    HostB -.- HostC
    HostC -.- HostD
    HostD -.- R
```
> 近隣要請メッセージをマルチキャストで送り、対象ノード（ホスト D）の MAC アドレスを問い合わせる。
（※トポロジは概念図として再構成しています）
また IPv6 ではプラグ＆プレイ機能を実現するため、DHCP サーバーがない環境でも IP アドレスを自動設定することができます。ルーターがないネットワークならば、MAC アドレスを使ってリンクローカルユニキャストアドレス（4.6.6 項）を作成します。ルーターがある環境ならば、ルーターから IPv6 アドレスの上位ビットの情報を取得し、下位ビットには MAC アドレスを設定します。これは、ルーター要請メッセージとルーター告知メッセージを使用して行われます。
**図 5.14　IP アドレスの自動設定**
```mermaid
sequenceDiagram
    participant H as ホスト（A〜D）
    participant R as IPv6 ルーター
    H->>R: ① ルーター要請メッセージで IP アドレスの上位ビットを要求
    R->>H: ② ルーター告知メッセージで IP アドレスの上位ビットを取得
    Note over H: 下位ビットには自分の MAC アドレスを設定して<br/>IPv6 アドレスを自動生成
```
> ルーター要請／ルーター告知メッセージによって IPv6 アドレスの上位ビット（プレフィックス）を取得し、下位ビットに MAC アドレスを設定して自動構成する。
（※トポロジは概念図として再構成しています）
## 5.6　NAT（Network Address Translator）
### 5.6.1　NAT とは
NAT（Network Address Translator）▼は、ローカルなネットワークでプライベート IP アドレスを使用し、インターネットへ接続するときにグローバル IP アドレスへ変換する技術として開発されました。さらに、アドレスだけでなく TCP や UDP のポート番号も付け替える NAPT（Network Address Ports Translator）が登場したことで、1 つのグローバル IP アドレスで複数のホスト間の通信が可能になりました▼。具体的には、図 5.18 や図 5.19 に示すような構成で、モバイルルーターやスマートフォンのテザリング（インターネット共有）も、この節で説明する NAPT になっています。
> ▼「ナット」と発音する。
▼「ナプト」「ナプティー」と発音する。
▼NAPT のことを IP マスカレード、Multi NAT と呼ぶこともあるが、現在は単に NAT といっても NAPT のことを指すのが普通。
NAT（NAPT）は、基本的にはアドレスが枯渇している IPv4 のために生まれた技術です。ただし IPv6 でもセキュリティの向上のために NAT が利用されたり、IPv6 と IPv4 の間で相互通信をしたりするための技術▼として利用されます。
> ▼5.6.3 項を参照。
### 5.6.2　NAT の仕組み
図 5.18 の環境で、10.0.0.10 のホストが 163.221.120.9 と通信する場合について考えましょう。NAT を利用すると、途中の NAT ルーターで送信元 IP アドレス（10.0.0.10）がグローバル IP アドレス（202.244.174.37）に変換されてから転送されます。逆に、163.221.120.9 からパケットが送られてきたときは、宛先 IP アドレス（202.244.174.37）がプライベート IP アドレス（10.0.0.10）に変換されてから転送されます。
> ▼TCP や UDP では、IP ヘッダの中の IP アドレスを含めたチェックサムを計算するため、IP アドレスを変えると TCP や UDP のヘッダの変更も必要になる。
**図 5.18　NAT（Network Address Translator）**
```mermaid
flowchart LR
    subgraph priv["プライベート IP アドレスの世界"]
        A["クライアント A<br/>10.0.0.10"]
        B["クライアント B"]
        C["クライアント C"]
    end
    NAT["NAT ルーター<br/>変換：10.0.0.10 ⇔ 202.244.174.37"]
    subgraph glob["グローバル IP アドレスの世界"]
        Net["インターネット"]
        Srv["163.221.120.9"]
    end
    A --- NAT
    B --- NAT
    C --- NAT
    NAT --- Net --- Srv
```
> LAN にプライベート IP アドレスを設定し、外部と通信するときに NAT でグローバル IP アドレスに変換する。
（※トポロジ・アドレスは概念図として再構成しています）
**図 5.19　NAPT（Network Address Port Translator）**
```mermaid
flowchart LR
    subgraph priv["プライベート IP アドレスの世界"]
        A["クライアント A<br/>10.0.0.10"]
        B["クライアント B<br/>10.0.0.11"]
        C["クライアント C<br/>10.0.0.12"]
    end
    NAPT["NAPT ルーター<br/>202.244.174.37<br/><br/>変換テーブル<br/>10.0.0.10:1025 ⇔ 202.244.174.37:1025<br/>10.0.0.11:1025 ⇔ 202.244.174.37:1026"]
    Srv["163.221.120.9:80"]
    A --- NAPT
    B --- NAPT
    C --- NAPT
    NAPT --- Srv
```
> ポート番号も含めて変換することで、1 つのグローバル IP アドレスで複数ホストの通信を識別できる。
（※トポロジ・アドレスは概念図として再構成しています）
NAT（NAPT）対応ルーターの内部ではアドレス変換のためのテーブルが自動的に作られます▼。10.0.0.10 から 163.221.120.9 に向けて最初にパケットが送られたときに変換テーブルが作られ、それに対応した処理が行われます。
> ▼固定的に作ることも可能。
IP アドレスを変換するだけでは、プライベートネットワーク内の多数のホストから通信が行われる場合には、変換先のグローバル IP アドレスが不足するように思うかもしれません。これは、図 5.19 のようにポート番号も含めて変換処理を行う NAPT を使うと解消されます。
詳しくは第 6 章で説明しますが、TCP や UDP を利用した通信の場合、宛先 IP アドレス、送信元 IP アドレス、宛先ポート番号、送信元ポート番号、TCP による通信か UDP による通信かを表すプロトコル番号の 5 つの識別子が同じでなければ同一の通信とはみなされません。これを利用したのが NAPT です。
図 5.19 では、163.221.120.9 のホストのポート 80 番に、10.0.0.10 と 10.0.0.11 の 2 つのホストから送信元ポート番号が同じ 1025 番で接続しています。IP アドレスをグローバル IP アドレスに変換しただけでは識別に必要な数字がすべて同じになってしまいます。このとき 10.0.0.11 の送信元ポート番号 1025 を 1026 に変えると通信を識別できるようになります。図 5.19 のようなテーブルが NAPT 対応ルーターに作られていれば、IP パケットを送受信したときに正しく変換することができ、クライアント A、B とサーバーとの間で同時に通信できるようになります。
このような変換テーブルは NAPT 対応ルーターによって自動的に更新されます。たとえば TCP の場合には、TCP のコネクション確立を意味する SYN パケットが流れたときにテーブルが作られ、FIN パケットが流れてその確認応答が流れた後でテーブルから消去されます▼。なお、単に NAT といえば NAPT のことを意味しますが、ポートを変換せず、IP アドレスだけを変換するときにはベーシック NAT と呼ばれます。
> ▼UDP の場合には通信するアプリケーションごとに通信開始と終了の合図が異なるため、変換テーブルを作成するのは容易ではない。
### 5.6.3　NAT64/DNS64
現在の多くのインターネットサービスは IPv4 で提供されています。IPv4 で提供されているサービスを IPv6 から利用できないとなると、IPv6 環境を構築するメリットが小さくなってしまいます。
これを解決するために考えられた仕組みの 1 つが NAT64/DNS64 です。NAT64/DNS64 では図 5.20 のように DNS と NAT が連携して動作することで、IPv6 環境から IPv4 環境への通信を実現します。
まず IPv6 ホストは DNS で問い合わせをします。これに対して DNS64 サーバーは IPv4 アドレスが埋め込まれた IP アドレスを返します▼。
> ▼DNS64 では、64:ff9b:: で始まる IPv6 アドレスの下位 4 バイトに IPv4 アドレスが埋め込まれる。
そのアドレスに IPv6 パケットを送ると、NAT64 が通信相手の IPv4 アドレスを認識し、IPv6 ヘッダと IPv4 ヘッダを付け替えてくれます▼。これにより、IPv6 しか設定されていないホストでも、IPv4 の環境と通信できるようになります。
> ▼帰りのパケットが正しく処理できるように変換テーブルに記録される。
**図 5.20　NAT64/DNS64**
```mermaid
flowchart LR
    subgraph v6["IPv6 アドレスの世界"]
        A["クライアント A<br/>FD01:0:…"]
    end
    GW["NAT64/DNS64 サーバー<br/>DNS64 で IPv4 アドレスを埋め込んだ<br/>IPv6 アドレス：64:ff9b::cb35:7809"]
    subgraph v4["IPv4 アドレスの世界"]
        Net["インターネット"]
        Srv["163.221.120.9"]
    end
    A --- GW
    GW --- Net --- Srv
```
> DNS64 が IPv4 アドレスを埋め込んだ IPv6 アドレスを返し、NAT64 が IPv6 ヘッダと IPv4 ヘッダを付け替えることで IPv6→IPv4 の通信を実現する。
（※トポロジ・アドレスは概念図として再構成しています）
### 5.6.4　CGN（Carrier Grade NAT）
CGN▼は ISP レベルで NAT を行う技術です。CGN を使わない場合には、ISP は顧客に対してグローバル IPv4 アドレスを少なくとも 1 つずつ割り当てる必要があります▼。しかし、インターネットの爆発的な普及による IPv4 アドレスの枯渇によりこれができなくなっています。
> ▼LSN（Large Scale NAT）と呼ばれることもある。
▼具体的には、顧客の構内に設置する装置に対してグローバル IPv4 アドレスを 1 つずつ割り当てる。この装置を CPE（Customer Premises Equipment）と呼ぶ。図 5.21 の場合にはブロードバンドルーター（NAT）がこの CPE になる。
そこで図 5.21 のような CGN が登場しました。CGN を使う場合、ISP は顧客に対してグローバル IPv4 アドレスを配布せず、プライベート IPv4 アドレスを配布します▼。そして顧客がインターネットと通信するときには、次の変換が行われます。
> ▼CPE に対してプライベート IPv4 アドレスを配布する。
| 変換段階 | 変換内容 |
| --- | --- |
| 1. 各装置の NAT | 各装置でのプライベート IPv4 アドレス ⇔ 各装置に配布したプライベート IP アドレス |
| 2. ISP の CGN 装置 | ISP が各装置に配布したプライベート IP アドレス ⇔ グローバル IP アドレス |
これにより、CGN 装置に割り当てた少数のグローバル IPv4 アドレスを多数の顧客で共有することができ、IPv4 アドレスの枯渇問題を和らげることができます。
**図 5.21　CGN**
```mermaid
flowchart TB
    Net["インターネット<br/>203.0.113.1"]
    CGN["CGN 装置<br/>グローバル：203.0.113.1<br/>プライベート（1 段目）：10.0.0.1 …"]
    Net --- CGN
    CGN --- H["家庭<br/>ブロードバンドルーター（NAT）<br/>10.0.0.10"]
    CGN --- O["会社<br/>ブロードバンドルーター（NAT）<br/>10.0.16.1"]
    CGN --- S["学校<br/>ブロードバンドルーター（NAT）<br/>10.0.16.1"]
    H --- h1["端末<br/>192.168.0.x"]
    O --- o1["端末<br/>192.168.0.x"]
    S --- s1["端末<br/>192.168.0.x"]
```
> 1 段目のプライベート IP アドレスは ISP が各組織（CPE）に配布し、2 段目のプライベート IP アドレスは各組織が内部で使用する。NAT を 2 段階で使用する。
（※トポロジ・アドレスは概念図として再構成しています）
ただし、CGN を使うと、通常の NAT よりもトラブルが増える可能性があります。NAT を 2 段階で使用するからです。
たとえば、特定の顧客が宛先の IP アドレスや、TCP や UDP のポート番号を変えながら次々に通信を行うと、CGN 装置の中に NAT 変換テーブルが大量に作られてしまいます。そうすると、CGN 装置で使用できるポート番号が枯渇し、他の顧客が通信できなくなってしまう恐れがあります▼。これを防ぐためには、管理者が CGN 装置のリソース割り当ての状況などを確認して、顧客ごとに使用できる通信相手やポート番号の上限数などの設定について調整しながら、公平な通信環境を提供する必要があります。
> ▼悪意はなくても、ウイルスなどに感染した場合に起きる可能性がある。
### 5.6.5　NAT の問題点
NAT（NAPT）には変換テーブルがあるため、次のような制限が発生します。
- NAT の外側から内部のサーバーに接続することはできない▼。
- 変換テーブルの作成や変換処理のオーバーヘッドが生じる。
- 通信中に NAT が異常動作して再起動したときには、すべての TCP コネクションがリセットされる。
- NAT を 2 台用意して故障時に切り替えるようにしても、TCP コネクションは必ず切れる。
> ▼指定したポート番号の内部へアクセスできるように設定できるが、所有しているグローバル IP アドレスの数と同じ台数分しか設定できない。
### 5.6.6　NAT の問題点の解決と NAT 越え
NAT の問題点を解決する方法は主に 2 つあります。
1 つは IPv6 を使う方法です。IPv6 を使えば、利用できる IP アドレスの数が膨大になるので、会社や家庭内のすべての機器にグローバル IP アドレスを割り振ることができます▼。アドレス不足の問題が解決するため、NAT を使う必要がなくなります。
> ▼ただし、自分だけでなく通信相手も IPv6 を使わなくては意味がない。
もう 1 つは、NAT がある環境を前提にしてアプリケーションを作成することにより、NAT があってもユーザーにそれを意識することなく通信できるようにする方法です。NAT の内側（プライベート IP アドレス側）のホストで動かしているアプリケーションが、NAT の変換テーブルを作成するために、ダミーのパケットを NAT の外側（グローバル IP アドレス側）に向かって送信します。NAT はダミーのパケットとは分からずに、そのパケットのヘッダを書き換えて変換テーブルを作成します。このときに適切な形に変換テーブルが作成できると、NAT の外側のホストが NAT の内側のホストに接続できるようになります。この方法を使うと、別々のネットワークにある NAT の内側のホスト同士の間でも通信できるようになります。また、アプリケーションが NAT ルーターと通信して NAT テーブルを作成したり、NAT ルーターに付けられているグローバル IP アドレスをアプリケーションに伝えたりする方法もあります▼。
> ▼Microsoft 社が提唱した UPnP（Universal Plug and Play）という仕組みが利用される。
このようにして、NAT があっても NAT の外側と内部が通信できるようにすることを「NAT 越え（NAT traversal）」と呼びます。これにより、NAT の「外側から内側のサーバーに接続することはできない」という問題点の一部を解決できます。この方法は既存の IPv4 との互換性が高く、IPv6 に移行しなくてもすみます。利用者にとってはメリットが大きいことから NAT と親和性の高いアプリケーションが増えています▼。
> ▼これにより、IPv4 の寿命が延びて、IPv6 への移行が遅くなった側面もある。
しかし、NAT フレンドリーなアプリケーションには問題点もあります。仕組みが複雑になるため、アプリケーションを作成するのに手間がかかったり、アプリケーションを作成した人が想定していない環境では動作しなかったり、トラブルが起きたときに原因を特定するのが難しかったりする点です▼。
> ▼NAT をなくすと、システムが単純になるため、システムを開発する人にとっては大きなメリットがあるが、単なる利用者にとっては特別な変化はあまりない。これに対して、NAT 越えのようにシステムを複雑にすると、システムを開発・設計・運用する人にとっては、よりたいへんになるといえる。
## 5.7　IP トンネリング
図 5.22 のようなネットワークがあったとします。ネットワーク A、B で IPv4 が使われていて、その間のネットワーク C が IPv6 しかサポートしていない場合です。そのままではネットワーク A からネットワーク B に IPv4 で通信することはできません。このようなときに IP トンネリングが使われます。IPv6 しかサポートしていないネットワーク C を介してネットワーク A、B 間で IPv4 を使った通信ができるようになります。
**図 5.22　IPv6 ネットワークをはさんだ 2 つの IPv4 ネットワーク**
```mermaid
flowchart LR
    A["IPv4<br/>ネットワーク A"] --- C["IPv6<br/>ネットワーク C"] --- B["IPv4<br/>ネットワーク B"]
```
> 中央のネットワーク C は IPv6 のみをサポートする（本文の記述に合わせて中央を IPv6 として再構成しています）。
図 5.23 を見てください。IP トンネリングでは、ネットワーク A や B で流れている IPv4 パケット全体を 1 つのデータとして扱い、それに IPv6 ヘッダを付けることでネットワーク C を通過できるようにします。ネットワーク C をトンネルのように通り抜けることで、ネットワーク A と B の間の通信が可能になります。
通常、IP ヘッダの次には TCP や UDP などの上位層のヘッダが続きます。しかし、「IPv4 ヘッダの次に IPv4 ヘッダ」や「IPv6 ヘッダの次に IPv6 ヘッダ」「IPv6 ヘッダの次に IPv4 ヘッダ」が続くような利用法が増えています。このようにネットワーク層のヘッダの次にまたネットワーク層（や下位層）のヘッダが続く通信方法が「IP トンネリング▼」です。9.4.1 項で説明する VPN でもトンネリングの技術が利用されています。
トンネリングを使用すると、追加されるヘッダの分だけ MTU が小さくなります。4.5 節で説明した IP 分割処理を利用すれば、大きな IP パケットでも正しく中継することができます。この場合、トンネルの入口で分割処理を行い、出口で再構築処理を行います。ただし、分割処理を避けるために、トンネルするネットワークでは、ジャンボフレームの利用などにより MTU を大きくすることも行われます。
**図 5.23　IP トンネリングで流れるパケットの様子**
```javascript
トンネルされる IP パケット
┌────────┬──────────┬──────────┬──────────────────┐
│  データ  │ TCP ヘッダ │  IP ヘッダ │  IPv6 ヘッダ        │
└────────┴──────────┴──────────┴──────────────────┘
                                  IPv6 ヘッダ
                                  「次のヘッダは IPv6」
                                  「次のヘッダは IPv4」

IPv4 ネットワーク A → IPv6 ネットワーク C（トンネル） → IPv4 ネットワーク B
```
IPv4、IPv6 の 2 つのプロトコルに対応したネットワークを構築しようとすると大きな手間がかかります▼。この場合にトンネリングを使うと運用管理が楽になることがあります。バックボーンは IPv6 または IPv4 パケットだけを転送し、対応していないルーターはトンネリングを使って通過できるようにするので、これにより、片方のプロトコルのみに対応すればよくなり、管理や運用の手間が軽減され▼、設備投資も低く抑えることができます。
> ▼ルーティングテーブルが単純に 2 倍になり、IP アドレスの管理もたいへんになる。両方のプロトコルに対応した機器を使えばよいかというとそうではなく、セキュリティ対策も含め、管理運用コストは増大する。
▼トンネルの設定を誤ると、パケットが無限ループするなど、大きなトラブルが発生することがある。設定をするときには慎重に行う必要がある。
IP トンネリングは、次のような場面で利用されます。
- Mobile IP
- マルチキャストパケットの中継
- IPv4 ネットワークで IPv6 パケットを送る（6to4▼）
- IPv6 ネットワークで IPv4 パケットを送る
- データリンクフレームを IP パケットで送る（L2TP▼）
> ▼6to4
IPv4 パケットで IPv6 パケットをカプセル化する方式。IPv6 アドレスには、6to4 ネットワークの入口にあるグローバル 6to4 ルーターの IPv4 アドレスを埋め込む。
▼L2TP（Layer 2 Tunneling Protocol）
データリンクの PPP パケットを、IP パケットに格納して転送する技術。
図 5.24 は IP トンネリングを利用してマルチキャストパケットを転送する例です。一般的な環境ではルーターがマルチキャストパケットの経路制御に対応していないため、マルチキャストパケットがルーターを越えて広がることはありません。このような環境でも、トンネリングを使うことによってルーターを通過するパケットを通常のユニキャストパケットにできるため、遠く離れたリンクまでマルチキャストパケットを送信することができます。
**図 5.24　マルチキャストトンネリングの例**
```mermaid
flowchart LR
    M1["マルチキャスト<br/>パケット"] -->|"トンネリングのための<br/>IP ヘッダを追加"| T1["トンネル入口"]
    T1 -->|"ユニキャストパケット<br/>（トンネルの部分）"| T2["トンネル出口"]
    T2 -->|"トンネリングのための<br/>IP ヘッダを削除"| M2["マルチキャスト<br/>パケット"]
```
> ルーターを越えられないマルチキャストパケットを、トンネル区間ではユニキャストパケットに変換して中継する。
（※トポロジは概念図として再構成しています）
## 5.8　その他の IP 関連技術
### 5.8.1　VRRP（Virtual Router Redundancy Protocol）
ユーザーが利用するスマートフォンやコンピュータでは、デフォルトルーター（デフォルトゲートウェイ）を経由して社内 LAN やインターネットを利用する環境が一般的です。このとき、デフォルトルーターが故障するとたいへんなことになります。社内 LAN から見て、デフォルトルーターの先の回線が冗長化されていても、デフォルトルーターの出口のルーターが故障したら何もできないことになります▼。故障以外でも、メンテナンスのためにデフォルトルーターの電源を切ったり、再起動したりしなければならないこともあるでしょう。一時的であってもネットワークが使えないと困る場合には VRRP が使われることがあります。
> ▼冗長化
複数のシステムや回線を用意して、耐障害性を高めること。用意したシステムや回線を運用系と待機系に分け、平常時は運用系を使用して、障害発生時には待機系に切り替える。障害が発生しない限り、待機系はただ待っているだけになる。
> ▼第 7 章で説明するルーティングプロトコルを使用しても対応できる。しかしユーザーが利用するスマートフォンやパソコンでルーティングプロトコルを使用する運用は稀で、多くの場合はデフォルトルートを DHCP などで設定する。
VRRP は、図 5.25 のように複数のルーターによる冗長化によって耐障害性を高める仕組みです。
VRRP では複数のルーターを 1 つのグループにまとめて運用します。その中の 1 つがマスタールーターになり、別のルーターがバックアップルーター▼になります。平常時はマスタールーターがデフォルトルーターになります。それが故障した場合にはバックアップルーターを使って通信を行います。
> ▼複数のバックアップルーターを用意する場合には切り替わる優先順位を決めて運用する。
**図 5.25　VRRP の動作**
```mermaid
flowchart TB
    subgraph normal["平常時"]
        Net1["社内 LAN／インターネット"]
        M1["マスタールーター<br/>IP 192.168.0.1<br/>MAC 00:00:5E:00:01:0A"]
        B1["バックアップルーター"]
        Net1 --- M1
        Net1 --- B1
        M1 -->|"定期的にマルチキャストで<br/>VRRP パケットを通知"| B1
        M1 --- SW1["スイッチ"] --- H1["ホスト A／B／C"]
    end
    subgraph fail["マスタールーターに障害発生"]
        Net2["社内 LAN／インターネット"]
        M2["マスタールーター（故障 ✕）"]
        B2["バックアップルーター<br/>IP 192.168.0.1<br/>MAC 00:00:5E:00:01:0A を引き継ぐ"]
        Net2 --- M2
        Net2 --- B2
        B2 -->|"① GARP パケットで MAC アドレステーブルを更新"| SW2["スイッチ"]
        SW2 --- H2["ホスト A／B／C"]
    end
```
> マスタールーターが故障すると、バックアップルーターが同じ仮想 IP・仮想 MAC アドレスを引き継ぎ、GARP でスイッチの学習テーブルを更新して経路を切り替える。
（※トポロジ・アドレスは概念図として再構成しています）
平常時は、マスタールーターは定期的（デフォルトでは 1 秒間隔）に VRRP パケットをマルチキャスト▼を使って送ります。バックアップルーターが 3 回分（デフォルトでは 3 秒間）の VRRP パケットを受け取れなかったときにマスタールーターに障害が発生したと判断して、バックアップルーターの 1 つがデフォルトルーターに切り替わります。
> ▼IPv4 では 224.0.0.18、IPv6 では ff02::12 が使われます。
イーサネットの場合、実際のパケット転送は MAC アドレスを使って行われます。マスタールーターからバックアップルーターに切り替わるとき、MAC アドレスはそのまま引き継ぎます。これを実現するために、VRRP ではルーターの NIC に付いている MAC アドレスではなく、VRRP 専用の仮想ルーター MAC アドレス▼を使います。ルーターが変更されるときには、この仮想 MAC アドレスを引き継ぐことになります。このときバックアップルーターは、自分のところにパケットを誘導するために GARP パケットを流します▼。
> ▼IPv4 は 00:00:5E:00:01、IPv6 は 00:00:5E:00:02 で始まる 6 バイトの MAC アドレスで、最後の 1 バイトは VRRP ID を意味し、同じグループでは同じ値を使う。同じセグメントで異なる VRRP グループを作ることができる。
▼途中のスイッチングハブの MAC アドレス学習テーブルを更新しないとパケットがバックアップルーターに届かない。このため、ルーターが変更されるときには 5.3.5 項で説明した GARP を使ってスイッチングハブの MAC アドレステーブルを更新している。
デフォルトルートの IP アドレスと MAC アドレスの両方を引き継げるようにするために、個々のルーターの NIC にはデフォルトルートとは異なる IP アドレスを設定し、デフォルトルートにはバーチャル IP アドレスを設定します。このバーチャル IP アドレスと仮想ルーター MAC アドレスを引き継ぐことで、故障時にデフォルトルートの変更なしにバックアップルーターへ切り替えることが可能になるのです。
### 5.8.2　IP マルチキャスト関連技術
マルチキャストの通信は主に UDP を使って行われます。TCP を使うことはできません。コネクションレスなので、通信相手を特定せずにパケットを送ることができます。このためマルチキャストによる通信では、受信者がいるかどうかの確認が重要になります。受信者がいないのに、そのネットワークに対してマルチキャストパケットを送り続けるのはむだになるからです。
受信者がいるかどうかの通知には、IPv4 では IGMP▼、IPv6 では ICMPv6▼の機能の 1 つである MLD▼が使われます。その仕組みを図 5.26 に示します。
> ▼Internet Group Management Protocol
▼ICMPv6 については 5.4.3 項を参照。
▼Multicast Listener Discovery、マルチキャストリスナー探索。ICMPv6 のタイプ 130、131、132。
IGMP（MLD）には主に 2 つの役割があります。
1. ルーターにマルチキャストを受信したいと伝える（受信したいマルチキャストアドレスを通知）。
1. スイッチングハブに受信したいマルチキャストアドレスを通知。
ルーターは 1 により、マルチキャストを受信したいホストがいることを知ります。それを知ったルーターは、この情報をほかのルーターにも伝え、マルチキャストパケットが送られてくるようにします。マルチキャストパケットの流れ道を決めるときには、PIM-SM、PIM-DM、DVMRP、DOSPF といったマルチキャスト用のルーティングプロトコルが利用されます▼。
> ▼ユニキャスト用のルーティングプロトコルについては第 7 章で解説する。
2 は、IGMP（MLD）スヌーピングといいます。通常のスイッチングハブはユニキャストアドレスを学習できますが、マルチキャストフレーム▼はフィルタリングされず、ブロードキャストと同様にすべてのポートにコピーされてしまいます。これではネットワークの負荷が高くなってしまいます。特に、マルチキャストを高画質ビデオ放送で使用する場合に大きな問題になります。
> ▼通常のスイッチングハブは送信元 MAC アドレスを学習するが、マルチキャストアドレスは送信元には使われないので学習できない。
▼宛先 MAC アドレスがマルチキャストになっているフレームのことで、図 3.5（←）でいえばビット 1 が 1 になっている。
この問題を解決するのが 2 の IGMP（MLD）スヌーピングです。IGMP（MLD）スヌーピングに対応したスイッチングハブは、マルチキャストフレームのフィルタリングが可能になり、ネットワークの負荷を下げることができます。
IGMP（MLD）スヌーピングでは、スイッチングハブが通過する IGMP（MLD）パケットを覗き見します▼。そしてその IGMP（MLD）パケットの情報から、どのポートにどのアドレスのマルチキャストフレームを送ればよいかを知り、無関係なポートにはマルチキャストフレームを流さないようにします。これにより、マルチキャスト通信をしていないポートの負荷を下げることができるようになります。
> ▼IGMP パケットはデータリンク層のパケットではなく、ネットワーク層の IP（IPv6）パケットが運ぶ。IGMP（MLD）スヌーピングを行うスイッチングハブは、データリンク層だけではなくネットワーク層の IP（IPv6）パケットを理解し、さらに IGMP（MLD）パケットを理解する必要がある。各層の役割を越えてパケットを覗き見るため、スヌーピング（snooping、こそこそ詮索すること）という名前が付いている。
**図 5.26　IGMP（MLD）によるマルチキャストの実現**
```mermaid
flowchart TB
    Cloud["社内 LAN／プロバイダのネットワーク"]
    Cloud --> R["ルーター"]
    R -->|"③ IGMP/MLD スヌーピングで<br/>マルチキャスト受信を知る"| SW["スイッチ"]
    SW -->|"④⑤ 受信したいホストが<br/>つながるポートにのみ送信"| Want["ホスト（受信したい）"]
    SW -.->|"流さない"| NoWant["ホスト（受信不要）"]
    Want -->|"①② IGMP/MLD でマルチキャスト受信を要求"| SW
```
> ホストが受信を要求したマルチキャストアドレスをスイッチが覗き見し、必要なポートにだけマルチキャストフレームを転送する。
（※トポロジは概念図として再構成しています）
### 5.8.3　IP エニーキャスト
IP エニーキャストは、電話における 110 番（警察）や 119 番（消防）のような機能を提供してくれます。110 番や 119 番のどちらにかけても電話機は、それぞれ 1 つだけというわけではありません。事件や火事などが起きて 110 番や 119 番に電話をかけると、その地域を管轄している警察や消防の電話機につながる仕組みになっています。都道府県や市のような地域ごとに 110 番や 119 番でつながる電話機が設置されているため、全国で見るとものすごい台数になります。
これと同じようなことを実現する仕組みがインターネットでも考えられました。それが IP エニーキャストです。
IP エニーキャストは、同じサービスを提供するサーバーに同じ IP アドレスを付けて、日本なら日本のサーバー、米国なら米国のサーバーというように、最寄りのサーバーと通信できるようにする方法です▼。IPv4 でも IPv6 でも利用されます。
> ▼どれが選ばれるかはルーティングプロトコルの動作や設定方法による。ルーティングプロトコルについては第 7 章を参照。
IP エニーキャストで運用されているもっとも有名なサービスが DNS のルートネームサーバー▼です。歴史的なプロトコル制約により、DNS のルートネームサーバーに設定できる IP アドレスの種類は 13 個に制限されます。負荷分散や障害対策を考えると、ルートネームサーバーが全世界で 13 個というのは少なすぎます。そこで IP エニーキャストを使って、より多くの DNS ルートネームサーバーを世界各国で運用するようになりました。そのため、DNS ルートネームサーバーに要求パケットを送るときには、地域ごとに適したサーバーに IP パケットが送られ、そこから応答が返ってきます▼。
> ▼5.2 節参照。
▼DNS パケットを運ぶ UDP データ長は 512 オクテットに制限されている。
IP エニーキャストは便利な仕組みですが、制限事項もあります。たとえば、1 つのパケットと 2 つめのパケットが同じホストに届く保証はありません。これは、コネクションレス型である UDP で 1 パケットを送り合って「要求」と「応答」をする場合には問題となりませんが、コネクション型である TCP を使って通信をしたい場合や、UDP でも一連の複数のパケットを送って通信したい場合には工夫が必要になります。IP エニーキャストを受け取ったサーバーは、ユニキャストで通信したい場合には、このため最初の 1 パケットのみエニーキャストを使い、その後の通信はユニキャストを使うといった処理が行われます。
**図 5.27　IP エニーキャスト**
```mermaid
flowchart TB
    C["クライアント"]
    C -.->|"最寄りのサーバーに届く"| S1["サーバー 8.8.8.8（日本）"]
    S2["サーバー 8.8.8.8（米国）"]
    S3["サーバー 8.8.8.8（欧州）"]
```
> 同じ IP アドレスが複数のサーバーに設定され、クライアントは最寄りのサーバーから応答を受け取る。
（※トポロジは概念図として再構成しています）
> ▼8.8.8.8 は Google 社が提供しているパブリック DNS サーバーの IP アドレス。
### 5.8.4　通信品質の制御
#### ■ 通信の品質とは
IP は、もともと「ベストエフォート、最善努力型」のプロトコルとして設計、開発され、「通信品質の保証を提供する仕組みがない」ものでした。ベストエフォート型の通信には、通信回線が混雑すると通信性能が極端に低下してしまうという問題があります。このことは、高速道路にたとえられます。一度にたくさんの車が高速道路を通行しようとすると渋滞が発生し、目的地へ到着するのが何時間も遅れてしまう場合があります。ベストエフォートのネットワークでもこれと同じようなことが発生します。
通信回線が混雑することをふくそう（輻輳）と呼びます。ふくそうが発生するとルーターやハブ（スイッチングハブ）のキュー▼（バッファ）で大量のパケットが失われ、通信性能が極端に低下します。こうなると、Web などのページを見ているときにリンクをクリックしてもなかなか表示されなくなったり、音声通信や動画配信を受信している場合に音声がとぎれたり画像が止まったりしてしまうことが発生します。
> ▼queue。待ち行列のこと。
近年、動画や音声、機械制御などのリアルタイム性が要求される通信サービスが普及してきたこともあって、IP を使った通信サービスの品質（QoS：Quality of Service）を保証するための技術が登場しました。
#### ■ 通信品質を制御する仕組み
通信品質を制御する仕組みとは、たとえば高速道路に設けた優先受付をする料金所や優先レーンとほぼ同じと考えてよいでしょう。通信品質を保証したいパケットについてはルーターなどで特別扱いをして、保証できる範囲内で優先的に処理します。
通信品質の項目には、帯域、遅延、遅延の揺らぎなどがあり、ルーター内部のキュー（バッファ）で、通信品質を保証したいパケットを優先的に処理し、やむを得ない場合には優先しないパケットから廃棄することで通信品質を提供します。
通信品質を制御する仕組みとして提案されている技術には、RSVP▼を用いてエンドツーエンドできめ細かい優先制御を提供する IntServ と、相対的でおおざっぱな優先制御を提供する DiffServ があります。
> ▼RSVP
Resource Reservation Protocol
#### ■ IntServ
IntServ▼は、特定のアプリケーション間の通信に対して通信品質の制御を提供する仕組みです。特定のアプリケーションとは、送信元 IP アドレス、宛先 IP アドレス、送信元ポート番号、宛先ポート番号、プロトコル番号の 5 つが同じものです▼。
> ▼「イントサーブ」と発音する。
▼送信元ポート番号、宛先ポート番号は TCP や UDP のヘッダの情報になる。詳しくは第 6 章を参照。
IntServ が考慮しているような通信は常に行われているではなく、必要なときにだけ必要なだけ行われます。このため、IntServ では必要なときにだけ図 5.28 のように経路上のルーターに品質制御の設定を行います。これを「フローのセットアップ」といいます。そしてそのフローセットアップを実現するプロトコルが RSVP です。RSVP ではパケットを受信する側から送信する側に向けて制御パケットが流れ、その間に存在するそれぞれのルーターに品質制御のための設定が行われます。そしてその設定に基づいて、ルーターは送信するパケットを区別して処理します。
> ▼具体的には、帯域、遅延時間、遅延時間の揺らぎ（ジッタ）、パケット損失率など。
ただし、RSVP の仕組みは複雑で、大規模なネットワークになると実装や運用が難しいという問題があります。また、フローのセットアップでネットワーク資源を超える要求があった場合に、それ以後は資源が用意できないなど、利便性もよくありません。そこで、もう少し簡単で実用的な方法が望まれるようになりました。これを実現するのが DiffServ です。
**図 5.28　RSVP によるフローのセットアップ**
```mermaid
flowchart LR
    C["クライアント"] --- R1["ルーター"] --- R2["ルーター"] --- R3["ルーター"] --- S["サーバー"]
    S -.->|"受信側から送信側へ制御パケットを流し<br/>各ルーターに品質制御を設定"| C
```
> RSVP では受信側から送信側に向けて制御パケットが流れ、経路上の各ルーターにフローのセットアップ（品質制御の設定）を行う。
（※トポロジは概念図として再構成しています）
#### ■ DiffServ
IntServ では、アプリケーションのコネクションごとにきめ細かい通信品質を制御します。これに対して DiffServ では、特定のネットワーク内でおおざっぱに通信品質を制御するのが目的です。たとえば、特定のプロバイダの中だけで顧客ごとにランク付けをして、パケットに対して優先制御を行います。
> ▼「ディフサーブ」と発音する。
DiffServ は図 5.29 のように運用されます。DiffServ により通信品質を制御するネットワークを DiffServ ドメインといいます。DiffServ ドメインの境界にあるルーターは、DiffServ ドメインの中に入っている IP パケットのヘッダの中の DSCP フィールド▼を書き換えます。優先制御を望む顧客のパケットに対しては優先される値を設定し、そうでない顧客のパケットに対しては優先されない値を設定します。DiffServ ドメインの内部にあるルーターは、IP ヘッダの DSCP フィールドの値を見て、優先度が低いパケットほどふくそう発生時に廃棄されやすくなります▼。
> ▼DSCP フィールドは IP ヘッダの TOS フィールドを置き換えたもの。4.7 節を参照。
▼たとえば Web のパケットよりも IP 電話のパケットを優先する、といった設定や処理が考えられる。
IntServ では通信するたびにフローのセットアップが必要になり、ルーターもフローごとに品質制御をしなければならないため、仕組みが複雑で実用的ではありませんでした。これに対して DiffServ では、プロバイダとの契約でおおざっぱな品質制御を行うため、処理がしやすく実用的な仕組みになっています。
**図 5.29　DiffServ**
```mermaid
flowchart LR
    subgraph dom["DiffServ ドメイン"]
        Edge["境界ルーター<br/>顧客ごとに DSCP を書き換え"]
        Core["内部ルーター<br/>DSCP の値を見て優先処理"]
        Edge --- Core
    end
    Cust["企業のネットワーク"] --- Edge
    Core --- Srv["サーバー"]
```
> 境界ルーターが顧客ごとに DSCP フィールドを設定し、内部ルーターはその値に従って優先制御（ふくそう時の廃棄優先度）を行う。
（※トポロジは概念図として再構成しています）
### 5.8.5　明示的なふくそう通知
ネットワークが混雑している状態をふくそうといい、ふくそうが発生するとデータパケットを送信しているホストは送信量を減らす必要があります。IP の上位層である TCP にはふくそう制御がありますが、ふくそうが発生しているかどうかをパケットの喪失の有無で判断しています▼。この方法ではパケットが喪失する前にパケットの送信量を減らすことはできません。
> ▼TCP のふくそう制御については第 6 章を参照。
これを解決するために、IP パケットを使った明示的なふくそう通知の機能が追加されました。これが、ECN▼です。具体的には図 5.30 のように働きます。
> ▼Explicit Congestion Notification
ECN では、ふくそう通知機能を実現するため、IP ヘッダの TOS フィールドを置き換えて ECN フィールドを定義し、TCP ヘッダの予約ビットに CWR▼フラグと ECE▼フラグを追加しました。
> ▼Congestion Window Reduced
▼ECN-Echo
ふくそうを通知するときには、そのパケットを通ったホストでふくそうを伝える必要があります▼。しかし、ふくそうを通知するためといえ、混雑しているネットワークに新たなパケットを送信するのは望ましいことではありません。また、ふくそう通知をしたとしても、ふくそう制御をするプロトコルを使っていない場合▼には意味があまりません。
> ▼初期の ICMP の仕様では、ふくそうを通知して送信パケットを減らす機能として、ICMP 始点抑制メッセージ（ICMP Source Quench Message）が定義された。しかし、ふくそうしているときにパケットを送信するとさらにパケットが増加すること、また、偽造した ICMP 始点抑制メッセージによる攻撃が容易であることなど、問題点があり、これらの理由から使われなくなった。
▼UDP を使った通信など。
ECN では行きのパケットの IP ヘッダに、ルーターがふくそうしていたかどうかを記録し、帰りのパケットの TCP ヘッダでふくそうが起きていたかどうかを伝えるメカニズムになっています。これにより、ECN はパケットを増加することなく、ふくそうを通知できます。そして、ふくそう検知はネットワーク層で行い、ふくそう通知はトランスポート層で行うという 2 つの階層の協力によってこの機能を実現しています。
**図 5.30　ふくそう通知**
```mermaid
flowchart LR
    A["ホスト A"] --- R1["ルーター 1"] --- R2["ルーター 2<br/>（ふくそう発生）"] --- R3["ルーター 3"] --- B["ホスト B"]
    R2 -.->|"① 行きの IP ヘッダ（ECN フィールド）に<br/>ふくそうを記録"| B
    B -.->|"② 帰りの TCP ヘッダ（ECE フラグ）で<br/>ふくそうを A に通知"| A
```
> ふくそう検知はネットワーク層（IP ヘッダの ECN フィールド）で、ふくそう通知はトランスポート層（TCP ヘッダの ECE フラグ）で行う。
（※トポロジは概念図として再構成しています）
> ▼ふくそうウィンドウについては 6.4.9 項を参照。
### 5.8.6　Mobile IP
#### ■ Mobile IP とは
IP アドレスは、「ネットワークアドレス」と「ホストアドレス」から構成されます。「ネットワークアドレス」は全ネットワーク上でのサブネットワークの位置を表すため、当然のことながら場所によって違う値になります。
スマートフォンやラップトップ型のコンピュータを持ち歩く場合を考えてみましょう。通常の使用方法では、違うサブネットに接続するたびに DHCP や手作業で異なる IP アドレスを割り当てることになります。IP アドレスが変わると何が起きるのでしょうか。
移動するホストで通信を行っている場合、接続するサブネットワークが変わると、TCP を使用した通信は継続されなくなります。TCP はコネクション型で、通信開始から終了まで通信している両者の IP アドレスが変わらないことを前提にしているからです。
UDP を使用した通信の場合もやはり通信は継続できなくなります。ただし UDP はコネクションレスのため、アプリケーションが IP アドレスの変更に対応するように作れば通信を継続できるかもしれません▼。しかし、利用するアプリケーションのすべてを IP アドレスの変化に対応させるのはたいへんです。
> ▼6.5.1 項で説明する QUIC もこれを実現している。また TCP の場合にはコネクションは切れるが、TCP のコネクションを確立し直し、アプリケーションも IP アドレスの変更に対応するように作ればなんとか実現できる。
そこで登場したのが Mobile IP▼です。Mobile IP とは、ホストが接続しているサブネットが変わっても IP アドレスが変わらないようにする技術です。Mobile IP により、今まで使っていたアプリケーションを変更することなしに、IP アドレスが変わる環境でも通信し続けることができるようになります。
> ▼Mobile IP
「モバイルアイピー」と呼ばれる。
#### ■ IP トンネリングと Mobile IP
Mobile IP の仕組みを図 5.31 にまとめます。
**図 5.31　Mobile IP**
```mermaid
flowchart TB
    subgraph normal["移動前は普通に通信"]
        MH1["移動ホスト"] --- HA1["ホームエージェント"]
        HA1 --- Net1["インターネット"]
        Net1 --- CN1["通信相手のホスト"]
    end
    subgraph moved["移動後はエージェント経由で通信"]
        MH2["移動ホスト<br/>（外部ネットワーク）"] --- FA["外部エージェント"]
        FA --- Net2["インターネット"]
        Net2 --- HA2["ホームエージェント"]
        HA2 -->|"トンネリングを使って<br/>移動先のホストへ転送"| FA
        CN2["通信相手のホスト"] --- Net2
    end
```
> 通信相手から見た宛先（ホームアドレス）は変わらず、ホームエージェントが気付けアドレス宛にトンネリングで転送する。
（※トポロジは概念図として再構成しています）
- **移動ホスト（MH：Mobile Host）**：移動しても IP アドレスが変わらないホスト。移動しないときに接続するネットワークをホームネットワークと呼び、そこで利用する IP アドレスをホームアドレスと呼ぶ。ホームアドレスは戸籍のようなものであり、移動しても変わらない。移動した場合には、その時のサブネットの IP アドレスも設定される。これを気付けアドレス（CoA：Care-of Address）と呼ぶ。気付けアドレスは住民票のようなものなので、移動するたびに変化する可能性がある。
- **ホームエージェント（HA：Home Agent）**：ホームネットワークに存在し、移動ホストがどこにいるか監視し、移動先にパケットを転送する役割があるもの。戸籍を登録している役所のようなもの。
- **外部エージェント（FA：Foreign Agent）**：移動先で移動ホストをサポートするために使用される。移動ホストが接続する可能性のあるすべての箇所に必要。
図 5.31 の上のような Mobile IP での移動ホストは、移動前は普通に通信をしています。移動したら外部エージェントにホームエージェントのアドレスを通知し、パケットを転送してもらえるように通知します。
移動ホストはアプリケーション層から見ると、いつもホームアドレスを使って通信をするように見えます。しかし、実際には Mobile IP が気付けアドレスを使ってパケットの転送をしています。
#### ■ Mobile IPv6
Mobile IP にはいくつか問題点があります。
- 外部エージェントが存在しないネットワークには移動できない。
- IP パケットが三角形のルートを通ることになり、効率が悪い。
- セキュリティを高めるため、自組織から外部に出て行くパケットの送信元 IP アドレスが、自組織で使われていない IP アドレスである場合は、廃棄するように設定している組織が増えている。移動ホストから通信相手に送信する IP パケットの送信元 IP アドレスがホームアドレスになっていて、その組織の IP アドレスと異なると（図 5.31 ④ の IP パケット）、移動先のルーター（ファイアウォール）で廃棄される可能性がある▼。
> ▼これを避けるため、Mobile IP では移動ホストから送信する IP パケットもホームエージェント経由で送る方法が利用される。これを双方向トンネルといい、三角形ルートよりもさらに効率の悪い通信になる。
そこで Mobile IPv6 では、こうした問題を解決するように仕様が決められました。
- 外部エージェントの機能は、Mobile IPv6 を実装した移動ホスト自身が担う。
- 経路最適化により、ホームエージェントを経由しないで直接通信できる▼。
- IPv6 ヘッダの送信元 IP アドレスは気付けアドレスを付けて、ファイアウォールで廃棄されないようにする▼。
> ▼IPv6 拡張ヘッダの「モビリティーヘッダ（プロトコル番号 135）」を使用する。
▼IPv6 拡張ヘッダの「宛先オプション（プロトコル番号 60）」のホームアドレスオプションを使用する。
これらのすべての機能を利用するためには、移動ホストだけではなく通信相手のホストが Mobile IPv6 に必要となる機能をサポートしている必要があります。

### ip 前半(silver-lake/tech/net/in/`[ip.md](http://ip.md/)` から移行)
## IP（Internet Protocol)
コンピュータと通信することを可能にする。
OSI参照モデルの各層と、そこで使われる代表的なプロトコルの対応は次のとおりです。
```mermaid
flowchart LR
    subgraph OSI参照モデル
        L7["7 アプリケーション層"]
        L6["6 プレゼンテーション層"]
        L5["5 セッション層"]
        L4["4 トランスポート層"]
        L3["3 ネットワーク層"]
        L2["2 データリンク層"]
        L1["1 物理層"]
    end
    L7 -.- A["＜アプリケーション層＞<br/>TELNET, SSH, HTTP, SMTP, POP,<br/>SSL/TLS, FTP, MIME, HTML,<br/>SNMP, MIB, SIP, …"]
    L4 -.- T["＜トランスポート層＞<br/>TCP, UDP, UDP-Lite, SCTP, DCCP"]
    L3 -.- N["＜ネットワーク層＞<br/>ARP, IPv4, IPv6, ICMP, IPsec"]
    L2 -.- D["イーサネット、無線 LAN、PPP、…<br/>（ツイストペアケーブル、無線、光ファイバー、…）"]
```
インターネット層は2つのプロトコルから構成されています。
- IP (Internet Protocol)
- ICMP（Internet Control Message Protocol）
> ▼「IP というプロトコル」の意味で「IP プロトコル」と表現することがある。IP は Internet Protocol の略なので「IP プロトコル」だと「Internet Protocol プロトコル」になり「プロトコル」が重複していると感じる人がいるかもしれない。しかし、IP や TCP、ARP などは同じ綴りで別の意味の略語（Intellectual Property、Instruction Pointer など）としても使われるため、単に IP と記載すると誤解される恐れがある。このため RFC でも「the IP protocol」のような表現が使われることがある。本書でもあまりこだわらず「IP プロトコル」という表現も使うことにする。
- IPv4: インターネット誕生から現在までもっとも多く使われてきた
- IPv6: 世界規模でインターネットが普及していった結果、IPv4 アドレスが枯渇することが確実となり新しくが標準化された
### 4.1.1　IP は OSI 参照モデルの第 3 層に相当
IP（IPv4, IPv6）は、OSI 参照モデルの第 3 層のネットワーク層に相当します。
ネットワークの役割をひと言でいうと、「終点ノード▼」間の通信を実現することです。エンドツーエンド（end-to-end）の通信ともいい、ネットワークのもっとも重要な役割です。図 4.1 にある通り、ネットワーク層の働きによって、ホスト B とホスト C の間の通信を実現できるということです。
> ▼終点ノード
エンドノードとも呼ばれる。通信を行う目的でネットワークの末端に接続される装置のことで、具体的にはコンピュータやスマートフォン、端末などの意味になる。
ネットワーク層の下位に位置するデータリンク層は、同じ種類のデータリンクだけで接続されているノード間のパケット伝送を行います。データリンクを越えた通信をするためには、ネットワーク層が必要です。ネットワーク層は、通信経路になっているデータリンクの違いを覆い隠し、異なる種類のデータリンクであったとしても、その間の連携をしながらパケットを配送することによって、複数のデータリンクに接続されているコンピュータ間での通信を可能にします。
**図 4.1　IP の役割**
```mermaid
flowchart LR
    HostB["ホストB"] --- RA["ルーターA"]
    HostA["ホストA"] --- RA
    RA --- RB["ルーターB"]
    RA --- RD["ルーターD"]
    RB --- RC["ルーターC"]
    RD --- RE["ルーターE"]
    RC --- RF["ルーターF"]
    RE --- RG["ルーターG"]
    RF --- HostC["ホストC"]
    RG --- HostC
```
> IP の役割は複数のネットワークの中をつないでも最終的な宛先にパケットを届けること。
（※トポロジは概念図として再構成しています）
#### ■ ホストとルーター、ノード
インターネットの世界では、IP アドレスが付けられた機器や機器のことを「ホスト」と呼びます。ホストは、1.1 節で説明したように、米国の汎用コンピュータからミニコンピュータを指す言葉でした。インターネットプロトコルを研究開発していた頃（1970 年代初頃）、ネットワークに接続するのはそうした大型のコンピュータだけだったこともあり、IP アドレスが付けられた機器のことを「ホスト」と呼ぶようになりました。現在では、スマートフォンのような小さな機器もインターネットに接続されますが、IP ではインターネットに接続される機器のことを「ホスト」と呼びます。
もう少し正確にいうと、ホストとは「IP アドレスが付けられている、経路制御を行わない機器」という意味になります。IP アドレスが付けられていて経路制御▼を行う機器を「ルーター」と呼び、ホストとは区別します。そして、ホストとルーターを合わせて「ノード」と呼びます。
> ▼経路制御
ルーティングとも呼ばれ、パケットを中継すること。詳しくは 4.2.2 項と第 7 章を参照。
> ▼これらは、公式には、IPv4 の仕様が書かれている RFC（具体的には RFC820）では経路制御を行う機器を「ゲートウェイ」と呼んでいた（具体的には RFC791）。今でも、デフォルトゲートウェイと呼ぶように（具体的には 4.4.1 項参照）、ルーターのことをゲートウェイと呼ぶことがある。
### 4.1.2　ネットワーク層とデータリンク層の関係
データリンク層は、直接接続された機器同士の通信を提供します。それに対し、ネットワーク層である IP は直接接続されていないネットワーク間での転送を実現します。なぜこのような 2 つの層が必要なのでしょうか。この違いは次のように考えるとわかりやすいでしょう。
どこか遠くへ旅行する場合について考えてください。飛行機や電車、バスを乗り継いで目的地へ行くことにします。旅行代理店へ行って航空券や切符を買うことにしました。
旅行代理店の窓口で出発地と目的地を伝えたところ、旅行に必要な航空券や切符を全て用意してくれました。この行程表には、どの飛行機や電車、バスに乗ればよいかが記載されています。
これに対し、購入した航空券や切符は特定の 1 区間▼で有効です。飛行機やバスは乗り換えるたびに、電車は別の鉄道会社に乗り換えるたびに、別の切符を使うことになります。
> ▼ここでの「区間」は「セグメント」（←のコラム参照）とは異なる意味になる。
**図 4.2　IP の役割とデータリンクの役割**
```mermaid
flowchart LR
    HostA["ホストA"] -->|"切符<br/>（無線）"| RA["ルーターA"]
    RA -->|"IP-VPN"| RB["ルーターB"]
    RB -->|"ポイントツーポイント"| RC["ルーターC"]
    RC -->|"無線（3G）"| HostB["ホストB"]
    HostA -.->|"行程表（ネットワーク層）= 全行程"| HostB
```
> 切符・航空券（データリンク層）は 1 区間ごとに有効。行程表（ネットワーク層）は出発地から目的地までの全行程を表す。
この切符や航空券の役割を分析して考えると、区間内での移動を制御しているものだといえます。この「区間内」というのがデータリンクにあたります。区間内の出発地と到着駅が書かれた切符は、データリンクの宛先アドレスと送信元アドレスが書かれたヘッダ▼に相当します。そして、旅の全行程が書かれている行程表がネットワーク層の役割になります。
> ▼データリンクのヘッダーになるとすると、出発駅が送信元 MAC アドレス、到着駅が宛先 MAC アドレスと考える。
行程表だけで旅行をすると、乗り物に乗ることはできず、目的地へ行くことはできません。逆に、切符だけでも最終目的地までたどり着くことは難しいでしょう。どの乗り物にどの順番で乗ればよいか分からないからです。確実に目的地に着くには、切符と行程表の両方が必要になります。これと同じように、コンピュータネットワークにはネットワーク層とデータリンク層の両方が必要になるのです。データリンク層とネットワーク層が協力することで、データを目的地まで届けることができます。
## 4.2　IP の基礎知識
IP には大きく 3 つの役割があります。
IP アドレス終点ホストまでのパケット配送（ルーティング）
IP パケットの分割処理と再構築処理です。それぞれについて簡単に説明します。
### 4.2.1　IP アドレスはネットワーク層のアドレス
コンピュータ通信では、通信相手の識別のためにアドレスなどの識別子を使います。第 3 章では、データリンク層のアドレスである MAC アドレスについて説明しました。MAC アドレスは、同一のデータリンク内にあるコンピュータを識別するために使われます。
ネットワーク層である IP でもアドレスを使用します。これが IP アドレスです。IP アドレスは、「ネットワークに接続されているすべてのホストの中から、通信を行う宛先を識別する」ときに使用されます。TCP/IP で通信するすべてのホストやルーターには、必ずこの IP アドレスを設定しなければなりません▼。
> ▼厳密には、ネットワークインタフェースごとに 1 つ以上の IP アドレスが付けられる。
**図 4.3　IP アドレス**
```mermaid
flowchart TB
    subgraph Internet["インターネット"]
    end
    H1["ホスト 192.0.2.7"] --- Internet
    H2["ホスト 192.0.2.247"] --- Internet
    H3["ホスト 198.51.100.100"] --- Internet
    H4["ホスト 198.51.100.5"] --- Internet
    H5["ホスト 203.0.113.13"] --- Internet
    H6["ホスト 203.0.113.203"] --- Internet
```
> インターネットに接続されているホストには、それぞれ IP アドレスが付けられる。
IP アドレスの形式は、ホストがどのような種類のデータリンクに接続されていてもまったく同じものが使われます。イーサネットでも、無線 LAN でも、PPP でも、IP アドレスの形式は同じです▼。詳しくは 4.2.3 項で説明されます。
ネットワーク層にはデータリンク層の性質を抽象化する役割があります。IP アドレスの形式はデータリンクの種類によらず同じであるため、その抽象化の 1 つといえます。データリンクは、技術の向上や運用形態の変化、かかるコストやかけられるコストの変化などによって変わることがあります。抽象化により、同じ IP アドレスを使ってネットワークを運用管理できるのです。
> ▼データリンクの MAC アドレスは、すべての種類で同じになっているわけではない。
なお、ブリッジやスイッチングハブなど、物理層やデータリンク層でパケットを中継する機器には、IP アドレスを設定する必要はありません▼。これらの機器は、IP パケットを単なる 0 や 1 のビット列として転送したり、データリンクフレームのデータを転送したりするだけなので、IP に対応する必要がありません。
> ▼ネットワーク管理で使われる SNMP に対応しているなど、運用で状態確認・設定変更ができる機器（スイッチングハブなど）の場合には、IP アドレスを設定することがある。また、IP アドレスを設定するときも、IP を利用したパケット中継処理を可能にしている。
▼逆に、これらの機器は、IP アドレス体系が異なる IPv4 でも IPv6 でも使用できる。
### 4.2.2　経路制御（ルーティング）
宛先 IP アドレスのホストまでパケットを届けるための仕組み。
ネットワークが迷路のように複雑になっていたとしても、経路制御により目的のホストまでの経路（ルート）が決定されます。
この経路制御が正しく働かないと、パケットが迷子になってしまい、目的のホストに行き着かなくなります。地球の裏側までデータが正しく届くのは、経路制御のおかげです。
**図 4.4　経路制御（ルーティング）**
```mermaid
flowchart LR
    Packet["パケット<br/>「ホストに行きたいんですけど」"] --> Router["ルーター<br/>「えっ、ホストが繋がれている<br/>ネットワークはどっちかな？」"]
    Router --> Dest["目的のホスト"]
```
#### ■ 最終的な宛先ホストまでのパケット配送
ホップ（hop）には「跳ぶ」という意味があります。TCP/IP では、ネットワークの 1 区間を IP パケットが跳ることをホップといい、この 1 区間のことを 1 ホップ（ワンホップ）といいます。IP の経路制御はホップバイホップルーティングという方式で行われます。この 1 区間ごとに次のルートが決定され、パケットが転送されていきます。
**図 4.5　ホップバイホップルーティング**
```mermaid
flowchart LR
    HostA["ホストA"] -->|1 ホップ| R1["ルーターA"]
    R1 -->|1 ホップ| R2["ルーターB"]
    R2 -->|1 ホップ| R3["ルーターC"]
    R3 -->|1 ホップ| HostB["ホストB"]
```
> データリンクの 1 区間（1 ホップ）ごとに次のルートを決定する。
#### ■ 1 ホップの範囲
1 ホップとはデータリンク層レベルでの機能だけを使ってフレームが伝送される 1 区間を意味します。
イーサネットなどのデータリンクでは、MAC アドレスを使ってフレーム配送されます。1 ホップは送信元 MAC アドレスと宛先 MAC アドレスを使ってフレームが配送される区間になります。1 ホップはホストやルーターの NIC から、ルーターによる中継を経て次の隣接したホストやルーターの NIC までの距離になります。この 1 ホップの区間内は、ケーブル同士がブリッジやスイッチングハブで接続されていることはあっても、ルーターやゲートウェイで接続されることはありません。
ホップバイホップルーティングでは、ルーターやホストは、IP パケットに次の転送先となるルーターやホストを指示するだけで、最終的な宛先までの経路を指示するわけではありません。それぞれの区間（ホップ）ごとに個々のルーターが IP パケットの転送処理を行い、それを繰り返されて、最終的な宛先ホストまでパケットがたどり着きます。
> ▼具体的には IP ヘッダにある宛先などのデータリンクのヘッダで指定する。イーサネットの場合には宛先 MAC アドレスで指定する。
これを図 4.6 のように、電車で旅することにたとえて説明しましょう。
**図 4.6　駅に降りるたびに、次にどの電車に乗ったらよいか聞く**
```mermaid
flowchart LR
    Start["最寄り駅<br/>（出発）"] -->|"○○線で○△駅まで"| S1["○△駅<br/>駅員に聞く"]
    S1 -->|"次の線で××口駅まで"| S2["××口駅<br/>駅員に聞く"]
    S2 -->|"…さらに聞きながら"| Goal["最終目的地"]
```
> 最終目的地の駅は決まっているが、行き方は本人は知らない。各駅で駅員に聞きながら（行き当たりばったりに）進めば目的地へ到達できる。
最終目的地の駅は決まっているのですが、どうやって行けばよいか本人はまったく知りません。とりあえず、最寄りの駅へ行き、駅員にどうすればよいか聞くことにしました。駅員に最終目的地を告げると、親切な駅員は次のように答えます。
> 「○○線に乗って、○△駅で降りてください。そこでまた駅員に聞いてください」
そして言われた駅まで行ったら、また駅員に聞くことになります。すると再び、
> 「この線に乗って、××口駅で降りてください。そこでまた駅員に聞いてください」
と言われます。
出発前に最終目的地までの行き方を知らなくても、それぞれの駅で聞きながら進むという「行き当たりばったり▼」の方法を使えば、目的地へ到達することができます。
> ▼行き当たりばったりだがじつはその場限りで適切なことを英語では「ad hoc」（アドホック）という。IP を語るときによく使われる言葉。
IP のパケット配送も同じように行われます。旅行する人が IP パケットで、駅や駅員がルーターです。IP パケットがルーターに到着すると、宛先 IP アドレスが調べられます▼。そして、次にどのパケットを渡すべきルーターが決定され、そのルーターに転送されます。IP パケットがそのルーターに到着したら、再び宛先 IP アドレスが調べられ、次のルーターに転送されます。この作業を繰り返して、IP パケットは最終的な目的地まで届けられるのです。
> ▼IP パケットが途中のルーターに転送されるときには、実際にはデータリンク層のフレームに込められる。イーサネットの場合は、宛先 MAC アドレスが見直され、新たなデータリンク層の MAC アドレスとなり、データリンクで届けられる。詳しくは 5.3.3 項を参照。
これを宅配便にたとえると、IP パケットが荷物で、データリンクがトラックです。荷物は自分で移動できません。荷物を運ぶのは、トラックの仕事です。トラックは、荷物を 1 区間しか運びません。それぞれの区間で荷物を目的地に向かうトラックに載せ替えながら運びます。IP でも同じようなことを行っているのです。
**図 4.7　IP によるパケットの配送**
```mermaid
flowchart LR
    HostA["ホストA"] -->|"トラック<br/>（データリンク）"| RA["ルーターA<br/>経路制御表"]
    RA -->|"載せ替え"| RB["ルーターB<br/>経路制御表"]
    RB -->|"載せ替え"| RC["ルーターC<br/>経路制御表"]
    RC -->|"載せ替え"| HostB["ホストB"]
    Pkt(["荷物 = IP パケット"]) -.-> HostA
```
> 荷物（IP パケット）を、各区間で目的地へ向かうトラック（データリンク）に載せ替えながら運ぶ。
#### ■ 経路制御表（ルーティングテーブル）
宛先のホストまでパケットを送るため、すべてのホストやルーターは経路制御表（ルーティングテーブル）と呼ばれる情報を持っています。この表（テーブル）には、IP パケットを次にどのルーターへ送ればよいかが記されています。IP パケットを次にどのルーターに送るかは、すべてこの経路制御表に従って各リンクに配送されます。
図 4.8 は、ルーター D の経路制御表の例を示しています。パケットがルーター D に届いたら、パケットの宛先と経路制御表を比較し、次にどのルーターに送ったらよいかを判断して転送処理を行います。
**図 4.8　経路制御表（ルーティングテーブル）**
```mermaid
flowchart LR
    RD["ルーターD<br/>（経路制御表を持つ）"]
    RD --- RA["ルーターA"] --- NW1["ネットワーク1"]
    RD --- RB["ルーターB"] --- NW2["ネットワーク2"]
    RD --- RC["ルーターC"] --- NW3["ネットワーク3<br/>（ホストA）"]
    RD --- NW4["ネットワーク4"]
```
> 経路制御表（ルーティングテーブル）で、宛先ごとに次の転送先を決める。
### 4.2.3　データリンクの抽象化
IP は複数のデータリンクで接続されたネットワーク間の通信を実現するプロトコルです。データリンクには、その種類によってそれぞれ固有の特徴があります。これを抽象化するのも IP の重要な役割です。前項の 4.2.1 項で説明したように、データリンクのアドレスは IP アドレスにより抽象化されます。IP の上位層からは、実際の通信がイーサネットで行われようと、無線 LAN、PPP で行われようと、同じように見えるかのような役割を担います。
データリンクごとに異なる性質の 1 つとして、最大転送単位（MTU：Maximum Transmission Unit）があります。最大転送単位とは、郵便物や荷物などを運ぶときの最大積載量と考えればよいでしょう。
図 4.9 のように、異なる運送会社を経由して荷物が運ばれる場合に、運送会社によって 1 つのトラックで輸送できる貨物の最大積載量が異なる場合を考えてみてください。最大積載量を超える貨物が送られてきても、複数のトラックに積み替えながら配送できます。その分、トラックや運転手の数は増えることになりますが、同じ目的地にすべて届ければ、宛先に貨物を送る目的は達成できるのです。
**図 4.9　データリンクによって最大転送単位（MTU）が異なる**
```mermaid
flowchart LR
    Sender["差出人（IP層）<br/>7500kg の貨物"] -->|"1500kg 積載のトラック × 5 台<br/>（イーサネット側）"| Mid["中継（運送会社の切り替え）"]
    Mid -->|"1000kg 積載のトラックに積み替え"| Receiver["受取人<br/>同じ貨物を受け取る"]
```
> データリンク（運送会社）ごとに 1 台で運べる最大積載量（MTU）が異なるため、積み替えながら運ぶ。
これと同様に、データリンクの MTU もその種類によって異なることがあります。IP の上位層からの MTU よりも大きなパケットの送信要求があるかもしれません。経路の途中でパケット長よりも小さい MTU のネットワークを通過しなければならないかもしれません。
> ▼イーサネットや Wi-Fi の MTU は 1500 バイトだが、歴史的には MTU が 576 の X.25 や、4352 の FDDI、9180 の ATM などがある。また実際とプロバイダの間の MTU は 1460～1492 が使われることがあるなど、MTU の値はさまざまである。
このような問題に対応するために、IP は分割処理（フラグメンテーション）を行います▼。分割処理とは、大きな IP パケットを複数の IP パケットに分割する処理です。その結果、分割されたパケットは宛先のホストで再び 1 つにまとめられ、IP の上位層に渡されます。つまり、IP の上位層から見ると、送信要求した長さのままパケットが届くことになります。このように IP は、データリンクの特性を抽象化して、上位層がネットワークの細かい構造について考えなくても通信ができるような役割を担っています。
> ▼分割処理の詳細については 4.5 節を参照。
### 4.2.4　IP はコネクションレス型
IP はコネクションレス型です。つまり、パケットを送信する前に通信相手との間にコネクションの確立を行いません。上位層に送信するデータができ IP に送信要求をしたら、すぐに IP パケットにデータを詰めて送信します。
> ▼コネクションについては 1.7.1 項を参照。
コネクション型の場合は、通信に先立ってコネクションの確立を行います。通信相手のホストの電源が切れている場合や、相手のホストが存在しない場合には、コネクションを確立することができません。そしてコネクションを確立できなければパケットを送ることはできません。逆に、コネクションの確立をしているホストからパケットが送られてくることもありません。
ところが、コネクションレス型の場合には、宛先のホストの電源が切れている場合や存在しない場合でもパケットを送信できてしまいます。逆に、いつ、誰からパケットが送られてくるかも分かりません。経路のどこかでパケットを流れている自分宛のパケットを監視して、自分宛のパケットがきたらそれを受信して処理しなければなりません。準備ができていない場合にはパケットを取りこぼしてしまう可能性があります。このように、コネクションレス型はむだな通信をする可能性があります。
では、なぜ IP はコネクションレス型なのでしょうか？
それは機能の簡略化と高速化のためです。コネクション型は、コネクションレス型と比較して処理が複雑になります。コネクションの状態を管理するのもたいへんです。また、通信するたびにコネクションを確立するのは処理速度の低下につながります。コネクション型のサービスが必要な場合には、IP の上位層が提供すればよいのです。
#### ■ 信頼性を高める上位層の TCP はコネクション型
IP は最善努力型（Best Effort、ベストエフォート）▼のサービスと呼ばれています。これは、「パケットを送り届けるために最大限の努力はするものの、確実に送り届けることは保証しない」という意味になります。途中でパケットが失われてしまったり、2 つ以上に重なってしまったり、順番が入れ替わってしまったりする可能性もあります。たとえ電子メールのような重要な部分が欠けていたり、相手にきちんと届いた意図が伝わらなかったりするといけないので、信頼性を高める仕組みが必要になります。
> ▼最善努力型「ベストエフォート」と聞くとよい意味で聞こえてしまいがちだが、ここでは「保証しない」というマイナスな意味で使われる。
信頼性を高めるのは TCP の役割です。IP はデータを相手のホストに届けることだけを考えますが、TCP は IP の上を利用してデータが相手のホストまで確実に届くようにします。
ではなぜ、IP に信頼性を持たせないで、わざわざ 2 つのプロトコルに分けたのでしょうか？
その理由は、1 つのプロトコルで何もかもやろうとしてしまうと、そのようなプロトコルを定義したり実装（プログラム）したりするのが難しくなり、うまく実現できなかったり、長い期間がかかったりする可能性があるからです。機能ごとにプロトコルの役割分担を明確にして、その役割だけに絞ってプロトコルを定義したりプログラムしたりするほうが、プロトコルの実現が容易になり、早く実現できる可能性が高くなります。
通信に必要な機能を限定化すると、TCP や IP それぞれのプロトコルの目的がはっきりし設計や目標が明確になり、機能の拡張や性能の向上が容易にできるようになります。それはプロトコルの実現のしやすさにつながっています。このようにしたことが、今日のインターネットの発展につながっていると言っても言い過ぎではないでしょう。
## 4.3　IP アドレスの基礎知識
TCP/IP で通信をするときには、IP アドレスでホストやルーターが識別されます。正しく通信するためには、それぞれの機器に正しく IP アドレスが設定されている必要があります。
また、インターネットで通信するためには、世界全体で正しく IP アドレスを割り当てて、設定、管理、運用をしなければなりません。そうしなければ、正しい通信ができなくなってしまいます。
TCP/IP による通信にとって、この IP アドレスはもっとも基本となる部分といえます。
### 4.3.1　IP アドレスとは
IP アドレス（IPv4 アドレス）は、32 ビットの正整数値で表されます。TCP/IP で通信をする場合には、この IP アドレスを個々のホストに割り当てなければなりません。IP アドレスはコンピュータの内部では 2 進数で処理されます。しかし、人間にとって 2 進数▼は分かりにくいため、特別な表記方法を使用します。32 ビットの IP アドレスを 8 ビットずつの 4 つの組に分け、その境目にピリオド（.）を入れて 10 進数で表現する方法です▼。具体的な例を見れば理解できるでしょう。
> ▼2 進数
0 と 1 だけで数を表現する方法。
> ▼この表記方法を「ドット・デシマル・ノーテーション」と呼ぶ。
```javascript
例）  2^7  2^6 ……                                2^0
     10101100  00010100  00000001  00000001    （2 進数）
     10101100. 00010100. 00000001. 00000001    （2 進数）
        172.       20.        1.        1       （10 進数）
```
IP アドレスで表すことのできる数を組み合わせるだけで計算すると、
```javascript
2^32 = 4,294,967,296
```
となります。つまり、数字の上では、最大で約 43 億台のコンピュータを IP ネットワークに接続できることになります▼。
> ▼43 億という数は、大きな数のように思えるが、実は世界の総人口よりも小さい。
実際には、IP アドレスはホストごとではなく、NIC ごとに割り当てることになります。通常は 1 つの NIC に 1 つの IP アドレスを割り当てますが、1 つの NIC に複数の IP アドレスを割り当てたり、また、通常ルーターには 2 つ以上の NIC を持つため、2 つ以上の IP アドレスを持つことになります。
> ▼Windows や UNIX で IP アドレスを表示させるには、コマンドプロンプトやターミナルにてそれぞれ「ipconfig /all」「ifconfig -a」と入力すればよい。
このため、実際には 43 億のコンピュータを接続することはできません。また、後ほど説明しますが、IP アドレスは「ネットワーク部」と「ホスト部」に分けられます。これにより、実際に IP ネットワークに接続できるコンピュータの数はさらに少なくなります▼。
> ▼IP アドレスを付け替える NAT など、43 億台以上のコンピュータを接続できるようになった。NAT については 5.6 節を参照。
**図 4.10　NIC ごとに 1 つ以上の IP アドレスを割り当てる**
```mermaid
flowchart LR
    HostA["ホストA<br/>（1 つの NIC に 1 つの<br/>IP アドレス）<br/>192.168.0.1"] --- Router
    Router["ルーター<br/>（2 つ以上の NIC に<br/>2 つ以上の IP アドレス）<br/>192.168.0.2 / 192.168.1.1"] --- HostB
    HostB["ホストB<br/>（1 つの NIC に 1 つの<br/>IP アドレス）<br/>192.168.1.1"]
```
> 通常 1 つの NIC に 1 つの IP アドレスを割り当てる。ルーターは複数の NIC を持つため複数の IP アドレスを持つ。
### 4.3.2　IP アドレスはネットワーク部とホスト部から構成される
IP アドレスは、「ネットワーク部（ネットワークアドレス）」と「ホスト部（ホストアドレス）」に分けられます▼。
> ▼192.168.128.10/24 の「/24」は、ネットワーク部が先頭から何ビットかを表す。詳しくは 4.3.6 項のサブネットマスクを参照。
図 4.11 のように、「ネットワーク部」は、データリンクのセグメントごとに重ならない値を割り当てます。接続されている他のセグメントとは重複しないように設定します。同じセグメントに接続されているホストやルーターの NIC には、同じ値を設定します。
IP アドレスの「ホスト部」は、同一セグメント内で重ならない値を割り当てます。他のセグメントとは同じ値になっていてもかまいません。
このようにネットワークアドレスとホストアドレスを設定すると、接続されているネットワーク全体で同じ IP アドレスを持つコンピュータが 1 台も存在しないように設定できます。つまりユニークな IP アドレス▼を割り当てられることになります。
> ▼ホスト部
ネットワーク全体では必ず重複しない、ただ 1 つの IP アドレスという意味。1.6.1 項を参照。
IP パケットが途中のルーターで転送されるときには、図 4.12 のように、宛先 IP アドレスのネットワーク部が利用されます。ホスト部を見なくても、ネットワーク部を見ればそのセグメント内のホストか識別できるからです。
では、どこからどこまでがネットワーク部で、どこからどこまでがホスト部なのでしょうか。これには歴史的に 2 種類の区別があります。初期の IP では、ネットワーク部とホスト部はクラスによって分けられていました。現在ではサブネットマスク（ネットワークプレフィックス）によって分けられます。ただし、一部の機器やシステム、プロトコルによっては、クラスの考え方が残っているので注意が必要です。
**図 4.11　IP アドレスのホスト部**
```mermaid
flowchart TB
    subgraph N1["192.168.128.0/24 ネットワーク"]
        A1["192.168.128.1 /24<br/>（ホスト部 1）"]
        A2["192.168.128.11 /24<br/>（ホスト部 11）"]
    end
    subgraph N2["192.168.144.0/24 ネットワーク"]
        B1["192.168.144.1 /24<br/>（ホスト部 1）"]
        B2["192.168.144.11 /24<br/>（ホスト部 11）"]
    end
    R["ルーター"]
    N1 --- R --- N2
```
> ホスト部（下位）は同一セグメント内では重ならない値を割り当てる。別セグメントとは同じ値でもよい。
**図 4.12　IP アドレスのネットワーク部**
```mermaid
flowchart LR
    Dest["宛先 192.168.130.10"] --> R["ルーター<br/>宛先アドレスのネットワーク部を見て転送"]
    N1["192.168.128.0 /24"] --- R
    N2["192.168.129.0 /24"] --- R
    N3["192.168.130.0 /24"] --- R
```
> ルーターは宛先アドレスのネットワーク部を見て転送する。
### 4.3.3　IP アドレスのクラス
IP アドレスは、クラス A、クラス B、クラス C、クラス D という 4 つのクラスに分類されていました▼。これらのクラスは IP アドレスの先頭から 4 ビットまでのビット列の組み合わせによってネットワーク部とホスト部を決めたものです。
> ▼クラス E という未使用のクラスもある。
#### ■ クラス A
クラス A は IP アドレスの先頭 1 ビットが「0」で始まる場合で、IP アドレスの先頭から 8 ビットまでがネットワーク部になります。これで表せる IP アドレスの範囲は 10 進数で表すと 0.0.0.0 ～ 127.255.255.255 になります。下位 24 ビットはホストアドレスとして割り当てられます。1 つのネットワークの中で割り当てることのできるホストアドレスは 16,777,214 個になります▼。
> ▼クラス識別ビットを除く 2 ビット。
> ▼クラス A のアドレス数の計算については付 2.1 項を参照。
#### ■ クラス B
クラス B は IP アドレスの先頭 2 ビットが「10」で始まる場合で、IP アドレスの先頭から 16 ビットまでがネットワーク部になります。これで表せる IP アドレスの範囲は 10 進数で 128.0.0.0 ～ 191.255.255.255 になります。下位 16 ビットはホストアドレスとして割り当てられます。1 つのネットワークの中で割り当てることができるホストアドレスは 65,534 個になります▼。
> ▼クラス識別の 2 ビットを除く 14 ビット。
> ▼クラス B のアドレス数の計算については付 2.2 項を参照。
**図 4.13　IP アドレスのクラス**
各クラスは、IP アドレス先頭の数ビットでネットワーク部とホスト部の境界が決まります（網掛けがネットワークアドレス部）。
| クラス | 先頭ビット | ネットワーク部 | ホスト部 |
| --- | --- | --- | --- |
| クラス A | `0` | 1 + 7 ビット | 24 ビット |
| クラス B | `10` | 2 + 14 ビット | 16 ビット |
| クラス C | `110` | 3 + 21 ビット | 8 ビット |
| クラス D | `1110` | 4 + 28 ビット（マルチキャスト用） | ― |
```mermaid
flowchart LR
    subgraph クラスA["クラス A（先頭 0）"]
        A_N["ネットワーク部<br/>0 + 7ビット + 8ビット"] --- A_H["ホスト部<br/>8ビット + 8ビット"]
    end
    subgraph クラスB["クラス B（先頭 10）"]
        B_N["ネットワーク部<br/>10 + 6ビット + 8ビット"] --- B_H["ホスト部<br/>8ビット + 8ビット"]
    end
    subgraph クラスC["クラス C（先頭 110）"]
        C_N["ネットワーク部<br/>110 + 5ビット + 8ビット + 8ビット"] --- C_H["ホスト部<br/>8ビット"]
    end
    subgraph クラスD["クラス D（先頭 1110）"]
        D_N["1110 + 28ビット（グループ番号）"]
    end
```
#### ■ クラス C
クラス C は IP アドレスの先頭 3 ビットが「110」で始まる場合で、先頭から 24 ビットまでがネットワーク部になります。これで表せる IP アドレスの範囲は 10 進数で表すと 192.0.0.0 ～ 223.255.255.255 になります。下位 8 ビットはホストアドレスとして割り当てられます。1 つのネットワークの中で割り当てることのできるホストアドレスは 254 個になります▼。
> ▼クラス識別ビットを除く 2 ビット。
> ▼クラス C のアドレス数の計算については付 2.3 項を参照。
#### ■ クラス D
クラス D は IP アドレスの先頭 4 ビットが「1110」で始まる場合で、IP アドレスの先頭から 32 ビットまでがネットワーク部になります。これを 10 進数に直せば、224.0.0.0 ～ 239.255.255.255 になります。クラス D にホストアドレスの部分はありません。このクラス D は、4.3.5 項で説明する IP マルチキャストに使われます。
> ▼クラス識別ビットを除く 28 ビット。
#### ■ IP ホストアドレス割り当て上の注意
IP アドレスのホスト部を割り当てる場合には注意しなければならないことがあります。それは、ホスト部をビットで表したときに、すべてのビットを 0 にすることやすべてのビットを 1 にすることができないということです。ホスト部のすべてのビットが 0 というのは、ネットワークアドレスを表す場合や IP アドレスが分からない場合に使われることになっていて通信は利用できません。また、ホスト部のすべてのビットが 1 のアドレスは、ブロードキャストアドレスとして使われます。
このため IP アドレスのホスト部に割り当てられる数は、この 2 つを引いた数、たとえばクラス C であれば 2⁸ − 2 = 254 個となります。
### 4.3.4　ブロードキャストアドレス
ブロードキャストアドレスは、同一リンクに接続されたすべてのホストにパケットを送信するためのアドレスです。IP アドレスのホスト部のビットをすべて 1 にすると、ブロードキャストアドレスになります。たとえば、172.20.0.0/16 を 2 進数で表現すると、
```javascript
10101100.00010100.00000000.00000000   （2 進数）
```
になります。このアドレスのホスト部のビットをすべて 1 にしたものがブロードキャストアドレスです。
```javascript
10101100.00010100.11111111.11111111   （2 進数）
```
このアドレスを 10 進数で表現すると、172.20.255.255 になります。
#### ■ 2 つのブロードキャスト
ブロードキャストには、ローカルブロードキャストとダイレクトブロードキャストの 2 つがあります。
自分が属しているリンクへのブロードキャストが、ローカルブロードキャストです。たとえば、ネットワークアドレスが 192.168.0.0 の場合、ブロードキャストアドレスは 192.168.0.255 となります。このブロードキャストアドレスが設定された IP パケットはルーターで遮断されるため、192.168.0.0 以外の異なるリンクには到達しません。
異なる IP ネットワークへのブロードキャストには、ダイレクトブロードキャストアドレスを指定します。たとえば、192.168.0.0/24 内のホストが宛先 IP アドレスに 192.168.1.255 に IP パケットを送信したとします。このパケットを受信したルーターは、IP パケットを目的のネットワーク 192.168.1.0/24 に転送します。これにより 192.168.1.1 ～ 192.168.1.254 までのすべてのホストにパケットを送ることができます。
> ▼ダイレクトブロードキャストはセキュリティ上の問題があるため、ルーターで転送されないように設定されている場合がある。
**図 4.14　ローカルブロードキャストとダイレクトブロードキャスト**
```mermaid
flowchart LR
    subgraph LB["① ローカルブロードキャスト"]
        direction LR
        A1["ホストA / B / C<br/>192.168.0.0/24"] -->|"① 宛先 192.168.0.255"| R1["ルーター<br/>（遮断）"]
        R1 -.->|到達しない| D1["192.168.1.0/24<br/>ホストD / E / F"]
    end
    subgraph DB["② ダイレクトブロードキャスト"]
        direction LR
        A2["ホストA / B / C<br/>192.168.0.0/24"] -->|"② 宛先 192.168.1.255"| R2["ルーター<br/>（転送）"]
        R2 -->|到達する| D2["192.168.1.0/24<br/>ホストD / E / F 全員"]
    end
```
> ① のパケットは 192.168.1.0/24 のネットワークへは到達しない（ローカルブロードキャスト）。
② は 192.168.1.0/24 のネットワーク指定のブロードキャストパケット（ダイレクトブロードキャスト）。
### 4.3.5　IP マルチキャスト
#### ■ 同時送信で効率アップ
**図 4.15　ユニキャスト、ブロードキャスト、マルチキャストの通信**
```mermaid
flowchart TB
    subgraph U["ユニキャストの場合"]
        US["送信元"] -->|個別に送信| UR["ルーター"] --> UD["特定のホストへ 1 つずつ"]
    end
    subgraph B["ブロードキャストの場合"]
        BS["送信元"] --> BR["ルーター<br/>（ブロードキャストは転送しない）"] --> BD["同一セグメントの全ホスト"]
    end
    subgraph M["マルチキャストの場合"]
        MS["送信元"] --> MR["ルーター<br/>（マルチキャストパケットを複製）"] --> MD["グループに属するホストのみ"]
    end
```
マルチキャストは、特定のグループに所属するすべてのホストにパケットを送信するために利用されます。IP をそのまま利用するため、信頼性は提供されません。
マルチメディアアプリケーションの発展により、複数のホストへ同時にデータを送信して、通信効率を向上させることへの要求が高まっています。テレビ会議システムなどでは 1 対 N、N 対 N の通信が行われ、1 対 1 の通信に比べると同じデータを複数のホストへ送信することが増えます。
マルチキャスト機能が使用されるまではブロードキャストで全端末にパケットを送信し、受信したホストの IP より上の層で自分に必要なデータか否かの判断を行い、必要であれば受け取り、必要でなければ破棄する方法が使われていました。
しかし、このやり方では、関係のないホストやネットワークにまで影響を与え、ネットワーク全体のトラフィックも大きくなってしまいます。また、ブロードキャストはルーターを越えないので、異なるセグメントにも同じパケットを送りたい場合には別の仕組みを使わなければなりません。そこで、ルーターも越えることができ、必要としているグループのみにパケットを送信するマルチキャスト機能が使われるようになりました。
#### ■ IP マルチキャストとアドレス
IP マルチキャストには、クラス D の IP アドレスを使用します。したがって、先頭から 4 ビットまでが「1110」であればマルチキャストアドレスとして認識されます。そして残りの 28 ビットがマルチキャストの対象となるグループ番号になります。
**図 4.16　マルチキャストアドレス**
```mermaid
flowchart LR
    P["1110<br/>（先頭 4 ビット）"] --- G["グループ番号<br/>（残り 28 ビット）"]
```
IP マルチキャストアドレスは、224.0.0.0 から 239.255.255.255 までの範囲になります。このうち 224.0.0.0 から 224.0.0.255 までは経路制御されず、同一リンク内でもマルチキャストになり、それ以外のアドレスは全ネットワークのグループのメンバーに到達します▼。
> ▼生存時間（TTL）を利用して到達範囲を限定することもできる。
また、すべてのノード（ホストおよびルーター）は 224.0.0.1、すべてのルーターは 224.0.0.2 のグループに属する必要があります。このようにマルチキャストアドレスの中には、用途が決められているものがあります。代表的なものを表 4.1 に示します。
IP マルチキャストを使って実用的な通信をしようとすると、IGMP▼ などの仕組みが必要になります。これについては、5.8.2 項で説明します。
> ▼IGMP
Internet Group Management Protocol
**表 4.1　用途が決められている代表的なマルチキャストアドレス**
| アドレス | 内容 |
| --- | --- |
| 224.0.0.1 | サブネット内のすべてのシステム |
| 224.0.0.2 | サブネット内のすべてのルーター |
| 224.0.0.5 | OSPF ルーター |
| 224.0.0.6 | OSPF 指名ルーター |
| 224.0.0.9 | RIP2 ルーター |
| 224.0.0.10 | EIGRP ルーター |
| 224.0.0.11 | Mobile-Agents |
| 224.0.0.12 | DHCP サーバー／リレーエージェント |
| 224.0.0.13 | すべての PIM Routers |
| 224.0.0.14 | RSVP-ENCAPSULATION |
| 224.0.0.18 | VRRP |
| 224.0.0.22 | IGMP |
| 224.0.0.251 | mDNS |
| 224.0.0.252 | Link-local Multicast Name Resolution |
| 224.0.0.253 | Teredo |
| 224.0.1.1 | NTP Network Time Protocol |
| 224.0.1.8 | SUN NIS+ Information Service |
| 224.0.1.22 | Service Location (SVRLOC) |
| 224.0.1.33 | RSVP-encap-1 |
| 224.0.1.34 | RSVP-encap-2 |
| 224.0.1.35 | Directory Agent Discovery (SVRLOC-DA) |
| 224.0.2.2 | SUN RPC PMAPPROC CALLIT |
### 4.3.6　サブネットマスク
#### ■ クラスにはむだが多い
ネットワーク部が同じコンピュータは、すべて同一のリンクに接続しなければなりません。たとえばクラス B の IP ネットワークを構築したとすると、1 つのリンク内に 6 万 5 千台のホストを接続することが可能になります。しかし、1 つのリンクに 6 万 5 千台ものコンピュータを接続することはありえるでしょうか▼？ これは、現実的なネットワーク構成ではありません。
> ▼IoT や制御システムではこのような構成になることもある。
クラス A やクラス B をそのまま使うのは、非常にむだなことになります。インターネットが大きくなるにつれてネットワークアドレスが不足し、クラス A やクラス B、クラス C をそのまま使うことは許されなくなり、むだを小さくする仕組みが導入されました。
#### ■ サブネットワークとサブネットマスク、ネットワークプレフィックス
現在、IP アドレスを利用するときは、ネットワーク部とホストの切れ目はクラスに縛られません。サブネットマスクと呼ばれる識別子が導入され、クラス A やクラス B、クラス C の IP ネットワークを小さく区切るサブネットワークアドレスが利用されます。これは、クラスごとに決まるホスト部を物理ネットワークに分割できるようにする仕組みです。
サブネットマスクの導入により、IP アドレスは 2 つの識別子で表されるようになりました。1 つは IP アドレスで、もう 1 つはネットワーク部を表すサブネットマスク（サブネットワークマスク、ネットマスク）です。サブネットマスクを考えるときには 2 進数で考えます。サブネットマスクは IP アドレスと同じ 32 ビットの正整数で、IP アドレスのネットワーク部を表すビットと同じ桁の部分が 1 になり、ホスト部を表すビットは 0 になります。これにより、クラスに縛られずに IP アドレスのネットワーク部を決めることが可能になります。サブネットマスクは、IP アドレスの上位ビットから連続していなければなりません。
> ▼サブネットマスクが連続するビットでなければならないのは上位ビットからの連続で、かつて「飛び」のアドレスも許されていたが、現在では許されない。
現在ではネットワークアドレスを表すには 2 通りの方法があります。たとえば 172.20.100.52 の上位 26 ビットがネットワークアドレスの場合の例を示します。1 つめは、
```javascript
IP アドレス            172. 20. 100.  52
サブネットマスク       255.255.255. 192

ネットワークアドレス   172. 20. 100.   0
サブネットマスク       255.255.255. 192

ブロードキャストアドレス 172. 20. 100. 63
サブネットマスク       255.255.255. 192
```
という具合に、IP アドレスとは別にサブネットマスクをそのまま記述する方法です。もう 1 つは、
```javascript
IP アドレス            172. 20. 100. 52   /26
ネットワークアドレス   172. 20. 100.  0   /26
ブロードキャストアドレス 172. 20. 100. 63   /26
```
という具合に、IP アドレスの後ろに「/」を書き、その後ろにネットワークアドレスが先頭から何ビットなのかを書く方法です▼。この表記法でネットワークアドレスを記述するときには最後の 0 を省略できます。たとえば 172.20.0.0/16 の場合には、172.20/16 と書いてもかまいません。
> ▼この表記法を「プレフィックス」と呼ぶ。
図 4.17 に、2 進数で表現した IP アドレスの構造をまとめます。
**図 4.17　サブネットマスクによりネットワーク部を柔軟に決定できる**
クラス B の IP アドレスを 10 ビットのサブネットマスクで定義した場合：
```javascript
IP アドレス            172.      20.      100.       52
                       10101100.00010100.01100100.00110100
                       └─ クラスによるネットワーク部 ─┘└ サブネットマスク
                                                       で延長されたNW部 ┘└ ホスト部
サブネットマスク       255.     255.      255.      192
                       11111111.11111111.11111111.11000000
                       └────── マスクされる部分 ──────┘└ マスクされない部分
ネットワークアドレス   10101100.00010100.01100100.00000000
ブロードキャストアドレス 172.    20.       100.       63
                       10101100.00010100.01100100.00111111
```
### 4.3.7　CIDR と VLSM
1990 年代半ばまでは、各組織への IP アドレスの割り付けはクラス単位で行われました。大規模なネットワークを構築する組織にはクラス A が配布され、小規模なネットワークを構築する組織にはクラス C が配布されました。クラス A は全世界で 128 及ぶ▼しか配布できず、クラス C は接続できるホストやルーターの数が最大で 254 になるため、多くの組織がクラス B を求めるようになりました。その結果、クラス B の絶対数が不足し、配布しつくしてしまう可能性が出てきました。
> ▼0, 16, 127 など、目的が決まっていて配布できないアドレスがある。
そこで、IP アドレスのクラス分けを廃止し、任意のビット長で IP アドレスを配布するようになりました。これを CIDR▼ と呼びます。CIDR は「クラスに縛られない組織間の経路制御」を意味します。組織間のルーティングプロトコルである BGP（7.6 節を参照）が CIDR に対応することで、クラスに縛られず IP アドレスが配布できるようになりました▼。
> ▼たとえばクラス B が配布される組織で、クラス B の絶対数が不足するときには、複数の IP アドレスを連結し、適正なサイズの IP アドレスが再配布された。
> ▼CIDR (Classless InterDomain Routing)
「サイダー」と発音する。
CIDR を適応することによって、連続する複数のクラス C アドレスを、1 つの大きなネットワークとして扱うことが可能になります。CIDR により、現在の IP（IPv4）のアドレスを有効利用できるようになると同時に、経路情報を集約して圧縮することが可能になります。
> ▼CIDR で結合するクラス C アドレスは、2 のべき乗個（2, 4, 8, 16, 32, …）でまとめることで、ビット区切りのよい境界を持つ必要がある。
> ▼経路情報の集約については 4.4.2 項を参照。
たとえば図 4.18 は、CIDR を適用し、203.183.224.1 から 203.183.225.254 までを 1 つのネットワークにまとめた例です（クラス C 2 個分）。
**図 4.18　CIDR の適用例（1）**
```javascript
203.183.224.0 / 23

11001011.10110111.1110000 0.00000001   （203.183.224.1）
11001011.10110111.1110000 1.11111110   （203.183.225.254）
└──────── ネットワーク部 ───────┘└─── ホスト部 ───┘
 8ビット + 8ビット + 7ビット = 23ビット（IP ネットワーク部）
 2⁹ = 510 → 510 個のホスト数（IP ホストアドレス部）
```
同様に、図 4.19 は、202.244.160.1 から 202.244.167.254 までを 1 つのネットワークとしてまとめています。これは、従来のクラス C ネットワーク 8 個を 1 つの IP ネットワークにまとめていることになります。
**図 4.19　CIDR の適用例（2）**
```javascript
202.244.160.0 / 21

11001010.11110100.10100000.00000001   （202.244.160.1）
11001010.11110100.10100111.11111110   （202.244.167.254）
└──────── ネットワーク部 ────────┘└── ホスト部 ──┘
 8ビット + 8ビット + 5ビット = 21ビット（IP ネットワーク部）
 2¹¹ − 2 = 2046 → 2046 個のホスト数（IP ホストアドレス部）
```
インターネットが CIDR に対応したばかりのときは、仕組み上、組織のネットワーク内ではネットワークアドレスの長さを統一しなければなりませんでした。つまり、/25 で決めたら組織内全部のネットワークアドレス長を 25 ビットに統一する必要があります。しかし、部署によってはホストが 500 台の組織もあれば 50 台の場合もあります。これを一律に /25 という同じネットワークアドレス長にそろえてしまうと、効率的なネットワークを構築することができません。組織内のネットワークでも、可変長のネットワークアドレスになる柔軟な IP アドレスの運用が必要になります。
組織内の部署ごとにネットワークアドレスを変えられるようにする仕組みが可変長サブネットマスク VLSM▼ です。これは組織内のルーティングプロトコルである RIP2（7.4.5 項）や OSPF（7.5 節）に変更することで実現しました。VLSM により、ホストが 500 台のネットワークは /23、50 台のネットワークでは /26 と割り振ることで、理論上には IP アドレスの使用率を 50% まで向上させることができます。
> ▼Variable Length Subnet Mask
CIDR や VLSM のような技術の登場により、グローバル IPv4 アドレスの絶対的な不足は一時的に解消されましたが、IPv4 アドレスの絶対数に限りがあることには変わりありません。4.6 節で説明する IPv6 など、IPv4 以外の方法を利用する場面も出てくることでしょう▼。
> ▼グローバル IPv4 アドレスの不足に対処する技術としては、NAT（5.6 節）や代理サーバー（1.9.7 項）などが使われている。
### 4.3.8　グローバルアドレスとプライベートアドレス
もともとインターネットでは、すべてのホストやルーターにユニークな IP アドレスを設定しなければなりませんでした。つまり図 4.20 の左側の図のようになっていました。同じ IP アドレスのホストが複数あると、送りたい宛先が 2 つのホストのどちらかが分からなくなってしまいます。受け取ったパケットに対して返信をするときも、同じ IP アドレスのホストが複数あると、どちらから送られてきたかが分からなくなってしまい、同じところに通信できなくなってしまいます。
ところが、インターネットの急速な普及により、IP アドレスが不足し始めました。ユニークな IP アドレスを割り当てていくと、IP アドレスを使い切ってしまう危険性が出てきました。
そこですべてのホストやルーターにユニークな IP アドレスを割り当てるのをやめて、必要なところに必要な数だけユニークな IP アドレスを割り当てるようになりました。つまり図 4.20 の右側の図のようになっています。
インターネットに接続しない独立したネットワークの場合には、そのネットワークの中で IP アドレスがユニークであればよく、インターネットとはユニークでない範囲で振ることができます。しかし、個々のネットワークで好き勝手に IP アドレスを使っては、問題を引き起こす場合もあります▼。そこで、私的なネットワークで利用できるプライベート IP アドレスが決められました。プライベート IP アドレスは次の範囲になります。
> ▼たとえば異なるネットワークをインターネットに接続することになったとき、間違ってインターネットに接続してしまうと、別々だったネットワークがお互いに接続される。
| 範囲 | プレフィックス | クラス |
| --- | --- | --- |
| 10.0.0.0 ～ 10.255.255.255 | (10/8) | クラス A |
| 172.16.0.0 ～ 172.31.255.255 | (172.16/12) | クラス B |
| 192.168.0.0 ～ 192.168.255.255 | (192.168/16) | クラス C |
この範囲に含まれる IP アドレスがプライベート IP アドレスで、この範囲外▼の IP アドレスはグローバル IP アドレスと呼ばれます▼。
> ▼クラス A へこの範囲では 8、127 は不要。
> ▼パブリックアドレスと呼ぶこともある。
プライベート IP アドレスは、当初、インターネットとの接続を考えないネットワークで利用されました。しかしその後、プライベート IP アドレスとグローバル IP アドレスの間でアドレスを変換する NAT▼ 技術が誕生して、プライベートアドレスを割り当てたホストでも、グローバル IP アドレスを割り当てているホストを介してインターネット上のホストと通信ができるようになりました。
> ▼5.6 節を参照。
現在では、家庭や学校、企業内ではプライベート IP アドレスを設定し、インターネットと接続するルーター（ブロードバンドルーター）や、インターネットに公開しているサーバーにだけグローバル IP アドレスを設定することが一般化しています。プライベート IP アドレスが付いているホストがインターネットと通信したい場合には、NAT によって通信することになります。
グローバル IP アドレスは、基本的にはインターネット全体でユニークである必要があります。プライベート IP アドレスはインターネット全体ではユニークではないものの、同一組織内でユニークであればよく、異なる組織では同じ IP アドレスが使われることになります▼。
> ▼IP ユニークさ（5.8.3 項）を使う場合はプライベート IP が複数のネットワークに割り当てられることになってしまうこともある。
このように、プライベート IP アドレスと NAT を組み合わせるのが現在のもっとも一般的な方法ですが、全体をグローバル IP アドレスで使うことに比べてさまざまな制限事項があります▼。これを解決するために IPv6 が作られました。IPv6 は特定用途での利用は始まっているものの、企業や各家庭の通信の置き換えには至っていません。このため IPv4 のグローバル IP アドレスが枯渇した現在は、数々の工夫を施して IPv4 と NAT を使い、なんとか間に合わせて運用されているのが現状です。
> ▼たとえば、アプリケーションヘッダやデータ部分で IP アドレスやポート番号を通知するようなアプリケーションの場合には、そのままではうまく通信できない。
**図 4.20　グローバル IP アドレスとプライベート IP アドレス**
```mermaid
flowchart TB
    subgraph L["すべての IP アドレスをグローバルにする場合"]
        L1["全ホストにグローバル IP を設定<br/>→ IP アドレスが足りない"]
    end
    subgraph R["現在のインターネット"]
        R1["プライベート IP"] --- RG["グローバル IP<br/>（ルーター／公開サーバーのみ）"]
        R2["プライベート IP"] --- RG
        RG --- NET["インターネット"]
    end
```
> 左：すべてのホストにグローバル IP アドレスを設定すると IP アドレスが足りない。
右：現在のインターネットは最小限のグローバル IP アドレスを設定する。
### 4.3.9　グローバル IP アドレスは誰が決める
グローバル IP アドレスは誰が管理して、誰が決めているのでしょうか？ グローバル IP アドレスは全世界的に ICANN▼ で一元管理されています。日本国内では JPNIC▼ がグローバル IP アドレスの割り当て機関として活動しています。
> ▼ICANN (Internet Corporation for Assigned Names and Numbers)
「アイキャン」と発音する。全世界の IP アドレスやドメインを管理する。
> ▼JPNIC (Japan Network Information Center)
「ジェイピーニック」と発音する。日本国内のインターネットの IP アドレスと AS 番号を管理している。
IP アドレスの申請について図示すると、図 4.21 のようになります。ユーザーは JPNIC から直接グローバル IP アドレスを取得しなければインターネットに接続できません。しかし現在では、ISP にインターネットへの接続を依頼すると、同時にグローバル IP アドレスも依頼することがほとんどです。この場合には、ユーザーに代わって ISP が JPNIC にアドレス割り当てを申請します。プロバイダでないような地域ネットワークなどに接続するときには、その地域ネットワークの運用者に相談する必要があります。
FTTH や ADSL などのインターネット接続サービスの場合、接続先のプロバイダのサーバーから IP アドレスが自動的に割り付与され、接続し直すたびに IP アドレスが変化する場合があります。この場合はプロバイダが IP アドレスを管理しているので、一般のユーザーは IP アドレスを申請する必要はありません。
IP アドレスを申請する必要があるのは、グローバルな固定 IP アドレスが必要な場合です。たとえば、インターネットに向けて複数のサーバーを公開したい場合などです。この場合、インターネットに公開するサーバーの台数分の IP アドレスが必要になります。
**図 4.21　IP アドレスの申請の流れ**
```mermaid
flowchart LR
    User["申請者"] -->|接続を依頼| ISP1["ISP"]
    ISP1 -->|割り当てを依頼| ISP2["ISP / IP アドレス管理指定事業者"]
    ISP2 -->|割り当て申請を代行| JPNIC["JPNIC"]
    JPNIC -.->|グローバル IP アドレスの割り当て| ISP2
```
> 申請者は ISP 経由で、特定のグローバル IP アドレスの割り当てを代行してもらう（JPNIC の members を参照）。
直接 JPNIC に申請して IP アドレスを取得した場合は、PI アドレス▼ という申請者本人に対して割り当てられる IP アドレスが付与され、ISP に依頼すると、PA アドレス▼ が付与されます。
> ▼集約については 4.4.2 項を参照。
> ▼PA アドレス (Provider Aggregatable Address)
> ▼PI アドレス (Provider Independent Address)
> ▼BGP については 7.6 節を参照。
ただし現在、LAN 側には 4.3.8 項で説明したプライベート IP アドレスを設定して、少数のグローバル IP アドレスを設定して代理サーバー（1.9.7 項参照）や NAT（5.6 節参照）を設置してインターネットと通信できるようにすることが一般的です。この場合には LAN 内の台数分でなくても、代理サーバーや NAT に割り当てる個数分の IP アドレスでよいことになります。
完全に自社内で閉じたネットワークなら、また、今後もインターネットへの接続をまったく考えていない場合には、プライベート IP アドレスを設定します。

### ip 後半(silver-lake/tech/net/in/`[ip.md](http://ip.md/)` から移行)
#### ■ WHOIS
インターネットは世界中の組織がつながって作られています。パケットはパケットリレーのように、さまざまな組織を通って届けられます。つまり、知っている人同士で通信していたとしても、そのパケットが流れる途中の関わる機器を管理している組織が必要で、普通は知りません。みんなで知って通信できるため、知る必要があります。
しかし、ときには障害が発生し、正常に通信できないことがあります。自分や通信相手の問題であれば、お互いに話し合って解決することもできますが、通信経路の途中に問題がある場合には次のようにしたらよいでしょう▼。
> ▼障害の調査としての究極は、平真の（パケットによる経路が判断できない、相手から特定のサイトに通信できない、特定のパターンのパケットを破壊してしまう、など。
このようなときに、ネットワーク技術者たちは ICMP パケット▼を見たり、traceroute▼ などのツールを活用したりすることで、異常が発生している装置や回線が誰の IP アドレスを突き止めようとします。IP アドレスが分かれば、その IP アドレスを管理している組織を調べて連絡を取り合えば、問題箇所への糸口が見えてきます▼。
> ▼ICMP は IP のトラブルシューティングに使うプロトコル。5.4 節を参照。
> ▼ICMP を利用して経由するルーターを調べるプログラム。←のコラムを参照。
> ▼インターネットには、問題が起きても、それを集中的に受ける総合的な相談窓口は存在しない。プロバイダを集めた窓口があるところはというに、ネットワーク管理者は問題の起きた、問題が起きている組織が管理を分担して、自分や組織が他組織に問題を分かって連絡を取り合わなければならない。
しかし、ここでも問題があります。「その IP アドレスを管理している人をどうやって知るか」という問題です。たとえば特定の IP アドレスから次第なパケットが大量に送られてきたとして、そのうらこのパケットに感染したホストか何かで、それを知らずに不正なパケットを送信し続けている可能性もあります。このような場合には、その IP アドレスを使用している組織の管理者に直接に対応してもらいたいわけですが、まずは IP アドレスからその組織を調べる必要があります。
このような問題を解決するために、インターネットでは古くから、ネットワークの情報から組織や管理者の連絡先を知るための方法が提供されてきました。これが WHOIS です。WHOIS は、IP アドレス、AS 番号、ドメイン名の割り当ての登録者、管理者に関する情報を検索できるようにしているサービスです。
> ▼`[ohmsha.co.jp](http://ohmsha.co.jp/)` のような、インターネットの住所を表す文字列。5.2.3 項を参照。
日本国内で使用されている IP アドレス、JP ドメイン名の場合、次のサイトからこれらの情報を得ることができます。
- IP アドレス：[https://www.nic.ad.jp/ja/whois/ja-gateway.html](https://www.nic.ad.jp/ja/whois/ja-gateway.html)
- ドメイン名：[https://whois.jprs.jp/](https://whois.jprs.jp/)
> ▼UNIX の場合、ターミナルから「whois -h `[whois.nic.ad.jp](http://whois.nic.ad.jp/)` IP アドレス」と入力しても検索できる。
> ▼UNIX の場合、ターミナルから「whois -h `[whois.jprs.jp](http://whois.jprs.jp/)` ドメイン名」と入力しても検索できる。
## 4.4　経路制御（ルーティング）
パケットを配送するときに利用されるのが、ネットワーク層のアドレス、すなわち IP アドレスです。しかし、IP アドレスだけではパケットを宛先の宛先のホストに届けることはできません。「この宛先の場合には、このパケットを次に送ればよい」という情報が必要です。4.2.2 項で説明したように、この情報が、経路制御表（ルーティングテーブル）です。IP では値はすべてのホストやルーターが、この経路制御表を持っています。ホストやルーターは、この経路制御表をもとにしてパケットの送信先を決定し、パケットを届けます。
この経路制御表を作成するには、管理者が事前に設定する方法と、ルーターがほかのルーターと情報を交換して自動的に作成する方法の 2 つがあります。前者をスタティックルーティング（静的経路制御）、後者をダイナミックルーティング（動的経路制御）と呼びます。ルーター同士で情報を交換し経路制御表を自動的に作る（ダイナミックルーティングの場合）には、ネットワークに接続されたルーター間で経路制御情報（ルーティングインフォメーション）のやり取りができるように、きちんとルーティングプロトコルを設定しなければなりません。
IP は、正しい経路制御表があるという前提で動作するように作られています。しかし、IP ではこの経路制御表を作成するプロトコルを定義していません。つまり、IP 自体には経路制御表を作る機能はなく、ルーティングプロトコルという、IP とは別のプロトコルが作成します。このルーティングプロトコルについては、第 7 章で説明します。
### 4.4.1　IP アドレスと経路制御（ルーティング）
IP アドレスのネットワーク部を利用して経路制御が行われます。図 4.22 に IP パケットの配送を示します。
経路制御表には、ネットワークアドレスと、次に転送すべきルーターのアドレスが書かれています。IP パケットを送信するときは、IP パケットの宛先 IP アドレスを調べて経路制御表から該当するルーターに配送します。経路制御表に一致するネットワークアドレスが複数ある場合には、一致するビット列が長いほうのネットワークアドレスを選択します▼。
> ▼Windows や UNIX の場合、経路制御表を表示させるには、コマンドプロンプトやターミナルから「netstat -r」「netstat -rn」と入力する。
> ▼この処理を「最長一致（longest match）」という。
たとえば、172.20.100.52 は、172.20/16 と 172.20.100/24 のどちらにもマッチします。この場合は、ビット列が長い 172.20.100/24 を選択します。また、次に配送すべきルーターのアドレスが記載されている場合にそのホストやルーター自身のネットワークアドレスが書かれている場合は、「宛先のホストが同一データリンクに接続されている」という意味になります▼。
> ▼宛先 IP アドレスがホストとルーターと同じデータリンクに接続されているときの経路制御の表現方法は、OS やルーターの機種ごとに異なっている。
**図 4.22　経路制御表と IP パケットの配送**
```mermaid
flowchart LR
    HostA["ホストA<br/>10.1.1.30/24"] --> R1["ルーターA<br/>経路制御表"]
    R1 --> R2["ルーターC<br/>経路制御表"]
    R2 --> R3["ルーターD<br/>経路制御表"]
    R3 --> HostB["ホストB<br/>10.1.2.10"]
```
> 各ルーターは経路制御表を参照し、宛先ネットワークごとに次のルーターへ配送する。デフォルトルート（0.0.0.0）はどの経路にもマッチしない場合の転送先。
#### ■ デフォルトルート
すべてのネットワークやサブネットの情報を経路制御表に持つともだが多くなります。このため、デフォルトルート（Default Route）▼ が利用されます。このデフォルトルートは、経路制御表に登録されているどのアドレスにもマッチしない場合の経路です。
> ▼デフォルトルートになっているルーターのことをデフォルトゲートウェイと呼ぶことがある。
デフォルトルートは、0.0.0.0 または default と記述します。0.0.0.0 は、0.0.0.0 という 1 つの IP アドレスを表しているわけではありません。「/0」ですから、IP アドレスを表していう部分はありません。0.0.0.0 という IP アドレスと誤解されるのを避ける意味もあって default と記述されることもありますが、コンピュータの内部やルーティングプロトコルでの経路情報の配送処理では 0.0.0.0 で処理されます。
> ▼サブネットマスク表記の場合は、IP アドレス 0.0.0.0、サブネットマスク 0.0.0.0 と記述する。
> ▼0.0.0.0 という IP アドレスを表すなら、0.0.0.0/32 と記述しなければならない。
#### ■ ホストルート
「IP アドレス /32」はホストルート（Host Route）と呼ばれます。たとえば 192.168.153.15/32▼ はホストルートです。これは、IP アドレスのすべてのビットを使って経路制御をするという意味です。このホストルートを使用すると、IP アドレスのネットワーク部ではなく、ネットワークインタフェースに付けた IP アドレスそのものに基づいて経路制御が行われます。
> ▼サブネットマスク表記の場合は、IP アドレス 192.168.153.15、サブネットマスク 255.255.255.255。
ホストルートは、何らかの都合によりネットワークアドレスによる経路制御を利用したくない場合などに使われます▼。
> ▼ただし、ホストルートを多用すると経路制御表が大きくなり、ルーターの負荷が増えてネットワークの性能が低下する原因となる場合があるので注意が必要。
#### ■ ループバックアドレス
同じコンピュータ内部のプログラムで通信したい場合に利用されるのがループバックアドレスです。ループバックアドレスには 127.0.0.1 という IP アドレスを使います。この 127.0.0.1 と同じ意味で、`[localhost](http://localhost/)` というホスト名も利用されます。このアドレスを利用した場合、パケットはネットワークには流れません。
#### ■ リンクローカルアドレス
ルーターを超えない同一リンク内の通信のために、169.254/16 のアドレスが使われることがあります。これは固定 IP が設定されていないホストで、DHCP による IP アドレスの取得ができなかったときに設定されることがあります。ホスト部はランダムに設定されます▼。このアドレスはリンクローカルアドレスと呼ばれ、ルーターによる転送を禁止されています。
> ▼IP アドレスが重ならないように、ARP で確認したうえで使用する IP アドレスを決定する。ARP については 5.3 節を参照。
### 4.4.2　経路制御表の集約
ネットワークアドレスのビットパターンを考えて階層的に配置すると、内部的には複数のサブネットワークから構成されていたとしても、外部には代表する 1 つのネットワークアドレスで経路制御をすることができます。このように、上手にネットワークを構築して経路制御情報を集約することで、経路制御表を小さくすることができます▼。
> ▼経路制御情報を集約することを経路アグリゲーション（Aggregation）ともいう。
たとえば図 4.23 では、集約する前は 6 個の経路制御情報が必要でしたが、集約後は 2 つに減っています。
**図 4.23　経路制御表の集約の例**
```mermaid
flowchart LR
    subgraph 集約前["集約前（ルーターCの経路制御表：6 個）"]
        B1["192.168.2.0/24 → ルーターA"]
        B2["192.168.2.0/24 → ルーターA"]
        B3["192.168.3.0/24 → ルーターB"]
    end
    subgraph 集約後["集約後（2 個）"]
        A1["192.168.2.0/23 → ルーターA"]
        A2["192.168.3.0/23 → ルーターB"]
    end
    集約前 ==> 集約後
```
> ルーター C は「192.168.2.0/24 と 192.168.3.0/23 のネットワークを知っていますよ」と集約して広報できる。
経路制御表を小さくできるのは大きな利点です。経路制御表が大きくなると、経路制御表の管理に多くのメモリ空間や CPU パワーが必要になります。また、検索に時間がかかるようになり、IP パケットの転送処理能力が落ちます。大規模で高性能なネットワークを構築する場合には、経路制御表をいかにして小さく保つかが課題の 1 つになります。
さらに経路の集約には、自分が知っている経路情報を周囲のルーターに伝える際に、その情報を少なく抑えるという重要な意味があります。図 4.23 の例では、ルーター C は自分が 192.168.2.0/24 と 192.168.3.0/23 というネットワークを知っていることを、「192.168.2.0/23 のネットワークを知っていますよ」と集約して広報できます。
## 4.5　IP の分割処理と再構築処理
### 4.5.1　データリンクによって MTU は違う
4.2.3 項で紹介したように、データリンクによって最大転送単位（MTU）が異なります。表 4.2 にいろいろなデータリンクの MTU を示します。データリンクによって MTU の大きさが違うのは、データリンクが目的に合わせて作られており、それぞれの目的にあった MTU の大きさが決められたからです。IP はデータリンクの上位層であり、データリンクの MTU の大きさに左右されることなく利用できなければなりません。4.2.3 項で述べたように、IP にはこのようなデータリンクごとに異なる性質を抽象化する働きがあります。
**表 4.2　いろいろなデータリンクの MTU**
| データリンク | MTU（オクテット） | Total Length（単位はオクテット、FCS 込み） |
| --- | --- | --- |
| IP の最大 MTU | 65535 | ― |
| Hyperchannel | 65535 | ― |
| IP over HIPPI | 65280 | 65320 |
| 16Mbps IBM Token Ring | 17914 | 17958 |
| IP over ATM | 9180 | ― |
| IEEE 802.4 Token Bus | 8166 | 8191 |
| IEEE 802.5Token Ring | 4464 | 4508 |
| FDDI | 4352 | 4500 |
| イーサネット | 1500▼ | 1518 |
| PPP（Default） | 1500 | ― |
| IEEE 802.3Ethernet | 1492 | 1518 |
| PPPoE | 1492 | ― |
| X.25 | 576 | ― |
| IP の最小 MTU | 68 | ― |
> ▼最近は、イーサネットであっても 1500 オクテットより大きな MTU が使われることがある。これを「Jumbo Frame（ジャンボフレーム）」と呼ぶ。サーバー機などの間で大きなデータを送るとき、Jumbo Frame に対応していれば効率よくデータを送ることができる。ジャンボフレームに対応するには、ルーターだけでなく、ブリッジ（スイッチング）もジャンボフレームに対応する必要がある。ジャンボフレームも IP の上位なので、ジャンボフレームを通過するフレームは 1500 オクテットより大きくなるので、IP フラグメントを避けたい場合には経路すべてのブリッジの MTU を大きく設定する必要がある。
### 4.5.2　IP データグラムの分割処理と再構築処理
ホストやルーターは、必要に応じて IP データグラムの分割処理（Fragmentation：フラグメンテーション）をしなければなりません。分割処理は、ネットワークにデータグラムを送信しようとしたときに、そのままの大きさでは転送できない場合に行われます。
**図 4.24　IP データグラムの分割処理と再構築処理**
```mermaid
flowchart LR
    Sender["送信元ホスト<br/>イーサネット（ジャンボフレーム）<br/>MTU=9000"] -->|"UDP ヘッダ + データ<br/>= 8220 オクテット"| Router["ルーター<br/>分割処理"]
    Router -->|"6 つの IP パケットに分割"| Receiver["受信先ホスト<br/>イーサネット MTU=1500<br/>（再構築処理）"]
```
> 途中の MTU が小さいネットワーク（1500）を通過するため、ルーターで分割（フラグメント）し、受信先ホストで再構築する。
図 4.24 は、ネットワークの途中で分割処理が行われる場合の例を示しています。この例では、MTU が 9000 オクテットのジャンボフレームのイーサネットと、MTU が 1500 オクテットの通常のイーサネットがルーターで接続されています。ここで送信ホストは受信ホストに向かって、IP ヘッダ + UDP ヘッダ + データ = 8220 オクテット）のパケットを送信しました。ルーターまではそのまま転送されますが、このままではルーターの先に転送できません。そこで、ルーターは IP データグラムを 6 つに分割してから送信します。この分割処理は、必要になるたびに何回でも繰り返されます▼。
> ▼分割処理は 1 オクテットの倍数単位で行われる。
分割された IP データグラムを元の IP データグラムに戻す再構築の処理は、終点の宛先ホストだけで行われます。途中のルーターは分割処理を行いますが、再構築処理は行いません。
これにはさまざまな理由がある。たとえば、分割された IP データグラムが同じ経路を通って届く保証はありません。そのため、途中で待っていてもパケットは届かないかもしれません。分割された断片が途中で失われてしまう別途しないかもしれません。さらに、途中で再構築しても、また別のルーターを通る分割処理をしなければならないかもしれません。結局、途中の各ルーターに大きな負荷をかけるだけで効率的でないということがわかります。このため、分割された IP データグラムの再構築処理を行うようにしているのです▼。
> ▼分割断片を再構築途中で待っている間に、一部のパケットが届かなくなって、再構築できないパケットが消滅していると小さなサイズの MTU のところで分割しながらたどり着くと 30 秒程度くらいに処理する。
### 4.5.3　経路 MTU 探索（Path MTU Discovery）
分割処理にはいくつかの欠点があります。1 つには、ルーターの処理が重くなることです。時代とともにネットワークの物理的な伝送速度がどんどん向上しています。そのため、ルーターはネットワークの伝送速度に合わせて高速化することが望まれています。しかしその一方で、セキュリティ向上のためのフィルタリング処理▼など、ルーターにしかできない処理が増えています。IP の分割処理もルーターにとって大きな負荷をなります。ですから可能なら、ルーターは分割処理をしたくないのです。
> ▼特定のパラメータを持った IP データグラムをルーターを通過させることによって、パケットの中身を制限する。送信元・宛先のIPアドレス、TCP や UDP のポート番号、TCP の SYN フラグや ACK フラグなどがある。
2 つめの理由は、分割処理をすると、分割された断片の 1 つが失われても元の IP データグラムのすべてが失われてしまうことです。この例から考えると、最小限の TCP では分割されない小さなサイズ▼でパケットを送信していました。分割の手間がない反面、相互の効率が悪くなります。
> ▼TCP に含まれるデータを 536 オクテットや 512 オクテットにする。
これらの欠点を避けるための技術が、経路 MTU 探索（Path MTU Discovery▼）です。経路 MTU（PMTU：Path MTU）とは、送信先ホストから宛先ホストまで分割処理が必要にならない最大の MTU のことです。つまり、経路に存在するデータリンクの最小の MTU になります。経路 MTU 探索は、経路 MTU を発見し、送信元のホストで経路 MTU の大きさにデータを分割してから送信する方法です。経路 MTU 探索を行えば、途中のルーターで分割処理をする必要がなく、また TCP も、より大きなパケットサイズでデータを送信できるようになります。経路 MTU 探索は、最近の多くの OS で実装されるようになりました。
> ▼PMTU と略されることもある。
**図 4.25　経路 MTU 探索の仕組み（UDP の場合）**
```mermaid
sequenceDiagram
    participant S as 送信元ホスト
    participant R as ルーター
    participant D as 受信先ホスト
    S->>R: IP データグラム（分割禁止フラグ ON）8192
    R-->>S: ICMP 到達不能（次の MTU 1500 を通知）
    Note over S: 経路 MTU を 1500 に更新
    S->>R: 1500 単位で分割して送信
    R->>D: 配送
```
> ① IP ヘッダの分割禁止フラグを設定する。ルーターでパケットは失われる。② ICMP により次の MTU の大きさを知る。③ UDP では再送処理を行わないため、アプリケーションが UDP の再送のメッセージを送信する。④ それを受け取った UDP がデータを 1 つずつ分割して送信する。（数字はデータの長さ、単位はオクテット）
経路 MTU 探索は、次のように処理されます。
まず送信ホストは、IP データグラムを送信するときに IP ヘッダ中の分割禁止フラグを 1 に設定します。これによって途中のルーターは、IP データグラムの分割処理が必要になったとしても、分割処理を行わずにパケットを破棄します。そして、ICMP 到達不能メッセージを使ってデータリンクの最小単位を送信ホストに通知します▼。
> ▼具体的には、ICMP 到達不能メッセージの分割要求（コード 4）パケットで通知される。ただし、古いルーターでは、この ICMP パケットに UDP の最小単位が入っていない場合があり、この場合には、送信ホストがパケットを推測する必要がある。通知が届かないこともある。
次回、同じ宛先に送信する IP データグラムから、ICMP によって通知された経路 MTU として使用します。送信ホストは、この値をもとにして分割処理を行います。この操作を行えば、受信ホストまでの経路 MTU が得られたことになります。なお、経路 MTU の値は多くの場合最低約 10 分間キャッシュされます。10 分間はまった経路 MTU の値を使い続け、10 分経過したらリンクの MTU をもとに再び経路 MTU 探索を始めます。
> ▼キャッシュ
何度も必要になりそうな情報を、しばらくの間、すぐに取り出せるところに記憶しておくこと。
TCP の場合には経路 MTU の大きさをもとに最大セグメント長（MSS）が断片再計算され、その値で再構築・ホストからデータの送信が行われます。そのため、TCP の場合には経路 MTU 探索を利用すると IP 層では分割処理が行われなくなります。TCP の MSS については 6.4.5 項で説明します。
**図 4.26　経路 MTU 探索の仕組み（TCP の場合）**
```mermaid
sequenceDiagram
    participant S as 送信元ホスト
    participant R as ルーター
    participant D as 受信先ホスト
    S->>R: TCP データ（分割禁止フラグ ON）8192
    R-->>S: ICMP 到達不能（次の MTU 1500 を通知）
    Note over S: 次の MTU 1500
    S->>R: MSS をもとに 1460 単位で送信（TCP では再送されない）
    R->>D: 配送
```
> ① IP ヘッダの分割禁止フラグを設定して送信する。ルーターでパケットは失われる。② ICMP により次の MTU の大きさを知る。③ TCP の再送処理が働く。④ 元の TCP のデータが分割されないようにする。⑤ 再構築は不要、データのみを TCP 層で再送する。
> ▼セキュリティ上の理由ですべての ICMP メッセージの受信を制限している組織があるが、これには問題がある。経路 MTU 探索が動作しなくなるため、エンドユーザーは何も分からず、相手と通信ができたりできなかったりの状態になる。
> ▼罫しくは 6.4.5 項で説明するが、TCP はコネクション確立時に MTU の小さい側に合わせてパケット長を決める仕組みがある。このため、このホストワークの場合には朝には分割処理は発生しない。しかし、ルーターが 2 つ以上だ、双方の MTU が 9000 で真ん中のネットワークが 1500 の場合は、この部分は IP データグラムの分割処理という現象が発生する。
## 4.6　IPv6（IP version 6）
### 4.6.1　IPv6 が必要な理由
IPv6（IP version 6）は、IPv4 アドレスの枯渇問題を根本的に解決するために標準化されたインターネットプロトコルです。IPv4 のアドレスは 4 オクテット長（32 ビット）でした。これが IPv6 では 4 倍の 16 オクテット長（128 ビット）になります▼。
> ▼この拡張、理論上では、IPv6 で接続できるアドレス数は、IPv4 の 2ⁿ − 7.923 × 10²⁸ 倍になる。
すでに運用している IP プロトコルを移行することは膨大な手間と時間のかかる作業です。インターネットに接続しているホストやルーターのすべての IP を変更しなければならないからです。現代のように、インターネットが応く普及してしまうと、すべての IP プロトコルスタック▼を入れ替えることはとても難しくなります。
> ▼プロトコルスタック
モジロトコルの仕組みを実現するプログラムが段階ものの実装のこと。
このような背景もあり、IPv6 ではアドレス枯渇の問題を解決するだけでなく、IPv4 にある不満の多くを一挙に解消しようとしています。さらに、IPv4 と IPv6 で相互に通信できるような互換性も持たせる努力が払われています▼。
> ▼ドットリング（5.7 節）や、デュアルスタック（5.6.3 項）など。
### 4.6.2　IPv6 の特徴
IPv6 には次のような特徴があります。これらの機能の一部は IPv4 でも提供されています。しかし、IPv4 の機能が組み込まれた OS なども、すべての実装でこれらの機能が標準提供されているわけではないため、利用できない機能や、管理者が苦労しなければ実現できない機能もあります。IPv6 では、これらをほぼ必須の機能として提供しようとしているため、管理者の苦労が減るはずです▼。
> ▼これらの IPv6 での運用を補完する点、IPv4 でも実現できているものは、考え方を見直すと提供できる場合もある。
- IP アドレスの拡大と経路制御副表の集約
  - IP アドレスの構造をインターネットに適した階層構造にする。そしてアドレス構造に適するように IP アドレスを計画的に配布し、経路制御表ができるだけ大きくならないようにする。
- パフォーマンスの向上
  - ヘッダ長を固定（40 オクテット）し、ヘッダチェックサムを省くなど、ヘッダの構造を簡素化して、ルーターの負荷を減らす。
  - ルーターに分割処理をさせない（経路 MTU 探索を利用して送信元のホストが分割処理をする）。
- プラグ & プレイ機能を必須にする
  - DHCP サーバーがなくても IP アドレスを自動的に割り当てる。
- 認証機能や暗号化機能を採用する
  - IP アドレスの偽造に対するセキュリティ機能の提供や、盗聴防止機能を提供する（IPsec）。
- マルチキャスト、Mobile IP の機能を拡張機能として定義
  - マルチキャストや Mobile IP 機能を IPv6 の必須機能としてうたんる定義する。これにより IPv4 では運用が難しかったマルチキャストや Mobile IP も、IPv6 ではスムーズに運用できると見込まれる。
### 4.6.3　IPv6 での IP アドレスの表記方法
IPv6 では IP アドレスは 128 ビット長になります。これで表せる数字は、38 桁（2¹²⁸ ≒ 約 3.40 × 10³⁸）です。これは天文学的な数字で、想像を絶する台数のホストやルーターに IPv6 アドレスを割り当てることができます。
IPv6 の IP アドレスを 2 進数で書くと、16 個の数字が並びます。これでは記述が非常に面倒です。このため、IPv6 では IPv4 とは別の表記方法を利用します。128 ビットの IP アドレスを 16 ビットごとに区切ります。それを「:（コロン）」で区切って 16 進数で表記します。また、0 が 2 つ以上連続して続く場合のは 0 を省略し、コロンを 2 つ続けて（::）表すことも可能です。ただし、コロンを 2 つ続ける省略表記は 1 つの IP アドレスで 1 カ所しか許されません。
IPv6 ではできるだけ簡単に IP アドレスを記述できるように工夫されていますが、これが IP アドレスが長くなると人間が覚えるのはなかなか難しいことになります。
- IPv6 による IP アドレスの表記例（FEDC:BA98:7654:3210:FEDC:BA98:7654:3210）
  - 2 進数による表現
```javascript
    1111111011011100:1011101010011000:0111011001010100:0011001000010000:
    1111111011011100:1011101010011000:0111011001010100:0011001000010000
```
- 16 進数による表現
```javascript
    FEDC:BA98:7654:3210:FEDC:BA98:7654:3210
```
- IPv6 による IP アドレスの省略例
  - 2 進数による表現
```javascript
    0001000010000000:0000000000000000:0000000000000000:0000000000000000:
    0000000000001000:0000100000000000:0010000000001100:0100000101111010
```
- 16 進数による表現
```javascript
    1080:0:0:0:8:800:200C:417A
            ↓
    1080::8:800:200C:417A   （省略時）
```
### 4.6.4　IPv6 アドレスのアーキテクチャ
IPv6 では、IPv4 のクラスのように、IP アドレスの先頭のビットパターンで IP アドレスの種類を区別します。
インターネットを介した通信では、グローバルユニキャストアドレスが使われます。
グローバルユニキャストアドレスはインターネット内で一意（ユニーク）に決まるアドレスで、正式に割り当てを受けた IP アドレスを使う必要があります。
制御系ネットワークなど、直接インターネットと通信することを想定していないプライベートネットワークの場合には、ユニークローカルアドレスを使うことができます。ユニークローカルアドレスは、アルゴリズムに従って生成した乱数をアドレスに含める必要がありますが、IPv4 のプライベートアドレスと同じように自由に使うことができます。
ルーターがないネットワークなど、イーサネットの同一セグメント内だけで通信するときには、リンクローカルユニキャストアドレスを使うことができます。
複数の種類の IP アドレスが利用できるように環境が構築されている場合には、同一リンク内でもグローバルユニキャストアドレスやリンクローカルユニキャストアドレスを使った通信ができます。
IPv6 では、これらの IP アドレスを 1 つの NIC に複数同時に割り当てることができ、必要に応じてこれらの IP アドレスを使い分けることになります。
**図 4.27　IPv6 での通信**
```mermaid
flowchart TB
    subgraph Internet["インターネット"]
        GUNI["グローバルユニキャストアドレスによる通信"]
    end
    Internet --- Router["ルーター"]
    subgraph Org["同一の会社内"]
        Router --- Hub["ハブ"]
        Hub --- H1["ホスト"]
        Hub --- H2["ホスト"]
    end
    H1 -. "ユニークローカルアドレスによる通信" .- H2
    H1 -. "リンクローカルユニキャストアドレスによる通信" .- H2
```
> グローバルユニキャスト／ユニークローカル／リンクローカルユニキャストの各アドレスを、1 つの NIC に複数同時に割り当てて使い分けることができる。
**表 4.3　IPv6 のアドレスアーキテクチャ**
| 用途 | 先頭ビットパターン | プレフィックス |
| --- | --- | --- |
| 未定義 | 0000…0000（128 ビット） | ::/128 |
| ループバックアドレス | 0000…0001（128 ビット） | ::1/128 |
| ユニークローカルアドレス | 1111 110 | FC00::/7 |
| リンクローカルユニキャストアドレス | 1111 1110 10 | FE80::/10 |
| マルチキャストアドレス | 1111 1111 | FF00::/8 |
| グローバルユニキャストアドレス | （その他全部） |  |
### 4.6.5　グローバルユニキャストアドレス
**図 4.28　グローバルユニキャストアドレスのフォーマット**
```javascript
| グローバルルーティングプレフィックス (n) | サブネットID (m) | インタフェースID (128 − n − m) |
|  ← 広域ネットワーク →                  | ← サイト内 →     | ← インタフェースの識別子 →      |
```
グローバルユニキャストアドレスは、全世界で一意に決まるアドレスという意味です。インターネットへの通信や組織内の通信など、もっとも一般的に利用される IPv6 アドレスです。
グローバルユニキャストアドレスのフォーマットは図 4.28 のように定義されています。現在の IPv6 ネットワークで使われているフォーマットは、n = 48、m = 16、128 − n − m = 64 になっています。つまり、上位 64 ビットがネットワーク部で残り下位 64 ビットがホスト部になっています。
通常、インタフェース ID には 64 ビット版の MAC アドレスをもとにした値が格納されます。ただし、MAC アドレスは機器固有の情報のため、通信相手に知られたくない場合もあります。この場合には MAC アドレスとは無関係な「一時アドレス」を付けることもできます。一時アドレスは乱数で作られ、定期的に変化するため、IPv6 アドレスから機器を特定にすることができます▼。どちらになるかは OS の実装や設定によります▼。
> ▼IEEE EUI-64 識別子と呼ばれる。
> ▼プライベートとして使用するパソコンの場合には一時アドレスが付けられることが多い。
### 4.6.6　リンクローカルユニキャストアドレス
**図 4.29　リンクローカルユニキャストアドレスのフォーマット**
```javascript
| 1111111010 | 54 ビット（0） | 64 ビット（インタフェースID） |
```
リンクローカルユニキャストアドレスは、データリンクの同一リンク内で一意に決まるアドレスという意味です。ルーターを介さない同一リンク内の通信で使用できます。通常、インタフェース ID は 64 ビット版の MAC アドレスが格納されます。
### 4.6.7　ユニークローカルアドレス
**図 4.30　ユニークローカルアドレスのフォーマット**
```javascript
| 1111110 L | 40 ビット（グローバルID） | 16 ビット（サブネットID） | 64 ビット（インタフェースID） |
```
> ※ L = 1：ローカルで割り当て／L = 0：未定義（将来のため）
※ グローバル ID：乱数で生成
ユニークローカルアドレスは、インターネットとの通信を行わない場合に利用されるアドレスです。
機械制御などの制御系ネットワークや、金融機関などの勘定系ネットワークなどインターネットとの通信を想定しない場合や、セキュリティを高めるためにインターネットとは NAT やゲートウェイ（プロキシ）経由で通信する企業内のネットワークなどに利用されます。
ユニークローカルアドレスは、インターネットとの接続を想定していませんが、できるだけ一意になるようにグローバル ID を乱数で決定します。この理由は、企業の合併や、業務の統合、効率化などにより、ユニークローカルアドレスで作られたネットワーク同士を接続する可能性があるからです。このような場合でも、できるだけ IPv6 アドレスを付け直さずにすむため互換性を保てるようにしているのです。
> ▼グローバル ID は必ずしも世界で一意に決まるわけではないため、まったく同一になる確率は、可能性は低い。
### 4.6.8　IPv6 での分割処理
IPv6 の分割処理は始点ホストでのみ行われ、ルーターは分割処理をしません。これは、ルーターの負荷を減らし、高速なインターネットを実現するためです。そのため、IPv6 においては経路 MTU 探索がほぼ必須の機能になっています。ただし、IPv6 では最小の MTU が 1280 オクテットと決められています。このため、組込システムなどシステムリソースに制約がある機器では経路 MTU 探索を実装せずに、IP パケットの送信時に 1280 オクテット単位で分割してから送信してもよいことになっています▼。
> ▼CPU の能力やメモリの容量など。
## 4.7　IPv4 ヘッダ
IP を利用して通信を行うためには、データに IP ヘッダが付けられて送信されます。この IP ヘッダには、IP プロトコルによってパケットの配送を制御するときに必要となる情報が格納されています。この IP ヘッダを見れば、IP が備えている機能の詳細を知ることができます。
**図 4.31　IP データグラムフォーマット（IPv4）**
```javascript
 0      4        8           14  16                          31
+-------+--------+-----------+----+---------------------------+
|Version|  IHL   | DSCP | ECN |        Total Length          |
| バー  |ヘッダ長 |差別化  ECN |        パケット長             |
| ジョン|        |サービス    |                              |
+-------+--------+-----------+----+------+-------------------+
|        Identification        |Flags|    Fragment Offset    |  IP
|        識別子                 |フラグ| フラグメントオフセット |  ヘッダ
+-----------------+------------+-----+----------------------+
|  Time To Live   |  Protocol  |    Header Checksum         |
|  生存時間        | プロトコル  | ヘッダチェックサム          |
+-----------------+------------+----------------------------+
|             Source Address（送信元アドレス）               |
+----------------------------------------------------------+
|          Destination Address（宛先アドレス）               |
+--------------------------------------------+-------------+
|            Options（オプション）              | Padding 詰め物|
+--------------------------------------------+-------------+
|  Data（TCP や UDP、ICMP などのトランスポート層のデータ）       |  IP
|                                                          |  ペイロード
+----------------------------------------------------------+
```
#### ■ バージョン（Version）
IP のヘッダのバージョン番号をここで表し、4 ビットで構成されます。現在の IP のバージョンは 4 なので、この値は「4」になります。なお、IP には表 4.4 のような番号が割り当てられていますが、IP のバージョン番号に関する最新の情報は次のところから得ることができます。
[https://www.iana.org/assignments/version-numbers](https://www.iana.org/assignments/version-numbers)
**表 4.4　IP ヘッダのバージョン番号**
| バージョン | 略称 | プロトコル名 |
| --- | --- | --- |
| 4 | IP | Internet Protocol |
| 5 | ST | ST Datagram Mode |
| 6 | IPv6 | Internet Protocol version 6 |
| 7 | TP/IX | TP/IX: The Next Internet |
| 8 | PIP | The P Internet Protocol |
| 9 | TUBA | TUBA |
#### ■ IP のバージョン番号
IPv4 の次の世代のインターネットプロトコルは、IPv6 とされています。なぜバージョン 4 の次がバージョン 6 なのでしょうか？
IP のバージョン番号は、普通のソフトウェア製品のバージョン番号とは少し意味合いが異なります。普通は新しくなるにつれてバージョン番号が大きくなっていき、最新のバージョンはいちばん大きなバージョン番号ということになります。しかしこれは、特定の会社や団体がソフトウェアを開発しているから実現できることなのです。
インターネットでは、IP をよりよくするために、複数の団体が独自に研究活動を進めています。そしてその団体がプロトコルを実験できるようにするため、IP のバージョン番号を順番に割り当てているのです。
実装と実践を重んじるインターネットでは、有益な提案の場合には、紙の上だけの提案ではなく実際に動作させて実験することが必要になります。このため、正式な標準として広く利用されることが決まっていないプロトコルでも、表 4.4 に示すように実験のためにいくつかの番号が割り当てられています▼。そして実際に実装しながら、よりよいものを標準として選択した結果、IP version 6（IPv6）として提案されていたプロトコルが次世代のプロトコルとして決定されたのです。つまり、IP のバージョンの数字の大小には特に大きな意味はないのです。
> ▼RFC750 に、INTERNET MESSAGE VERSIONS として 0〜4 のバージョン番号を割り当てたことが書かれている。バージョン 0〜3 は使われることがないため割り当てが解除された。
#### ■ ヘッダ長（IHL：Internet Header Length）
4 ビットで構成されます。IP ヘッダ自体の大きさをここで表します。単位は 4 オクテット（32 ビット）です。オプションを持たない IP パケットの場合は「5」という値が入ります。つまり、オプションなしの IP ヘッダの長さは 20 オクテットなので、4・5＝20 オクテットということになります。
#### ■ DSCP フィールド、ECN フィールド
**図 4.32　DSCP フィールド、ECN フィールド**
```javascript
 0   1   2   3   4   5      6   7
+-------------------------+-------+
|     DSCP フィールド       | ECN  |
|                         |フィールド|
+-------------------------+-------+
```
DSCP フィールド（Differentiated Services Codepoint）は初期の IP の中では TOS（Type Of Service）として定義されていた部分です（後述）。DiffServ▼ と呼ばれる品質制御で利用されます。
> ▼DiffServ について、詳しくは 5.8.5 項を参照。
ビット 3〜5 が 0 のとき、ビット 0〜2 はクラスセレクターコードポイントと呼ばれます。TOS の優先度と同じように全部で 8 つの品質制御のクラスを設定することができます。クラスによってどのような処理が行われるかは標準では決められていませんが、その値が大きいほど優先的に処理されるようになっています。ビット 1 がリンクは実験用またはローカル利用の設定になります。
ECN（Explicit Congestion Notification）はネットワークが込み合っていることを通知するためのフィールドで、2 つのビットから構成されます。
**表 4.5　ECN フィールド**
| ビット | 略称 | 意味 |
| --- | --- | --- |
| 6 | ECT | ECN-Capable Transport |
| 7 | CE | Congestion Experienced |
ビット 6 の ECT は、上位層のトランスポートプロトコルが ECN に対応しているかどうかを通知します。ルーターは、ECN が 1 になっているパケットを転送するとき、ふくそうが発生していたら CE を 1 にします▼。
> ▼ECN について、詳しくは 5.8.5 項を参照。
#### ■ サービスタイプ（TOS：Type Of Service）
DSCP、ECN の部分の 8 ビットの部分は、初期の IP ではサービスタイプ（TOS：Type Of Service）のフィールドとして定義されていました。送信している IP のサービス品質を表します。先頭ビットから次のような意味を持ちます。
**表 4.6　サービスタイプの各ビットの意味**
| ビット | 意味 |
| --- | --- |
| 0 1 2 | 優先度▼ |
| 3 | 最低限の遅延 |
| 4 | 最大限のスループット |
| 5 | 最大限の信頼性 |
| 6 | 最小限の経費 |
| (3〜6) | 最大限のセキュリティ |
| 7 | 未使用 |
> ▼0、1、2 の 3 ビットを用い、0〜7 の優先度を表す。0 が低優先で 7 が高優先。
しかしながら、これらの要求にあった制御機構を実装するのが難しいことや、不正に設定される恐れがあることなどから、TOS の運用はあまり普及しませんでした。現在では TOS フィールドは DSCP フィールドや ECN フィールドとして利用されています。
#### ■ パケット長（Total Length）
IP ヘッダと IP データを加えた IP パケット全体のオクテット長を表します。このフィールドは 16 ビット長なので、IP が運べる最大サイズは 65535（＝2¹⁶）オクテットになります。
図 4.2 に示したように最大サイズ（65535 オクテット）をそのまま運べるデータリンクはほとんどないし、どのようなデータリンクで使っていたとしても IP の仕様上必ず 65535 オクテット長までのパケットを送信できることになります。
#### ■ 識別子（ID：Identification）
16 ビットで構成されます。フラグメントを復元する際の識別子として使われます。同じフラグメントには同じ値、違うフラグメントには違う値になります。普通は IP パケットを 1 つ送るごとに 1 ずつカウントアップしていきます。また、IP が同じでも、宛先 IP アドレスや送信元 IP アドレス、プロトコルが別の数である場合、別のフラグメントとして処理されます。
#### ■ フラグ（Flags）
3 ビットで構成されます。パケットの分割に関する制御を指示します。各ビットには次のような意味があります。
**表 4.7　フラグの各ビットの意味**
| ビット | 意味 |
| --- | --- |
| 0 | 未使用。現在は 0 でなければならない。 |
| 1 | 分割してよいかどうかを指示する（don't fragment）。 0：分割可能／1：分割不可能 |
| 2 | 分割されたパケットの場合、最後のパケットか否かを示す（more fragment）。 0：最後のフラグメントパケット／1：途中のフラグメントパケット |
#### ■ フラグメントオフセット（FO：Fragment Offset）
13 ビットで構成されます。分割されたフラグメント▼ が元のデータのどこに位置していたかを示します。最初の値は 0 であり、FO フィールドは 13 ビットからなるので、8192（＝2¹³）まで表現できます。単位は 8 オクテットになるので、オリジナルデータの位置として示せる最大値は 8×8192＝65536 オクテットになります。
> ▼フラグメント（Fragment）
破片、断片の意味。この場合は、組み込みの分割された元データの破片を意味している。
#### ■ 生存時間（TTL：Time To Live）
8 ビットで構成されます。もともとの意味はこのパケットがネットワーク上に存在してよい時間（生存時間）を秒単位で示したものでした。実際のインターネットでは何回ルーターを中継してよいかという意味になります。ルーターを通過するたびに TTL は 1 つずつ減ります。0 になったらパケットは破棄されます▼。
> ▼TTL は 8 ビットなので、0〜255 の値を取ることになる。このため、ルーターを 255 回以上越えられない。これより少ない IP パケットがネットワークに長く滞在しすぎることを防止する効果もある。
#### ■ プロトコル（Protocol）
8 ビットで構成されます。IP ヘッダの次のヘッダのプロトコルが何であるかを示します。よく使われるプロトコルは表 4.8 のような番号が割り当てられています。
プロトコル番号の一覧表の最新情報は次のところから得ることができます。
[https://www.iana.org/assignments/protocol-numbers](https://www.iana.org/assignments/protocol-numbers)
**表 4.8　上位層のプロトコルに割り当てられる番号**
| 割り当て番号 | 略称 | プロトコル名 |
| --- | --- | --- |
| 0 | HOPOPT | IPv6 Hop-by-Hop Option |
| 1 | ICMP | Internet Control Message |
| 2 | IGMP | Internet Group Management |
| 4 | IP | IP encapsulation (IP in IP) |
| 6 | TCP | Transmission Control |
| 8 | EGP | Exterior Gateway Protocol |
| 9 | IGP | any private interior gateway (Cisco IGRP) |
| 17 | UDP | User Datagram |
| 33 | DCCP | Datagram Congestion Control Protocol |
| 41 | IPv6 | IPv6 |
| 43 | IPv6-Route | Routing Header for IPv6 |
| 44 | IPv6-Frag | Fragment Header for IPv6 |
| 46 | RSVP | Reservation Protocol |
| 50 | ESP | Encap Security Payload |
| 51 | AH | Authentication Header |
| 58 | IPv6-ICMP | ICMP for IPv6 |
| 59 | IPv6-NoNxt | No Next Header for IPv6 |
| 60 | IPv6-Opts | Destination Options for IPv6 |
| 88 | EIGRP | EIGRP |
| 89 | OSPFIGP | OSPF |
| 97 | ETHERIP | Ethernet-within-IP Encapsulation |
| 103 | PIM | Protocol Independent Multicast |
| 108 | IPComp | IP Payload Compression Protocol |
| 112 | VRRP | Virtual Router Redundancy Protocol |
| 115 | L2TP | Layer Two Tunneling Protocol |
| 124 | ISIS over IPv4 | ISIS over IPv4 |
| 132 | SCTP | Stream Control Transmission Protocol |
| 133 | FC | Fibre Channel |
| 134 | RSVP-E2E-IGNORE | RSVP-E2E-IGNORE |
| 135 | Mobility Header (IPv6) | Mobility Header (IPv6) |
| 136 | UDPLite | UDP-Lite |
| 137 | MPLS-in-IP | MPLS-in-IP |
#### ■ ヘッダチェックサム（Header Checksum）
16 ビット（2 オクテット）で構成されます。IP ヘッダのチェックサムを表します。チェックサムは、IP ヘッダが壊れていないことを保証するためのものです。チェックサムの計算は、まずチェックサムのフィールドを 0 にして、16 ビット単位で 1 の補数▼ の和を求めます。そして、求めた値の 1 の補数をチェックサムフィールドに入れます。
> ▼1 の補数
通常のコンピュータの整数演算では 2 の補数が利用される。チェックサムの計算に 1 の補数を用いるのは、計算が簡単で速いこと、相手のホストでも 1 の位に発する補数を計算することで、2 つの 0 表現を使い分けられるといった利点による。
#### ■ 送信元 IP アドレス（Source Address）
32 ビット（4 オクテット）で構成されます。送信元の IP アドレスを表します。
#### ■ 宛先 IP アドレス（Destination Address）
32 ビット（4 オクテット）で構成されます。宛先の IP アドレスを表します。
#### ■ オプション（Options）
可変長の長さを持ちます。通常はオプションフィールドは使用されませんが、テストやデバッグなどを行うときに使用されます。オプションには次のようなものがあります。
- セキュリティラベル
- ソースルート
- ルートレコード
- タイムスタンプ
#### ■ パディング（Padding）
詰め物とも呼ばれます。オプションを付けた場合、ヘッダが 32 ビットの整数倍にならないケースがあります。この場合、詰め物として「0」を入れ 32 ビットの整数倍にします。
#### ■ データ（Data）
データが入ります。IP の上位層のヘッダもすべてデータとして処理されます。
## 4.8　IPv6 のヘッダフォーマット
IPv6 の IP ヘッダフォーマットは、図 4.33 のようになります。IPv4 に比べて、IP アドレスのフィールドが巨大なほか大きな違いがあります。
IPv6 ではヘッダのチェックサムは省略されました▼。これは、ルーターの処理を軽減することが目的です。ルーターがパケットを転送するときにチェックサムの計算をする必要がなくなり、パケットの転送速度が向上します。
> ▼TCP や UDP は、チェックサムを計算するときに疑似ヘッダを使っているが、IPv6 では、アドレスやプロトコルのフィールドをチェックサムの対象にすることでチェックサムの計算をしている。詳しくは UDP や TCP の説明を参照。
また、分割処理のための識別子などはオプションになります。IPv6 のヘッダやオプションは、すべて 8 オクテット単位で構成されます。64 ビット CPU のコンピュータで処理しやすい構造にしたためです▼。
**図 4.33　IPv6 パケットフォーマット**
```javascript
 0    4        12                                          31
+-------+----------------+----------------------------------+
|Version|  Traffic Class |          Flow Label              |
| バー  |トラフィッククラス|         フローラベル               |
| ジョン|                |                                  |  IPv6
+-------+----------------+--------+----------+--------------+  ヘッダ
|     Payload Length（ペイロード長） | Next Header| Hop Limit   |
|                                  |次のヘッダ   |ホップリミット |
+----------------------------------+----------+--------------+
|                                                          |
|          Source Address（送信元アドレス／128 ビット）         |
|                                                          |
+----------------------------------------------------------+
|                                                          |
|        Destination Address（宛先アドレス／128 ビット）        |
|                                                          |
+----------------------------------------------------------+
|        Extensions（IPv6 拡張ヘッダ）                        |  IPv6
+----------------------------------------------------------+  ペイロード
|        Data（データ）                                       |
+----------------------------------------------------------+
```
#### ■ バージョン（Version）
バージョンフィールドは IPv4 と同じく 4 ビット長です。IPv6 のバージョンは 6 なのでその値は「6」になります。
#### ■ トラフィッククラス（Traffic Class）
IPv4 の TOS（Type Of Service）にあたるフィールドで、8 ビットの長さがあります。TOS は IPv4 で利用されたが定義があまりなく、ほとんど役にも立っていなかったので IPv6 のヘッダでは削除される予定でした。しかし、今後の研究の余地もあって復活しました。具体的には、IPv4 の TOS で廃止になった部分も含めて再定義し、DiffServ（5.8.5 項）などで使われることが検討されています。
#### ■ フローラベル（Flow Label）
品質制御（QoS：Quality of Service）に利用されることを想定したフィールドで、20 ビットの長さがあります。ただし、このフローラベルを利用してどのようなサービスが行われるかは、今後の課題となっています。フローラベルを利用しない場合には、すべて 0 で埋めることになっています▼。
> ▼詳しくは 5.8.4 項を参照。
品質制御を行う場合には、フローラベルを乱数で決定し、RSVP（Resource Reservation Protocol）などのプロトコルをセットアップするプロトコルを利用です。経路上のルーターは品質制御で扱う値などを設定することになります。そして品質制御をしたいパケットを送信するときは、RSVP で想定したフローラベルを付けて送信します。ルーターでは、通常の IP パケットはフローラベルが 0 になっていて品質制御は通常通りに処理されます▼。
> ▼RSVP およびフローラベルについて、詳しくは 5.8.4 項を参照。
> ▼品質制御を行うルーターでは、受信したパケットを集約して転送する必要がある。受信したパケットというのは、フローラベルとあて先 IP アドレスの 2 つで識別される。フローラベルを使うことで、ルーターは「高速に処理すること」が可能になる。
#### ■ ペイロード長（Payload Length）
ペイロード（Payload）はパケットのデータ部を意味します。IPv4 の TTL（Total Length）ではヘッダ部も含まれましたが、このペイロード長は IPv6 のヘッダ部を除いた長さを示しているものです。IPv6 のヘッダはオプションがなく固定であるため、オプションがあるときは、その分は拡張ヘッダ▼ として表されます。オプションを含めたデータの全長が Payload Length になります▼。
> ▼この拡張ヘッダは IPv6 本体のヘッダにヘッダ部を加えると、データの最大サイズは 65535 オクテットになる。しかし、含まれるオプションのデータが大きい場合、ジャンボグラム・オプションを使うことができる。
#### ■ 次のヘッダ（Next Header）
IPv4 におけるプロトコルフィールドにあたります。ただし、TCP や UDP などのプロトコルだけでなく、IPv6 の拡張ヘッダがある場合にはそのプロトコル番号が入ります。
#### ■ ホップリミット（Hop Limit）
8 ビットで構成されます。IPv4 の TTL と同じ意味で利用され、「通過できるルーターの数」を意味します。各ルーターを通過するたびに 1 つずつ減らされ、0 になったら IPv6 パケットは破棄されます。
#### ■ 送信元 IP アドレス（Source Address）
128 ビットで構成されます。送信元の IP アドレスを表します。
#### ■ 宛先 IP アドレス（Destination Address）
128 ビットで構成されます。宛先の IP アドレスを表します。
### 4.8.1　IPv6 拡張ヘッダ
IPv6 のヘッダは固定長で、オプションをヘッダ内に付け加えることはできません。その代わり、拡張ヘッダで機能を拡張できるようになっています。
拡張ヘッダは、IPv6 のヘッダと TCP や UDP のヘッダの間に挿入されます。IPv4 ではオプションの長さは 40 オクテットに制限されましたが、IPv6 ではこの制限はなくなりました。IPv6 では任意の数の拡張ヘッダを追加することができます。拡張ヘッダには次のプロトコルまたは拡張ヘッダを示すフィールドがあります。
IPv6 ヘッダには、識別子やフラグメントオフセットを格納するフィールドがありません。IP パケットを分割する場合には、拡張ヘッダを使うことになります。
**図 4.34　IPv6 拡張ヘッダ**
```mermaid
flowchart LR
    H["IPv6 ヘッダ"] --> E1["拡張ヘッダ<br/>（例：ルーティング）"] --> E2["拡張ヘッダ<br/>（例：フラグメント）"] --> T["TCP / UDP ヘッダ"] --> D["データ"]
```
> IPv6 ヘッダと TCP / UDP ヘッダの間に、任意の数の拡張ヘッダを挿入できる。
具体的には表 4.9 のような拡張ヘッダがあります。IPv6 パケットを分割する必要があるときには 44 のフラグメントヘッダが使われます。IPv6 で IPsec を使うときには、50、51 の ESP、AH が使われます。Mobile IPv6 では 135 の宛先オプションとモビリティーヘッダが使われます。
**表 4.9　IPv6 拡張ヘッダとプロトコル番号**
| 拡張ヘッダ | プロトコル番号 |
| --- | --- |
| ホップバイホップオプション（HOPOPT） | 0 |
| ルーティングヘッダ（IPv6-Route） | 43 |
| フラグメントヘッダ（IPv6-Frag） | 44 |
| ペイロードの暗号化（ESP） | 50 |
| 認証ヘッダ（AH） | 51 |
| ヘッダの終わり（IPv6-NoNxt） | 59 |
| 宛先オプション（IPv6-Opts） | 60 |
| モビリティーヘッダ（Mobility Header） | 135 |

### multicast の未掲載分(silver-lake/tech/net/in/`[multicast.md](http://multicast.md/)` から移行。他の行は既にこのページにある)
マルチキャストアドレスではクラスDアドレス(224.0.0.0 ～ 239.255.255.255)を使用します。この
　マルチキャストアドレスは、マルチキャストパケットを送信するスコープ(範囲)により3つに分類されます。

### network-notes(silver-lake/tech/net/in/`[network-notes.md](http://network-notes.md/)` から移行)
## network
**階層毎にどう関わるか**
IPアドレスを使ったルーティングやデータの転送を担当します。ピアツーピア通信やマルチキャストは、インターネット層でのアドレッシングやルーティングの要素と関わります。
IETF
RFC
プロトコルには様々な規模のものがあるが、階層化して人間にとって理解しやすすく整理している。
[Tailscale · Best VPN Service for Secure Networks](https://tailscale.com/)
(以下、リンク先ページは移行元サイトに存在せず参照できません)
`[network_layer [一番重い]](network%20b5ec9e90bcbf4ca8b9607f4aaf29490e/network_layer%20%5B%E4%B8%80%E7%95%AA%E9%87%8D%E3%81%84%5D%20d1824ab53ef147ef8f9b3d0f5afcfd5d.md)`
local~wide area-network: Lan~Wan(no clear definition)
$$line\_speed*[transmission\_efficiency\_OR\_line\_utilization]\\= data\_capacity / transmission\_time$$
(無線LANの暗号化方式については `[ni/network-notes.md](../ni/network-notes.md)` を、サーバの分類については `[app/network-notes.md](../app/network-notes.md)` を参照)
### Protocol
**internet_protocol_suite > OSI_reference_model**
node = host(IP_adressが付けられているが経路制御を行わない、end_nodeになる機器や機械・装置のこと) + router(IP_adressをつけられていて経路制御を行う機器)
conceptual framework for understanding networking
ISOが統一した。あくまで概念的なもの。
practical protocol suite for implementing networks

### nw-overview の未掲載分(silver-lake/tech/net/in/`[nw-overview.md](http://nw-overview.md/)` から移行。他の行は既にこのページにある)
The main difference between the intranet and the internet comes down to access. The internet is a global collection of computer networks. It's an open network, accessible to anyone with a device and an internet connection. In contrast, the intranet is a closed, online network, only accessible to company employees.
参考リンク一覧(旧サイト構成): `[リンク層](../ni/link.md)` / `[インターネット層](../in/internet.md)` / `[トランスポート層](../tp/transport.md)` / `[アプリケーション層](../app/application-layer.md)` / `[通信形態](../app/communication-methods.md)`

### nw-security(silver-lake/tech/net/in/`[nw-security.md](http://nw-security.md/)` から移行)
## Security in network
- アクセス管理とそのためのユーザ認証
  - ユーザ認証(ログインとログアウト)
    - ID and password
    - biometrics
    - one time password
    - call back
  - Access permission
  - 不正アクセス
    - social engineering
    /blog/cs/security/1000011708.png
    /blog/cs/security/1000011709.png
    /blog/cs/security/1000011710.png
  - 不正アクセスへの対策
    /blog/cs/security/1000011711.png
    /blog/cs/security/1000011712.png
3 threats in network
- Eavesdropping /ˈiːvzˌdrɒpɪŋ/
  盗聴
  データのやり取りを盗み読まれること
- Tampering /ˈtæmpərɪŋ/ or Data falsification /ˈdeɪtə ˌfɔːlsɪfɪˈkeɪʃən/
  改竄
  データをやり取り中に改ざんされること
- Impersonation /ɪmˌpɜːrsəˈneɪʃən/
  成りすまし
  第三者が正当な人物になりすまして データをやり取りすること
1. そもそもネットワークの仕組みを変える
  - ネットワークの内外を仕切る
    この機能のことをファイヤウォールという。
    ファイヤウォールを実現する仕組み
    パケットフィルタリング
    アプリケーションゲートウェイ(プロキシ)
    - ファイアウォールには、主に以下のような種類があります。
      それぞれ異なるレベルのセキュリティと監視機能を提供します.
      - 
        1. パケットフィルタリング型ファイアウォール
        概要: ネットワーク層で動作し、IPアドレスやポート番号に基づいて通信を許可または拒否します。
特徴: シンプルかつ高速で、特定のパケットだけをブロック可能。
欠点: 通信の内容までは確認できないため、高度な攻撃を防ぐことが難しい。
      - 
        1. ステートフルインスペクション型ファイアウォール
        概要: 各接続の状態を追跡し、許可された通信のみを許容するファイアウォール。
特徴: 接続の状態(開始、進行中、終了など)を管理し、より詳細なセキュリティを提供。
欠点: リソース消費が大きく、パフォーマンスに影響を与えることがある。
      (3. アプリケーション層ゲートウェイ型については `[app/nw-security.md](../app/nw-security.md)` を参照)
      - 
        1. 次世代ファイアウォール(NGFW)
        概要: 従来のファイアウォール機能に加え、侵入防止システム(IPS)やアプリケーションレベルの制御など、高度な機能を備えたファイアウォール。
特徴: トラフィックを詳細に分析し、高度な脅威を検出・防止可能。
欠点: 高価で、運用に高度な知識が必要。
      - 
        1. クラウドベースファイアウォール
        概要: クラウド上で提供されるファイアウォールで、複数の拠点やデバイスに対応する。
特徴: 物理的な制約がなく、スケーラブルで柔軟な管理が可能。
欠点: クラウド環境に依存するため、インターネット接続の問題が影響を及ぼす可能性がある。
      - 
        1. ホストベースファイアウォール
        概要: 各デバイスにインストールされるファイアウォールで、個々のコンピュータの通信を監視・制御する。
特徴: 端末ごとに細かい制御が可能。
欠点: 大規模なネットワークでは管理が複雑になる。
1. データ自体を加工する
  - 暗号化(against eavesdropping)
    データを暗号化する
    /blog/cs/security/1000011704.png
    /blog/cs/security/1000008250.png
    - 共通鍵暗号方式
      [https://youtu.be/vmRkn5JNqa0?si=g17i39aL6dxkWz2j](https://youtu.be/vmRkn5JNqa0?si=g17i39aL6dxkWz2j)
      1. Encrypt plain text
      1. 
      /blog/cs/security/1000008248.png
    - 公開鍵暗号方式
      [https://youtu.be/1jbQTIuDW8g?si=hCc01AENibbL785Y](https://youtu.be/1jbQTIuDW8g?si=hCc01AENibbL785Y)
      /blog/cs/security/1000008249.png
    - key pair
    - passphrase protection
  - ハッシュ関数(against tampering)
  - CA(Certification Authority)(against impersonation)
要は防災訓練
ペネトレーションテスト
ファジング

### ospf(silver-lake/tech/net/in/`[ospf.md](http://ospf.md/)` から移行)
## OSPF
OSPF ① Helloパケットによるネイバー関係の確立
OSPFでは隣接ルータとHelloパケットを交換することでネイバー関係を確立します。このHelloパケットは
マルチキャスト(224.0.0.5)で送信しています。ネイバーを認識するとネイバーテーブルに格納されます。
ネイバー確立後、ネイバー関係を維持する(存在を確認する)ために定期的にHelloパケットを送信します。
ルーティングプロトコルの特徴は、先に解説したリンクステート型ルーティングプロトコルの通りですが　この解説にOSPFを当てはめて詳細に解説します。
- OSPFv2(一般的にOSPFといえばこちらを指します)
  IPv4対応
- OSPFv3
  IPv6対応

### routing(silver-lake/tech/net/in/`[routing.md](http://routing.md/)` から移行)
IPは、routing_tableある前提のprotocolです。
IP_addressは住所です。
手紙(IP_datagram)は運ぶために、
[地図(routing_table)](https://app.notion.com/b/cs/nw/routing-table)
[運び方のルール(routing_protocol(not IP))](https://app.notion.com/b/cs/nw/)
hop_by_hop_routing
1hop: datalink_layer以下の機能のみを使って(source_mac/destination_macのみで)frameが伝送される1区間。つまり、あるhost/routerのNICからrouterの中継を経ずに到達できる隣接したhost/routerのNICまでの区間のこと。repeater/bridgeで繋げられることはあれど、router/gatewayで繋げられることはない。
AD HŌCな通信
---
IP_addressのnetwork_bitを利用してrouting
- Static_routing
  管理者が事前に設定
- Dynamic_routing
  Router同士が動的に設定
- IP_addressとの関係
  - Default_routing(ラストリゾート / last resort) `0.0.0.0/0` or `"default"`
    `0.0.0.0/0`Computer内部ではこのアドレスで処理される。
    `"default"`IP_adressと勘違いされないようにこのように書くこともある。
    すべてのネットワークを表しています。デフォルトルートをルーティングテーブルに登録しているルータには、未知のネットワークはありません。ただ、非常に大雑把な形で登録しています。
    そして、他に使えるルート情報がないときに最後にデフォルトルートを使ってパケットをルーティングします。
  - Host_route `IP_adress/32`
  - Loopback_adress`127.0.0.1`
    "`[localhost](http://localhost/)`"
    同じComputer内Program間の通信
  - Link_local_adress`169.254/16`
    Routerを超えない同一Link内の通信のため
    或いはDHCP(**d**ynamic **h**ost **c**onfiguration **p**rotocol)が割り当てられなかったりした時に。
IP_packet(IP_datagram)を適切なtargeted_nodeまで転送するために最適な経路を選択して転送すること。routingでは、経路選択や経路制御を行う。
IPの経路制御では
[Aggregation of Routing table](https://app.notion.com/p/8a38210fad5542b98550425b16d4dd8d)
[RIP](https://app.notion.com/p/a9fd1b11340b4e9885b5172865511b14)
[OSPF](https://app.notion.com/p/7c333123b62e4f6598a4e15891c62e6f)
[BGP](https://app.notion.com/p/5617127f4b53483d9edf21b6b49ae5da)
[MPLS](https://app.notion.com/p/960c0b0152504dc0bd035880f28e42e3)
[GARP(Gratuitous ARP)](https://app.notion.com/p/0610cb81cb2747e58c1aff6ff67f6301)
[Proxy ARP](https://app.notion.com/p/7eef476f35534306bd6389b2beb90790)

### arp(silver-lake/tech/net/ni/`[arp.md](http://arp.md/)` から移行)
## ARP(address_resolution_protocol)
MAC=ARP(IP)
TCP/IPネットワークでイーサネットフレームを送信するには、あて先のMACアドレスを指定する必要がある。ARPは、MACアドレスをあて先のIPアドレスから求めるためのプロトコル。
あて先MACアドレスが分からない場合、送信元はIPアドレスのMACアドレスを問い合わせるARPリクエストをブロードキャストで送信する。このリクエストに対して、指定されたIPアドレスを持っていないマシンは応答しないが、持っているマシンはMACアドレスを通知するARPリプライを返す。これにより、送信元はMACアドレスを入手でき、イーサネットフレームを作成できるようになる。
取得したMACアドレスは、IPアドレスとひも付けされてARPテーブルに保存される。以降のデータ通信は、ARPテーブルを参照して送信される。ただし、MACアドレスに割り振られたIPアドレスは変更されることがある。そこで、ARPテーブルでは保存する期間をARPキャッシュとして指定し、一定時間が経つとクリアして再度ARPリクエストを求める。ARPキャッシュのクリア時間はOSなどによって異なる。
　なお、ARPキャッシュの内容を表示するには、「arp -a」または「arp -e」のコマンドを、ARPキャッシュを強制的にクリアする場合は「arping -U IPアドレス」をWindowsのコマンドプロンプトなどで実行する。
IPv4ではARP
IPv6ではICMP.
Not only IP_adressMAC_adress is also necessay.
Destination_hostが同じdatalinkにないときはnext hopのrouterのmac_adressを調べることができる。
### System of ARP
How can MAC_adress be obtained?
**ARP_request**
1. Broadcast(to all hosts in that datalink) request_packet(知りたいhostのIP_adress) to destination
1. If
  1. 送られたIP_adressと一致する
→自分のMAC_adressを埋め込んでresponse_packet送信
  1. 送られたIP_adressと一致しない
→無視？
1. request_packet送った側もresponce_packet送った側も、お互いのMAC_adressはcacheする(毎回ARP通信しないで良くなる)。しばらくしてcacheを捨てる(MAC_adressが変わっても通信障害起こさないようになる)。
**ARP_responce**
---
## 5.3　ARP（Address Resolution Protocol）
IP アドレスが決まれば、宛先 IP アドレスに向けて IP データグラムを送信することができます。しかし、実際にデータリンクを利用して通信をするときには IP アドレスに対応した MAC アドレスが必要になります。
### 5.3.1　ARP の概要
ARP▼はアドレス解決のためのプロトコルです。宛先 IP アドレスを手がかりにして、次にパケットを受け取るべき機器の MAC アドレスを知りたいときに利用します。宛先のホストが同一リンク上にない場合には、次ホップのルーターの MAC アドレスを ARP で調べることになります。この ARP は IPv4 でのみ利用され、IPv6 では利用されません。IPv6 では ARP の代わりに ICMPv6 の近隣探索メッセージが利用されます。
> ▼ARP（Address Resolution Protocol）
「アープ」と呼ばれる。5.4 を参照。
### 5.3.2　ARP の仕組み
どのようにして MAC アドレスを知るのでしょうか。ARP では ARP 要求パケットと ARP 応答パケットの 2 種類のパケットを使用して MAC アドレスを知ります。
図 5.6 を見てください。今、ホスト A が同一リンク上のホスト B に IP パケットを送信したい状態だとします。ホスト A の IP アドレスは 172.20.1.1 で、ホスト B の IP アドレスは 172.20.1.2 ですが、ホスト A はホスト B の MAC アドレスを知りません。
**図 5.6　ARP の仕組み**
```mermaid
sequenceDiagram
    participant A as ホスト A<br/>（IP 172.20.1.1）
    participant Net as 同一リンク上の全ホスト・ルーター
    participant B as ホスト B<br/>（IP 172.20.1.2 / MAC 08:00:20:74:CE:EC）
    Note over A: ① 172.20.1.2 と通信したい
    A->>Net: ② ARP 要求パケット送信（ブロードキャスト）<br/>ターゲット IP アドレス＝172.20.1.2、MAC アドレス＝？
    Note over B: ③ 私の MAC アドレスを教えましょう
    B-->>A: ④ ARP 応答パケット送信<br/>172.20.1.2 の MAC アドレス＝08:00:20:74:CE:EC
```
ホスト A はホスト B の MAC アドレスを入手するために、最初に ARP 要求パケットをブロードキャストします。このパケットの中には MAC アドレスを知りたいホストの IP アドレスが入っています。つまり、ホスト B の IP アドレス、172.20.1.2 が入っています。ブロードキャストされたパケットは同一リンク上のすべてのホストやルーターが受信して処理することになります。そのため、ARP 要求パケットは同一セグメント上のすべてのホストやルーターが受信して、パケットの内容を解析します。目的の IP アドレスが自分の IP アドレスに該当する場合には、自分の MAC アドレスを埋めた ARP 応答パケットをホスト A に返送します。
要約すると、IP アドレスから MAC アドレスを知るために送信するのが ARP 要求パケット▼で、自分の MAC アドレスを教えるために返送するのが ARP 応答パケットです。この ARP によって IP アドレスから MAC アドレスを検索することができ、リンク内で IP による通信をすることが可能になります。ARP によるアドレスの解決は動的に行われます。そのため、TCP/IP によってネットワークを構築または通信するときには MAC アドレスを意識する必要はなく、IP アドレスのみを考えればよいことになります。
> ▼ARP 要求パケットを相手に自分の MAC アドレスを教える働きがある。
通常 ARP によって取得した MAC アドレスは数分間キャッシュ▼されます。IP データグラムを 1 つ配送するたびに ARP 要求パケットを送信するのでは、トラフィックが増加してしまいます。そこで、ARP により MAC アドレスを取得したらしばらくの間はその IP アドレスと MAC アドレスの関係を記憶▼します。同じ IP アドレス宛の場合は ARP は実行しないで、記憶している MAC アドレスを使って IP データグラムを送信します。一度 ARP の処理が行われると ARP キャッシュから情報が消えるまで、その IP アドレスに関する ARP 処理は行われません。このようにして、ARP パケットがネットワーク上に散乱することを防いでいます。
> ▼キャッシュ
同じ情報が再度必要になることを見越して、メモリなどに記憶しておくこと。
> ▼IP アドレスと MAC アドレスの対応関係を記憶するデータベースを ARP テーブルと呼ぶ。UNIX や Windows では「arp -a」で、ARP テーブルの内容を表示することができる。
一度 IP データグラムを送ったホストは、続けて複数の IP データグラムを配送する可能性が高いといえます。そのため、このキャッシュは ARP パケットを減らすのに有効に働きます。また逆に、ARP 要求を受けたホストは、ARP 要求をしたホストの MAC アドレスと IP アドレスを ARP 要求パケットから知ることになります。このとき取得した MAC アドレスをキャッシュします。そして、この MAC アドレスをもとにして、ARP 応答パケットの送信を行います。IP データグラムを受信したホストは、続けて IP データグラムを送返する可能性が高いといえます。このため、この MAC アドレスのキャッシュも有効に働きます。
ARP によって取得した MAC アドレスはキャッシュされますが、一定の時間が経過すると捨てられます。これは、MAC アドレスと IP アドレスの対応が変わっても正しくパケットを配送できるようにするためです。
> ▼NIC を交換したときや、ノート PC やタブレット PC、スマートフォンを移動したときなど。
**図 5.7　ARP のパケットフォーマット**
```javascript
 0              8             16                          31（ビット）
+--------------+--------------+----------------------------+
|      ハードウェアタイプ      |       プロトコルタイプ        |
+--------------+--------------+----------------------------+
|    HLEN      |    PLEN      |        オペレーション        |
+--------------+--------------+----------------------------+
|              送信元の MAC アドレス                        |
+-----------------------------+----------------------------+
|   送信元の MAC アドレス（続き） |   送信元の IP アドレス        |
+-----------------------------+----------------------------+
|  送信元の IP アドレス（続き）   |   探索する MAC アドレス       |
+-----------------------------+----------------------------+
|              探索する MAC アドレス（続き）                 |
+----------------------------------------------------------+
|              探索する IP アドレス                         |
+----------------------------------------------------------+

  HLEN：MAC アドレスの長さ＝6（オクテット）
  PLEN：IP アドレスの長さ＝4（オクテット）
```
### 5.3.3　IP アドレスと MAC アドレスは両方とも必要？
ここで疑問を持った読者もいるでしょう。
「データリンクの宛先 MAC アドレスを見ればホスト B 宛だと分かるのに、なぜ IP アドレスが必要なのか？」
確かにまったくの二度手間のように考えられるかもしれません。また、
「IP アドレスを見れば宛先が分かるのだから、ARP をしなくてもデータリンクでブロードキャストすればホスト B に届けることができるのではないか？」
という疑問を持つ読者もいるでしょう。なぜ MAC アドレスと IP アドレスの 2 つのアドレスが必要なのでしょうか？
これは、別のリンクに接続されたホストへパケットを配送することを考えると理解できます。図 5.8 に示すように、ホスト A からホスト B に IP データグラムを送信するときには、ルーター C を経由しなければなりません。ホスト B の MAC アドレスが分かっていても、ルーター C でネットワークが切れているため直接送信することはできません。ここでは、まずルーター C の MAC アドレス C1 宛にパケットを送信しなければなりません。
**図 5.8　MAC アドレスと IP アドレスの役割の違い**
```mermaid
flowchart LR
    HostA["ホスト A<br/>（D1）"] -->|"データリンクのフレーム<br/>宛先 MAC=C1 / IP パケット（宛先 IP=ホスト B）"| RC["ルーター C<br/>（D2 / C1・C2）"]
    RC -->|"データリンクのフレーム<br/>宛先 MAC=ホスト B / IP パケット（宛先 IP=ホスト B）"| HostB["ホスト B"]
    RC -.->|"（誤ってブロードキャストすると）"| RD["ルーター D"]
    RD -.->|"重複して転送されてしまう"| RC
```
> IP パケットの宛先ホストまで届くが、データリンクの役割はリンクごとに変わる（MAC アドレスはリンクごとに書き換えられる）。
（※トポロジは概念図として再構成しています）
また、仮に MAC アドレスをブロードキャストアドレスにすると、今度はルーター D もそのパケットを受信することになります。こうなるとルーター D は受信したパケットをルーター C に転送することになり、パケットが 2 つ以上に増えてしまいます▼。
> ▼このような問題が発生することを防ぐため、MAC アドレスがブロードキャストアドレスになっている IP データグラムを、ルーターは転送してはならないことになっている。
イーサネット上で IP パケットを送信するときには、「次にどのルーターを経由してパケットを送信するか」という情報が必要になります。そして「次のルーター」を示すために MAC アドレスを使うのです。
このようなことを考えると、IP アドレスと MAC アドレスという 2 つのアドレスが必要になることが分かると思います。そして 2 つのアドレスを結びつける ARP というプロトコルが間に入ることによって、通信が可能になるというわけなのです▼。
> ▼このような 2 段階の処理を比較して通信性能が低下することを防ぐためにも、ARP には前述のように IP アドレスと MAC アドレスの対応をキャッシュする機能が備えられている。キャッシュ機能により、IP パケットを送信するたびに ARP をする必要がないし、性能が低下することも防いでいる。
また、IP アドレスを用いず、MAC アドレスだけで世界中のネットワークのすべてのホストを接続することを考えてみましょう。MAC アドレスだけでは、それぞれのホストがどこに存在するのか分かりません▼。ブリッジが学習する前は、送信したパケットが全世界に向かって流れていくことになります。そして、全世界から自分のネットワークにパケットが流れてくることを考えてみてください。想像を絶する数のパケットで自分のネットワークの帯域が埋まってしまうという恐ろしいことが起こるでしょう。また、MAC アドレスは集約できないため、ブリッジがすべての MAC アドレスを学習する場合、保持すべき MAC アドレスは巨大になって扱いきれなくなり、通信不能にもなってしまうことでしょう▼。
> ▼MAC アドレスの場合には、ネットワーク的な集約機能という働き、ネットワーク上の位置の定義、アドレスの集約が行えない。
▼これに対して IP アドレスの経路制御表の場合には実用的な大きさになる。
### 5.3.4　RARP（Reverse Address Resolution Protocol）
RARP は ARP の逆で、MAC アドレスから IP アドレスを知りたい場合に使われます。
ふだん私たちが使用するスマートフォンやパソコンの場合は、DHCP▼を使って自動的に IP アドレスが設定されます。また、サーバーコンピュータなどの場合は、管理者がキーボードを使って IP アドレスを入力したりします。しかし組込み機器では、IP アドレスを入力するインタフェースが存在しない場合や DHCP に対応していない場合、また、DHCP で動的な IP アドレスが設定されては困る場合もあります▼。
> ▼パソコンなどの組込み機器に接続するときに IP アドレスを指定する必要があるが、DHCP を使って動的な IP アドレスが設定されると、その組込み機器に付けられた IP アドレスが分からなくなってしまう場合がある。
> ▼DHCP（Dynamic Host Configuration Protocol）については 5.5 節を参照。DHCP でも RARP のように IP アドレスを固定的に割り当てることができる。
このような場合に、RARP が使われることがあります。RARP を使う場合は、RARP サーバーを用意する必要があります。そして、RARP サーバーに、機器の MAC アドレスとその機器に付ける IP アドレスを設定します。その後でその機器をネットワークに接続して電源を入れると、機器から▼
> ▼RARP が使えるのは MAC アドレスがデバイス固有の値だからともいえる。
「私の MAC アドレスは○○です。IP アドレスを教えてください」
という RARP 要求メッセージが送られてきます。これに対して、RARP サーバーは次のような RARP 応答メッセージを送ります。
「MAC アドレスが○○の機器は、IP アドレスは△△を使ってください」
このメッセージに従い機器は IP アドレスを設定します。
### 5.3.5　Gratuitous ARP（GARP）
gratuitous は「いわれのない」とか「無償の」という意味で、GARP は「自分の IP アドレスに対する MAC アドレスを知りたい」という ARP パケットのことです。つまり、自分の IP アドレスをターゲット IP アドレスにして、
「この IP アドレスを使っている機器の MAC アドレスを教えてください」
という ARP 要求パケットが流れるということです。自分は自分の MAC アドレスを知っているはずなのに、なぜそういうパケットを送る必要があるのでしょうか？
それは、IP アドレスの重複を確認するためです。自分の IP アドレスに対する ARP 要求パケットを送ったら、返事はないはずです。返事があったらその IP アドレスはすでに使われていることになります。これにより IP アドレスの重複を検知することができます。
さらに、途中のスイッチングハブなどの MAC アドレス学習テーブル▼を更新させる働きもあります。これは自分の IP アドレスと MAC アドレスの対応関係が変わったときなどに使われます▼。
> ▼1.9.4 項を参照。
▼ARP 応答パケットでよいが、ARP 要求パケットでもかまわない。
### 5.3.6　代理 ARP（Proxy ARP）
通常の ARP は、同一セグメント（サブネット）内で IP パケットを配送するときに使われます。これに対して代理 ARP（Proxy ARP）は、ルーティングテーブルを使わずに IP パケットを別のセグメントに送りたい場合に使われます。代理 ARP では異なるセグメント（サブネット）に対する ARP 要求パケットが流れます。これに対し、ルーターが自分の MAC アドレスを返します。その結果、IP パケットはルーターに送られることになります。ルーターは受け取った IP パケットを本来の IP アドレスが付いているノードに転送します。これにより、1 つのセグメントであるかのように振る舞うようになります。
現在の TCP/IP ネットワークでは、複数のセグメントをルーターで接続するときはそれぞれのセグメントにサブネットを定義し、ルーティングテーブルで経路制御するのが普通です。しかし、サブネットマスクやルーティングテーブルを定義できない機器がある場合や、複数のサブネットを重ねて使用する VPN 環境などでは、代理 ARP が利用されることがあります。

### communication-methods(silver-lake/tech/net/ni/`[communication-methods.md](http://communication-methods.md/)` から移行)
## 階層毎にどう関わるか(リンク層)
1. **リンク層**:
  - ネットワーク機器間の直接的な通信を管理します。ブロードキャストやマルチキャストなどの方式は、特にリンク層での通信に関連しています。
(cf. 通信形態の一覧・他の層との関わりは`[app/communication-methods.md](../app/communication-methods.md)`を参照)

### gentoo-tethering の未掲載分(silver-lake/tech/net/ni/`[gentoo-tethering.md](http://gentoo-tethering.md/)` から移行。他の行は既にこのページにある)
To bring a fresh Gentoo machine online through a smartphone, share the phone's
4. Bring it up with DHCP.
3. Associate, then request an address.
| Address assigned | `ip addr show usb0` | An `inet` in the phone's subnet |
- Gentoo Handbook, Installation Networking: [https://wiki.gentoo.org/wiki/Handbook:AMD64/Installation/Networking](https://wiki.gentoo.org/wiki/Handbook:AMD64/Installation/Networking)
- Android USB Tethering: [https://wiki.gentoo.org/wiki/Android_USB_Tethering](https://wiki.gentoo.org/wiki/Android_USB_Tethering)
- Network management using DHCPCD: [https://wiki.gentoo.org/wiki/Network_management_using_DHCPCD](https://wiki.gentoo.org/wiki/Network_management_using_DHCPCD)
- Netifrc: [https://wiki.gentoo.org/wiki/Netifrc](https://wiki.gentoo.org/wiki/Netifrc)
- wpa_supplicant: [https://wiki.gentoo.org/wiki/Wpa_supplicant](https://wiki.gentoo.org/wiki/Wpa_supplicant)

### ip-command(silver-lake/tech/net/ni/`[ip-command.md](http://ip-command.md/)` から移行)
## `ip` Command Reference — link (interface) object
The `ip` command from iproute2 controls the Linux network stack.
It replaces the legacy `net-tools` suite (`ifconfig`, `route`, `arp`, `netstat`).
`ip link` manages network interfaces (the link/data-link layer object). For the other objects (`address`, `route`, `neighbour`, `rule`, `tunnel`, `maddress`) and general `ip` usage (global options, `netns`, `monitor`, aliases), see `[in/ip-command.md](../in/ip-command.md)`.
#### Create
##### `ip link add`
- Create a virtual interface
- `name NAME` — interface name
- `type TYPE` — `veth`, `bridge`, `vlan`, `bond`, `dummy`, `vxlan`, `vrf`, `macvlan`, ...
- example: `ip link add veth0 type veth peer name veth1`
- example: `ip link add br0 type bridge`
#### Read
##### `ip link show`
- List interfaces and their state (`ip l`, or just `ip link`)
- `dev DEV` — restrict to one device
- `-s` — include packet/byte/error counters
- example: `ip -s link show eth0`
#### Update
##### `ip link set`
- Change interface attributes and administrative state
- `up` / `down` — bring the link up or down
- `mtu N` — set MTU
- `name NEW` — rename
- `address MAC` — set MAC address
- `master BR` / `nomaster` — attach to / detach from a bridge or bond
- `promisc on|off` — promiscuous mode
- `netns NAME|PID` — move the interface into another namespace
- example: `ip link set dev eth0 up`
#### Delete
##### `ip link delete`
- Remove a virtual interface (physical NICs cannot be deleted)
- example: `ip link delete veth0`

### link の未掲載分(silver-lake/tech/net/ni/`[link.md](http://link.md/)` から移行。他の行は既にこのページにある)
隣接ノード(ケーブルで直結されている・routerを経由しない)間の伝送制御(誤り制御・再送制御)を行う。
`[イーサーネット機器の種類(物理層とデータリンク層の機器)](http://manabu.quu.cc/up/6/e62480.htm)`
リピータハブ(従来のハブ)と対比するとよい。
### interface (logical) と NIC (physical)
interface        ← logical
[NIC]           ← physical
- `NIC` (Network Interface Card) は物理的なハードウェア
- `interface`（`eth0` など OS 上で扱う対象）はその上に乗る論理的な抽象化
今のように低レイヤーのことを知る。
課題感 →

### network-notes(silver-lake/tech/net/ni/`[network-notes.md](http://network-notes.md/)` から移行)
## network — 無線LANの暗号化方式
- 無線LAN内の情報をPSKで暗号化する方法
  - 事前共有キー
    パスワードを事前に設定しておく方法
    事前に設定された暗号鍵
  - WEP(しょぼい)
  - WPA(WEPの代わり)
  - WPA2(WPAの進化版)
  - WPA3
  "WPA", "WPA2", "WPA3"は規格。
  "WPA personal", "WPA2 personal", "WPA3 personal"は「方法」
(全体の文脈は `[in/network-notes.md](../in/network-notes.md)` を参照)

### communication-methods(silver-lake/tech/net/tp/`[communication-methods.md](http://communication-methods.md/)` から移行)
## 階層毎にどう関わるか(トランスポート層)
1. **トランスポート層**:
  - データの送受信を制御し、信頼性やエラー処理を提供します。クライアント/サーバやP2P通信では、TCPやUDPなどのプロトコルが使用され、この層での制御が重要です。
(cf. 通信形態の一覧・他の層との関わりは`[app/communication-methods.md](../app/communication-methods.md)`を参照)

### port-number の未掲載分(silver-lake/tech/net/tp/`[port-number.md](http://port-number.md/)` から移行。他の行は既にこのページにある)
たとえば、IANA(Internet Assigned Numbers Authority)が公開しているポート番号リストを確認することができます。

### port(silver-lake/tech/net/tp/`[port.md](http://port.md/)` から移行)
## port
What's "**PORT**"?
Ports in the context of operating systems primarily relate to **Device Management** and **Network Communication**, but they can influence other functionalities as well. Here's how ports interact with each of the functionalities you mentioned:
1. **Process Management**:
  - While ports themselves don't directly manage processes, they enable inter-process communication (IPC). For example, processes can communicate over network sockets using specific ports, allowing them to send and receive data.
1. **Memory Management**:
  - Ports are not directly related to memory management. However, when processes communicate over network ports, the OS needs to allocate memory for the data being sent and received.
1. **File System Management**:
  - Similar to memory management, ports don't directly manage files. However, network services (like FTP or HTTP servers) use ports to transfer files over the network, interacting with the file system to read/write files.
1. **Device Management**:
  - Ports are crucial here, as they allow the OS to communicate with hardware devices. For example, when a printer is connected to a computer, the OS uses a specific port to send print jobs to the printer.
1. **User Interface**:
  - While ports don't directly relate to user interfaces, applications that users interact with may use network ports to connect to services (like online games or web applications). The UI of these applications manages user input/output through these connections.
1. **Security and Access Control**:
  - Ports are vital for security. The OS must manage which applications can use which ports, often employing firewalls to control access to these ports. This helps prevent unauthorized access to networked services.
#### Summary:
Ports are primarily involved in device management and network communication, enabling applications and processes to interact with each other and hardware. They indirectly influence other OS functionalities by facilitating data transfer and resource access. If you have further questions or want to dive deeper into any specific aspect, let me know!
