---
title: ETCディレクトリ
genre: linux
---

1. システムの識別情報とロケール
*このマシンが何者であり、どこに、いつの時刻にあるか。*

| パス | 用途 |
|---|---|
| `/etc/hostname` | マシンのネットワークホスト名 |
| `/etc/machine-id` | グローバルに一意な128ビットのマシン識別子（systemd、D-Busが使用） |
| `/etc/os-release` | OSの名称、バージョン、ID（例：`ID=arch`）。`hostnamectl`などのツールが解析する |
| `/etc/arch-release` | Arch固有のリリースマーカー（空ファイルであり、存在すること自体がArchであることを示す） |
| `/etc/adjtime` | ハードウェアクロックのずれ補正データおよびUTC／ローカル時刻の設定 |
| `/etc/localtime` | `/usr/share/zoneinfo/`配下の有効なタイムゾーンファイルへのシンボリックリンク |
| `/etc/locale.conf` | 有効なロケール設定（`LANG=`、`LC_*=`） |
| `/etc/locale.gen` | `locale-gen`が生成すべきロケールの指定 |
| `/etc/vconsole.conf` | 仮想コンソールのキーボードマップとフォント |
| `/etc/issue` | TTYに表示されるログイン前のバナー |
| `/etc/issue.pacnew` | 最新のパッケージ更新で提供された上流の`issue`テンプレート |
| `/etc/environment` | システム全体に適用され、シェルに依存しない環境変数 |

---

2. ユーザーとグループの管理
アカウントデータベース――このシステム上に誰が存在し得るか。*

| パス | 用途 |
|---|---|
| `/etc/passwd` | ユーザーアカウントのレコード（ユーザー名、UID、GID、ホーム、シェル） |
| `/etc/passwd-` | 最後の編集前に自動作成された`passwd`のバックアップ |
| `/etc/passwd.OLD` | 手動またはツールによる、より古い`passwd`のバックアップ |
| `/etc/shadow` | ハッシュ化されたパスワードとパスワード有効期限ポリシー（rootのみ読み取り可能） |
| `/etc/shadow-` | `shadow`のバックアップ |
| `/etc/group` | グループのメンバーシップのレコード |
| `/etc/group-` | `group`のバックアップ |
| `/etc/gshadow` | グループパスワードのハッシュと管理者リスト |
| `/etc/gshadow-` | `gshadow`のバックアップ |
| `/etc/subuid` | ユーザー名前空間コンテナ用にユーザーへ委譲されたUID範囲 |
| `/etc/subuid-` | `subuid`のバックアップ |
| `/etc/subgid` | ユーザー名前空間コンテナ用にユーザーへ委譲されたGID範囲 |
| `/etc/subgid-` | `subgid`のバックアップ |
| `/etc/login.defs` | `useradd`のデフォルト値、UID／GID範囲、パスワード有効期限ポリシー |
| `/etc/shells` | 有効なログインシェルの許可リスト |
| `/etc/skel/` | すべての新規ユーザーのホームディレクトリにコピーされるテンプレートファイル |
| `/etc/securetty` | rootが直接ログインすることを許可されたTTY |
| `/etc/userdb/` | 補足的なJSON形式のユーザー／グループレコード（systemd-userdb形式） |
| `/etc/.pwd.lock` | パスワードデータベースの同時編集を防ぐアドバイザリロックファイル |

---

3. 認証
*主張された身元が本物であることの検証。*

| パス | 用途 |
|---|---|
| `/etc/pam.d/` | サービスごとのPAM（Pluggable Authentication Modules）スタック。サービスごとに1ファイル（`sudo`、`sshd`、`login`、`ly`、`swaylock`など）で、auth／account／session／passwordのチェーンを定義する |
| `/etc/security/` | PAMモジュールの設定：`limits.conf`（リソース制限）、`access.conf`（ホスト／ユーザーのログイン規則）、`pwquality.conf`（パスワード強度）など |
| `/etc/krb5.conf` | Kerberos 5クライアントの設定（レルム、KDC、チケット設定） |

---

4. 認可と権限昇格
*認証されたユーザーに何が許可されるか。*

| パス | 用途 |
|---|---|
| `/etc/sudoers` | sudoの中核となる規則（`visudo`で編集） |
| `/etc/sudoers.d/` | パッケージや管理者向けのドロップイン形式のsudo規則 |
| `/etc/sudoers.pacnew` | 最新パッケージによる上流のsudoデフォルト設定 |
| `/etc/sudo.conf` | sudoプラグインの設定（どのポリシー／監査プラグインを読み込むか） |
| `/etc/sudo_logsrvd.conf` | sudoログサーバーデーモンの設定（TLS、リモートロギング） |
| `/etc/polkit-1/` | PolicyKitの認可規則。GUIレベルの権限を管理する（例：一般ユーザーとしてのドライブのマウント） |

---

5. ブートとinitramfs
*電源投入から稼働中のユーザー空間までシステムを到達させる。*

| パス | 用途 |
|---|---|
| `/etc/mkinitcpio.conf` | initramfsの主設定：HOOKS（例：`encrypt`、`filesystems`）、MODULES、FILES |
| `/etc/mkinitcpio.conf.d/` | mkinitcpioのドロップイン形式の上書き設定 |
| `/etc/mkinitcpio.d/` | カーネル別のプリセットファイル（どのイメージを生成するかを決定する。例：`linux.preset`） |
| `/etc/initcpio/` | 独自のmkinitcpioフックとインストールスクリプト |
| `/etc/grub.d/` | 最終的な`grub.cfg`を構成するシェルスクリプト（例：`10_linux`、`40_custom`） |
| `/etc/kernel/` | `kernel-install`のパラメータとインストールスクリプト（カーネルをESPに追加する） |

---

6. カーネルの設定
*稼働中のカーネルの調整――モジュール、パラメータ、バイナリ形式。*

| パス | 用途 |
|---|---|
| `/etc/modprobe.d/` | モジュールごとのオプションとブラックリスト（例：`blacklist pcspkr.conf`） |
| `/etc/modules-load.d/` | ブート時に無条件で読み込むモジュール |
| `/etc/sysctl.d/` | ブート時に`sysctl`を介して適用されるカーネルパラメータの調整（ネットワーク、メモリなど） |
| `/etc/binfmt.d/` | 追加のバイナリ形式インタープリタ（例：`.exe`をWineで、`.jar`をJavaで実行） |
| `/etc/depmod.d/` | `depmod`によるモジュール依存関係解決の上書き設定 |

---

7. ファイルシステムとストレージ
*ディスク、ボリューム、ファイルがどのように編成され、アクセスされるか。*

| パス | 用途 |
|---|---|
| `/etc/fstab` | 静的マウントテーブル。ブート時にどのデバイスをどこにマウントするか |
| `/etc/crypttab` | ブート時にロック解除／マッピングする暗号化ブロックデバイス（LUKSボリューム） |
| `/etc/cryptsetup-keys.d/` | LUKSの自動ロック解除用の鍵ファイル |
| `/etc/mtab` | `/proc/mounts`へのシンボリックリンク（現在のマウント状況のライブビュー） |
| `/etc/mke2fs.conf` | `mkfs.ext2/3/4`のデフォルト値（ブロックサイズ、機能、予約ブロック） |
| `/etc/e2scrub.conf` | ext4オンラインスクラブのスケジュール設定 |
| `/etc/mdadm.conf` | ソフトウェアRAID（md）アレイの定義と監視 |
| `/etc/xattr.conf` | 拡張属性の名前空間マッピング（短縮名をxattr名前空間に対応付ける） |
| `/etc/fuse.conf` | FUSEの権限ポリシー（root以外のユーザーがマウントできるか否か） |

---

8. パッケージとビルドの管理
*Arch Linuxにおけるソフトウェアのインストールとビルド。*

| パス | 用途 |
|---|---|
| `/etc/pacman.conf` | pacmanパッケージマネージャー：リポジトリ、オプション、`IgnorePkg`、`HoldPkg` |
| `/etc/pacman.conf.pacnew` | 最新パッケージによる上流のpacman.conf（未マージ） |
| `/etc/pacman.d/mirrorlist` | Archパッケージミラーの順位付きリスト |
| `/etc/pacman.d/mirrorlist.pacnew` | 上流のmirrorlistテンプレート |
| `/etc/pacman.d/gnupg/` | pacmanのGPGキーリング（信頼されたパッケージ署名鍵、信頼データベース） |
| `/etc/paru.conf` | paru AURヘルパーの設定 |
| `/etc/makepkg.conf` | PKGBUILDのビルドフラグ（`CFLAGS`、`MAKEFLAGS`、圧縮方式） |
| `/etc/makepkg.conf.d/` | ドロップイン形式のmakepkg設定 |
| `/etc/makepkg.d/` | 追加のmakepkg設定断片 |

---

9. サービスとプロセスの管理（systemd）
*長時間稼働するプロセスとシステムリソースの監督。*

| パス | 用途 |
|---|---|
| `/etc/systemd/system.conf` | systemdマネージャーのグローバル設定（デフォルトのタイムアウト、CPUアフィニティなど） |
| `/etc/systemd/user.conf` | ユーザーごとのサービスマネージャーのデフォルト値 |
| `/etc/systemd/system/` | システムサービスの有効化されたユニットとドロップイン形式の上書き設定。`*.wants/`のシンボリックリンクが有効化されたユニットを表す |
| `/etc/systemd/user/` | ユーザーセッションサービスの有効化されたユニットと上書き設定（例：PipeWire） |
| `/etc/systemd/network/` | systemd-networkdの設定：`25-wireless.network`、`wireless.network` |
| `/etc/systemd/networkd.conf` | systemd-networkdデーモンのグローバル設定 |
| `/etc/systemd/resolved.conf` | systemd-resolvedのDNS設定（上流サーバー、DNSSEC） |
| `/etc/systemd/journald.conf` | ジャーナルの保存、サイズ制限、圧縮 |
| `/etc/systemd/logind.conf` | ログインセッションのポリシー（蓋を閉じたときの動作、アイドルタイムアウト） |
| `/etc/systemd/timesyncd.conf` | systemd-timesyncdのNTPサーバー |
| `/etc/systemd/sleep.conf` | サスペンド／ハイバネートの設定 |
| `/etc/systemd/coredump.conf` | コアダンプ取得の設定 |
| `/etc/systemd/homed.conf` | systemd-homedによるホームディレクトリ管理 |
| `/etc/systemd/oomd.conf` | メモリ不足デーモンの設定 |
| `/etc/systemd/pstore.conf` | クラッシュデータ用の永続ストレージ（pstore）の取り扱い |
| `/etc/systemd/journal-remote.conf` | HTTPS経由のジャーナル受信 |
| `/etc/systemd/journal-upload.conf` | リモートサーバーへのジャーナル転送 |
| `/etc/tmpfiles.d/` | ブート時の揮発性ファイル／ディレクトリの作成・削除・権限設定に関する規則 |
| `/etc/conf.d/` | initスクリプト用のOpenRC形式の環境変数ファイル（一部のArchパッケージが使用） |
| `/etc/default/` | SysVinit形式のサービスのデフォルト値（レガシーだが、一部のパッケージは現在も使用） |
| `/etc/sysconfig/` | その他のSysV形式のサービス設定変数 |

---

10. 定期実行タスク
*時間ベースのスケジュールによるコマンドの実行。*

| パス | 用途 |
|---|---|
| `/etc/crontab` | ユーザー列を持つシステムcrontab（毎時／毎日／毎週／毎月のスクリプトを実行） |
| `/etc/cron.d/` | パッケージごとのcronジョブファイル |
| `/etc/cron.hourly/` | cronによって1時間ごとに実行されるスクリプト |
| `/etc/cron.daily/` | 1日1回実行されるスクリプト |
| `/etc/cron.weekly/` | 週1回実行されるスクリプト |
| `/etc/cron.monthly/` | 月1回実行されるスクリプト |
| `/etc/cron.deny` | `crontab`の使用を禁止されたユーザー |
| `/etc/anacrontab` | anacronの設定。復帰後に実行されなかった日次／週次／月次ジョブを再実行する |

---

11. ネットワーク――接続と名前解決
*ネットワークへの接続と名前の解決。*

| パス | 用途 |
|---|---|
| `/etc/hosts` | 静的なホスト名とIPの対応による上書き（DNSより優先） |
| `/etc/resolv.conf` | DNSリゾルバの設定（ネームサーバー、検索ドメイン）。多くの場合、systemd-resolvedまたはNetworkManagerによって管理される |
| `/etc/nsswitch.conf` | ネームサービススイッチ。ホスト、パスワード、グループなどの検索順序を制御する |
| `/etc/host.conf` | レガシーなリゾルバライブラリの動作（順序付け、マルチホーム） |
| `/etc/gai.conf` | `getaddrinfo()`のアドレスファミリー優先順位（IPv4とIPv6） |
| `/etc/netconfig` | RPCトランスポートのバインディング（Sun RPC／NFSが使用） |
| `/etc/protocols` | IPプロトコル番号から名前への対応付け（`/etc/protocols 6 tcp`） |
| `/etc/rpc` | RPCプログラム番号（NFS、NISなどが使用） |
| `/etc/services` | TCP／UDPポート番号からサービス名への対応付け |
| `/etc/ethertypes` | Ethernetフレームタイプ番号から名前への対応付け |
| `/etc/NetworkManager/NetworkManager.conf` | NetworkManagerのグローバル設定 |
| `/etc/NetworkManager/system-connections/` | 保存されたWi-Fi／Ethernet接続プロファイル |
| `/etc/NetworkManager/conf.d/` | ドロップイン形式のNM設定 |
| `/etc/NetworkManager/dispatcher.d/` | ネットワーク状態の変化時（up／down／pre-up／pre-down）に実行されるスクリプト |
| `/etc/NetworkManager/dnsmasq.d/` | NMがDNSにdnsmasqを使用する場合のDnsmasq設定スニペット |
| `/etc/wpa_supplicant/` | インターフェースごとのWPA／WPA2設定ファイル |
| `/etc/wpa_supplicant.conf` | `wpa_supplicant`のグローバル設定 |

---

12. ファイアウォールとネットワークフィルタリング
*どのパケットの送受信を許可するかの制御。*

| パス | 用途 |
|---|---|
| `/etc/nftables.conf` | nftablesのルールセット（現代的な主要ファイアウォールフレームワーク） |
| `/etc/iptables/` | iptablesおよびip6tablesの規則（レガシー、`iptables-restore`によって読み込まれる） |
| `/etc/firewalld/` | firewalldのゾーン、ポリシー、サービス（nftables／iptablesをバックエンドとする高水準のファイアウォールマネージャー） |

---

13. セキュリティの強制とサンドボックス化
*強制アクセス制御とプロセスの隔離。*

| パス | 用途 |
|---|---|
| `/etc/apparmor/` | AppArmorのグローバル設定 |
| `/etc/apparmor.d/` | AppArmorプロファイル。アプリケーションごとに1ファイルで、ファイルシステム／ネットワークへのアクセスを制限する。`abstractions/`は共有の再利用可能なスニペット |
| `/etc/firejail/` | Firejailサンドボックスプロファイル。アプリケーションごとのseccomp／名前空間の制限 |
| `/etc/audit/` | Linux Auditデーモンの規則と設定（`auditd.conf`、`audit.rules`） |
| `/etc/audisp/` | 監査ディスパッチャプラグイン（監査イベントをsyslog、リモートサーバーなどに転送する） |
| `/etc/tpm2-tss/` | TPM2ソフトウェアスタックの設定（FAPIプロファイル、鍵ストレージのバックエンド） |

---

14. 暗号、証明書、鍵管理
*トラストアンカー、TLS、鍵／認証情報の保管。*

| パス | 用途 |
|---|---|
| `/etc/ssl/` | システムのSSL／TLS証明書と秘密鍵 |
| `/etc/ca-certificates/` | CA証明書バンドルの設定（どのCAを信頼するか） |
| `/etc/gnutls/` | GnuTLSライブラリの設定（証明書検証フラグ） |
| `/etc/pkcs11/` | PKCS#11トークンモジュールの設定（スマートカード、HSM） |
| `/etc/keyutils/` | `request-key`およびキーリングユーティリティの設定 |
| `/etc/request-key.conf` | カーネルの鍵要求アップコールハンドラの規則 |
| `/etc/request-key.d/` | ドロップイン形式の鍵要求ハンドラ定義 |
| `/etc/credstore/` | systemdの暗号化認証情報ストア（平文の認証情報） |
| `/etc/credstore.encrypted/` | systemdの暗号化認証情報ストア（暗号化された認証情報） |

---

15. シェルと端末環境
*対話型コマンドラインの操作環境。*

| パス | 用途 |
|---|---|
| `/etc/profile` | ログインシェルの初期化スクリプト（すべてのPOSIXログインシェルが読み込む） |
| `/etc/profile.d/` | `/etc/profile`によって読み込まれるドロップイン形式のスクリプト（通常、パッケージごとにPATHや環境変数を設定する） |
| `/etc/bash.bashrc` | システム全体のBash対話シェルの初期化 |
| `/etc/bash.bash_logout` | システム全体のBashログアウトスクリプト |
| `/etc/bash_completion.d/` | システム全体のBashタブ補完定義 |
| `/etc/zsh/` | システム全体のZsh設定（`zshenv`、`zshrc`、`zprofile`、`zlogin`） |
| `/etc/inputrc` | GNU Readlineのキーバインド（bash、pythonのREPLなどで共有） |
| `/etc/vimrc` | システム全体のVim設定 |
| `/etc/tigrc` | tig（テキストモードのgitビューア）のグローバル設定 |
| `/etc/slsh.rc` | S-Langシェル（slsh）の起動設定 |

---

16. グラフィカルデスクトップとディスプレイ
*X／Waylandの起動からフォント、入力、ディスプレイマネージャーまで、すべて。*

| パス | 用途 |
|---|---|
| `/etc/X11/` | X.orgの設定：`xorg.conf.d/`のドロップイン、`Xwrapper.config`（Xを実行する権限）、`xinit/`のスクリプト |
| `/etc/xdg/` | XDGベースディレクトリの設定：`autostart/`（セッションごとの自動起動用.desktop）、`menus/`（アプリケーションメニュー仕様） |
| `/etc/dconf/` | GNOME dconfのシステムレベルの上書き設定（GNOME設定のロックとデフォルト値） |
| `/etc/gtk-3.0/` | GTK3のグローバル設定とブックマーク |
| `/etc/fonts/` | Fontconfigの設定：スキャン対象のディレクトリ、エイリアス、レンダリング規則 |
| `/etc/libinput/` | タッチパッド、マウス、タブレット向けのlibinputデバイスquirkの上書き設定 |
| `/etc/gnome-remote-desktop/` | GNOMEリモートデスクトップ（RDP／VNC）のシステム設定 |
| `/etc/tigervnc/` | TigerVNCサーバーの設定 |
| `/etc/ly/` | lyディスプレイマネージャー（TUIログインマネージャー）の設定 |
| `/etc/interception/` | Interception Toolsの低レベル入力イベントパイプラインの設定 |
| `/etc/keyd/` | keydキーボードリマップデーモンの設定 |
| `/etc/rc_keymaps` | ir-keytableの赤外線リモコン用キーマップファイル |
| `/etc/rc_maps.cfg` | ir-keytableにおけるリモコン機種とキーマップの対応付け |
| `/etc/colord/` | colordカラーマネジメントデーモン。ディスプレイプロファイルとキャリブレーション規則 |

---

17. オーディオ
*サウンドサブシステムのスタック。*

| パス | 用途 |
|---|---|
| `/etc/alsa/conf.d/` | ALSA設定スニペット。`50-pipewire.conf`はALSAをPipeWireにリダイレクトし、`99-pipewire-default.conf`はPipeWireをデフォルトに設定する |
| `/etc/pipewire/` | PipeWireオーディオ／ビデオサーバーの設定（コンテキスト、クライアント、メディアセッションの規則） |
| `/etc/pulse/` | PulseAudioの設定（ネイティブに、またはPipeWireのPulseAudio互換レイヤーを介して使用） |
| `/etc/libao.conf` | libaoオーディオ出力ライブラリのドライバ選択 |

---

18. 印刷
*プリントサーバー、ドライバ、用紙の設定。*

| パス | 用途 |
|---|---|
| `/etc/cups/` | CUPSプリントサーバー：`cupsd.conf`（サーバーポリシー）、`printers.conf`（インストール済みプリンター）、`ppd/`（プリンター記述ファイル） |
| `/etc/cupshelpers/` | CUPSバックエンドが使用するPythonヘルパースクリプトとデータ |
| `/etc/foomatic/` | Foomaticプリンタードライバフィルターのデータベース |
| `/etc/printcap` | レガシーなBSDプリンター機能データベース（CUPSから生成） |
| `/etc/papersize` | システムのデフォルト用紙サイズ（例：`a4`） |
| `/etc/paperspecs` | 完全な用紙寸法データベース（用紙の種類ごとの幅／高さ、単位はmm） |
| `/etc/libpaper.d/` | libpaperのドロップイン形式の用紙サイズ上書き設定 |

---

19. ハードウェアサポートと低レベルライブラリの設定
*デバイス管理、共有ライブラリの読み込み、ハードウェアドライバ。*

**動的リンカ：**
| パス | 用途 |
|---|---|
| `/etc/ld.so.conf` | `ldconfig`のルート設定。`/etc/ld.so.conf.d/*.conf`をインクルードする |
| `/etc/ld.so.conf.d/` | パッケージごとの共有ライブラリ検索パスの追加 |
| `/etc/ld.so.cache` | 検出されたすべての共有ライブラリのバイナリキャッシュ（`ldconfig`によって再構築される） |

**デバイスとハードウェアの管理：**
| パス | 用途 |
|---|---|
| `/etc/udev/` | デバイスの命名、権限、イベント時の動作に関するudev規則 |
| `/etc/udisks2/` | UDisks2の自動マウントポリシーとデバイス設定 |
| `/etc/UPower/` | UPowerのバッテリー／電源イベントのしきい値 |
| `/etc/bluetooth/` | BlueZ Bluetoothデーモン（`main.conf`）、デバイスごとの設定 |
| `/etc/avahi/` | Avahi mDNS／DNS-SDデーモン（`avahi-daemon.conf`）、サービスファイル |
| `/etc/sensors3.conf` | lm-sensorsのハードウェアモニタチップの設定 |
| `/etc/sensors.d/` | ドロップイン形式のlm-sensorsチップ定義 |
| `/etc/ts.conf` | tslibのタッチスクリーンキャリブレーションとプラグインチェーン |

**グラフィックスとマルチメディアのライブラリ：**
| パス | 用途 |
|---|---|
| `/etc/libva.conf` | VA-API（Intel／AMD GPUのビデオアクセラレーション）のバックエンド選択 |
| `/etc/vdpau_wrapper.cfg` | NVIDIAのVDPAU呼び出しをVA-APIに振り向けるためのVDPAUラッパー |

**その他のライブラリ設定：**
| パス | 用途 |
|---|---|
| `/etc/libblockdev/` | libblockdevのプラグイン設定（どのストレージ技術プラグインを読み込むか） |
| `/etc/libnl/` | Netlinkライブラリの設定 |
| `/etc/libaudit.conf` | 監査ライブラリの接続設定 |
| `/etc/bindresvport.blacklist` | `bindresvport()`での使用を禁止されたポート番号（特権ポートの占拠を防止する） |

**Java：**
| パス | 用途 |
|---|---|
| `/etc/java-openjdk/` | OpenJDK JVMのセキュリティポリシー、ロギング、管理の設定 |

---

20. アプリケーション固有の設定
*単一のアプリケーションに属する設定。*

| パス | 用途 |
|---|---|
| `/etc/ssh/ssh_config` | システム全体のOpenSSHクライアントのオプション |
| `/etc/ssh/ssh_config.d/` | ドロップイン形式のクライアント設定スニペット |
| `/etc/ssh/sshd_config` | OpenSSHサーバーのオプション（ポート、認証方式など） |
| `/etc/ssh/sshd_config.d/` | ドロップイン形式のサーバー設定スニペット |
| `/etc/ssh/ssh_host_*_key[.pub]` | サーバーのホスト鍵（RSA、ECDSA、Ed25519） |
| `/etc/ssh/moduli` | 鍵交換用のDiffie-Hellmanグループパラメータ |
| `/etc/nginx/` | nginx Webサーバー：`nginx.conf`、`mime.types`、`conf.d/`、`sites-*/` |
| `/etc/openldap/` | OpenLDAPのクライアント（`ldap.conf`）およびサーバー（`slapd.conf`）の設定 |
| `/etc/wgetrc` | wgetのデフォルトオプション（プロキシ、タイムアウト、再試行） |
| `/etc/rsyncd.conf` | rsyncデーモンのモジュール定義とACL |
| `/etc/man_db.conf` | man-dbのマニュアルページデータベースのパスとキャッシュ動作 |
| `/etc/mailcap` | MIMEタイプからハンドラプログラムへの登録簿（`run-mailcap`、muttなどが使用） |
| `/etc/mime.types` | ファイル拡張子からMIMEタイプへの対応付け |
| `/etc/xml/` | XMLカタログ。XML DTDの公開識別子をローカルパスに対応付ける |
| `/etc/ImageMagick-7/` | ImageMagickのセキュリティポリシー、リソース制限、コーデックのデリゲート |
| `/etc/dcmtk/` | DCMTK DICOM医用画像ツールキットの設定 |
| `/etc/arp-scan/` | arp-scanのOUIベンダーデータベース |
| `/etc/imv_config` | imv画像ビューアのグローバル設定 |
| `/etc/gdb/` | GDBデバッガのシステム全体の初期化（`gdbinit`） |
| `/etc/gprofng.rc` | gprofng（Oracleのパフォーマンスプロファイラ）のグローバル設定 |
| `/etc/ardour8/` | Ardour 8 DAWのシステム設定 |
| `/etc/libreoffice/` | LibreOfficeのシステムレベルの設定とテンプレート |
| `/etc/bitcoin/` | Bitcoin Coreノードの設定 |
| `/etc/anthy-conf` | Anthy日本語入力メソッドエンジンの設定 |
| `/etc/debuginfod/` | debuginfodのURLリスト。`gdb`／`valgrind`がデバッグシンボルを取得する場所 |
| `/etc/cni/` | Container Network Interfaceプラグインの設定（Podmanなどが使用） |

---

21. データベース
*データベースサーバーの設定。*

| パス | 用途 |
|---|---|
| `/etc/my.cnf` | MySQL／MariaDBサーバーのルート設定（`my.cnf.d/`をインクルードする） |
| `/etc/my.cnf.d/` | ドロップイン形式のMariaDB／MySQL設定ファイル（client、server、mysqldumpなど） |

---

22. ロギング、監視、監査
*発生した事象の記録。*

| パス | 用途 |
|---|---|
| `/etc/logrotate.d/` | サービスごとのログローテーション規則（サイズ、頻度、圧縮、保存期間） |
| `/etc/audit/` | Linux Auditデーモンの規則と設定 |
| `/etc/audisp/` | 監査ディスパッチャプラグイン |
| `/etc/healthd.conf` | healthdハードウェアヘルス監視デーモンのしきい値（温度、ファン） |

---

23. メタデータとその他
*機能別のカテゴリに当てはまらない管理用ファイル。*

| パス | 用途 |
|---|---|
| `/etc/.updated` | パッケージ更新後に`systemd-update-done`が書き込むタイムスタンプ。サービスに再読み込みを通知する |
| `/etc/pacman.conf.pacnew` / `/etc/sudoers.pacnew` / `/etc/issue.pacnew` | ローカルのファイルが異なっていた場合にpacmanが残す、未マージの上流設定ファイル |

---

概要マップ

```
/etc/
├── Identity & Locale          → hostname, machine-id, localtime, locale.*, vconsole.conf …
├── Users & Groups             → passwd, shadow, group, gshadow, subuid/gid, skel/ …
├── Authentication             → pam.d/, security/, krb5.conf
├── Authorization              → sudoers, sudoers.d/, polkit-1/
├── Boot & Initramfs           → mkinitcpio.*, initcpio/, grub.d/, kernel/
├── Kernel Config              → modprobe.d/, sysctl.d/, binfmt.d/, modules-load.d/
├── Filesystem & Storage       → fstab, crypttab, mdadm.conf, mke2fs.conf …
├── Package Management         → pacman.conf, pacman.d/, paru.conf, makepkg.*
├── Service Management         → systemd/, tmpfiles.d/, conf.d/, default/
├── Scheduled Tasks            → crontab, cron.{d,daily,weekly,…}, anacrontab
├── Networking                 → hosts, resolv.conf, nsswitch.conf, NetworkManager/, wpa_supplicant*
├── Firewall                   → nftables.conf, iptables/, firewalld/
├── Security Enforcement       → apparmor.d/, firejail/, audit/, audisp/, tpm2-tss/
├── Cryptography & Certs       → ssl/, ca-certificates/, gnutls/, pkcs11/, credstore*/
├── Shell & Terminal           → profile, profile.d/, bash.bashrc, zsh/, inputrc, vimrc
├── Desktop & Display          → X11/, xdg/, dconf/, fonts/, ly/, keyd/, libinput/
├── Audio                      → alsa/, pipewire/, pulse/
├── Printing                   → cups/, foomatic/, papersize …
├── Hardware & Library Config  → ld.so.*, udev/, udisks2/, bluetooth/, sensors*, libva.conf …
├── Applications               → ssh/, nginx/, openldap/, gdb/, ImageMagick-7/, bitcoin/ …
├── Databases                  → my.cnf, my.cnf.d/
├── Logging & Monitoring       → logrotate.d/, healthd.conf
└── Metadata                   → .updated, *.pacnew
```

##### システムの識別情報とリリース
