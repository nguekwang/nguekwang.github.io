---
title: FTP系プロトコル・ツール 網羅リスト
genre: computers
---

## FTP系プロトコル・ツール 網羅リスト

> 💡 OS側の要件はどれも「普通のLinux（Debian/Ubuntu/Alpineなど）でOK」。違いは入れるソフトとポートだけ。

（目次 — Notion の自動生成ブロック）

### 1. プロトコル一覧

#### 1-1. FTP本流（FTPの仲間）

| 名前 | 中身 | ポート | 暗号化 | 備考 |
| --- | --- | --- | --- | --- |
| FTP | RFC 959。制御接続とデータ接続が別 | 21（制御）/ 20（アクティブ時のデータ） | なし（平文） | パスワードも内容も平文。今は基本的に避ける |
| FTPS（Explicit / FTPES） | FTP + TLS（RFC 4217）。21番で接続後に `AUTH TLS` で暗号化開始 | 21 + データ用ポート | あり | 現在のFTPSの主流 |
| FTPS（Implicit） | 接続の最初からTLS。古い方式 | 990（制御）/ 989（データ） | あり | 新規で使う理由は少ない |
| FXP | サーバ間直接転送（クライアントを経由しない） | FTPと同じ | FTPに準じる | セキュリティ上の理由で無効にされがち |
| GridFTP | FTPの拡張。並列ストリーム・認証拡張（Globus） | 2811 など | あり（GSI） | 科学計算・大容量向け |
| FTP拡張（RFC群） | EPSV/EPRT（RFC 2428, IPv6対応）、MLSD/MLST（RFC 3659, 一覧の機械可読化）など | - | - | プロトコル名ではなくFTPの機能拡張 |
| FTP over SSHトンネル | FTPをSSHポートフォワードで包む | 22 | あり | データ接続が別ポートなので設定が面倒。今はSFTPを使うのが普通 |

#### 1-2. SSH系（FTPという名前でも別物）

| 名前 | 中身 | ポート | 備考 |
| --- | --- | --- | --- |
| SFTP | SSH File Transfer Protocol。SSH上で動く。FTPとは無関係の別プロトコル | 22 | sshdだけで使える。今の定番 |
| SCP | SSH上のファイルコピー | 22 | 古いプロトコル。OpenSSH 9.0以降、scpコマンドは内部でSFTPプロトコルを使う |
| rsync over SSH | 差分同期。SSH上で動く | 22 | 同期・バックアップ向け。実行は `rsync -avz` |
| FISH | シェルコマンド経由でファイル操作（KDE系） | 22 | 古い。KDEのKIOなどで使われた |

#### 1-3. FTPと別系統だが「ファイル転送」で並べて検討されるもの

| 名前 | 中身 | ポート | 備考 |
| --- | --- | --- | --- |
| TFTP | 超簡易FTP。UDP。認証なし | 69/UDP | ネットブート・機器のファームウェア転送用 |
| FSP | File Service Protocol。UDPベースの匿名向け | 21/UDP（慣例） | ほぼ使われない |
| rsyncデーモン | rsync独自プロトコル（`rsyncd.conf`） | 873 | 認証・暗号化が弱い。基本はSSH経由 |
| HTTP/HTTPS | ダウンロード・アップロード | 80 / 443 | `curl`/`wget`。配布向け |
| WebDAV | HTTPの拡張（RFC 4918） | 80 / 443 | マウントして使える。Nextcloudなどが対応 |
| SMB/CIFS | Windows共有 | 445 | LAN内向け |
| NFS | UNIX系のネットワークFS | 2049 | LAN内向け |
| AFP | Apple Filing Protocol | 548 | 古い。今はSMBが主流 |
| S3互換API | オブジェクトストレージ | 443 | クラウドストレージの標準的なAPI |
| AS2 / AS3 / AS4 | EDI向けの企業間ファイル交換 | 各種 | AS3はFTPベース、AS2はHTTPベース |
| 高速転送系 | Aspera FASP、Signiant、UDTなど（UDPベースの高速転送） | 各種 | 商用。巨大ファイルを遠距離で送る用途 |

### 2. サーバソフト

#### 2-1. FTP / FTPSサーバ

- **vsftpd**: Debian/Ubuntu/RHEL系で定番。軽量でセキュリティ重視

- **ProFTPD**: 設定の自由度が高い。`mod_sftp` でSFTPも話せる

- **Pure-FTPd**: 設定が簡単で仮想ユーザーを扱いやすい

- **bftpd**: 小型

- **wu-ftpd**: 古い。事実上の過去の遺物

- **glftpd**: 特殊用途（スクリプトでの制御に特化）

- **tnftpd**: NetBSD系のFTPD

- **Microsoft IIS FTP**: Windows標準。FTPSも対応

- **FileZilla Server**: Windows中心。FTP/FTPS

- **Serv-U / Cerberus FTP Server / Titan FTP Server / Core FTP Server / Wing FTP Server**: 商用・Windows中心。管理GUIが充実

- **pyftpdlib**（Python）/ **ftp-srv**（Node.js）/ **Apache MINA FtpServer**（Java）: プログラムに組み込む用

#### 2-2. SFTPサーバ

- **OpenSSH**: `internal-sftp` でSFTP専用・chrootもできる。まずこれ

- **ProFTPD（mod_sftp）**

- **Dropbear**: 軽量SSH。SFTPは別パッケージ（`sftp-server`）が必要

- **Bitvise SSH Server**: Windows

- **Tectia**: 商用

- **Apache MINA SSHD**: Java組み込み

- **Rebex / Syncplify**: Windows向け

#### 2-3. マルチプロトコル（FTP/FTPS/SFTP/HTTP/WebDAV等を1台で）

- **SFTPGo**: SFTP・FTP/S・WebDAV・HTTP/S。OSSで人気

- **CrushFTP**

- **GoAnywhere MFT / JSCAPE MFT / Axway SecureTransport / IBM Sterling / MOVEit**: 企業向けMFT製品

#### 2-4. クラウドのマネージド

- **AWS Transfer Family**: SFTP / FTPS / FTP / AS2。裏側はS3かEFS

- **Azure Blob Storage の SFTP対応**

- **Azure App Service の FTP/FTPSデプロイ**

- **レンタルサーバ・共用ホスティング**: 多くはFTP/FTPS/SFTPを標準提供

#### 2-5. Dockerイメージ（例）

- `atmoz/sftp`: SFTP専用

- `drakkan/sftpgo`: 上記のSFTPGo

- `stilliard/pure-ftpd`: Pure-FTPd

### 3. クライアントツール

#### 3-1. CLI

| ツール | 対応 | 特徴 |
| --- | --- | --- |
| ftp / tnftp | FTP | 昔ながらの標準 |
| sftp | SFTP | OpenSSH付属 |
| scp | SCP（実体はSFTP） | OpenSSH付属 |
| rsync | rsync/SSH | 差分同期の定番 |
| lftp | FTP/FTPS/SFTP/HTTP/FISH ほか | ミラーリング、再開、並列転送が強力 |
| ncftp | FTP | `ncftpput`/`ncftpget` がスクリプト向け |
| curl | FTP/FTPS/SFTP/SCP/TFTP ほか | スクリプトから使いやすい |
| wget | FTP中心（SFTPは非対応） | ダウンロード向け |
| rclone | FTP/SFTP/WebDAV/S3/各種クラウド 70以上 | 万能ツール。`mount` もできる |
| sshfs | SFTP（FUSEでマウント） | リモートをローカルFSとして扱う |
| curlftpfs | FTP（FUSEでマウント） | 開発が止まり気味 |

#### 3-2. GUI

| ツール | OS | 対応 |
| --- | --- | --- |
| FileZilla | Win/Mac/Linux | FTP/FTPS/SFTP |
| WinSCP | Win | SFTP/SCP/FTP/FTPS/WebDAV/S3 |
| Cyberduck | Win/Mac | FTP/FTPS/SFTP/WebDAV/S3/各種クラウド |
| Mountain Duck | Win/Mac | Cyberduck系。マウント用 |
| Transmit | Mac | FTP/SFTP/S3/WebDAV |
| ForkLift | Mac | FTP/SFTP/S3 など |
| Commander One | Mac | FTP/SFTPほか |
| Fetch | Mac | FTP/SFTP。老舗 |
| CuteFTP | Win | FTP/FTPS/SFTP |
| SmartFTP | Win | FTP/FTPS/SFTP |
| FlashFXP | Win | FTP/FTPS/SFTP |
| Core FTP | Win | FTP/FTPS/SFTP |
| Total Commander | Win | プラグインでFTP/SFTP |
| gFTP | Linux | FTP/SFTP |
| Midnight Commander | Linux/Mac | FTP/SFTPをVFSで扱う（TUI） |
| Dolphin / Nautilus | Linux | FTP/SFTP/WebDAV/SMBなど（KIO/GVFS） |
| Termius / MobaXterm | 各種 | SSHクライアント内蔵のSFTP機能 |

#### 3-3. ライブラリ（自作スクリプト・アプリ向け）

- **Python**: ftplib（標準）、paramiko、asyncssh、pysftp

- **Node.js**: basic-ftp、ssh2、ssh2-sftp-client

- **Go**: pkg/sftp、jlaffaye/ftp

- **Java**: Apache Commons Net、JSch、SSHJ、Apache MINA SSHD

- **PHP**: ext-ftp、ext-ssh2、phpseclib

- **Ruby**: Net::FTP、net-sftp

- **.NET**: FluentFTP、`SSH.NET`

- **Rust**: suppaftp、ssh2

- **C/C++**: libcurl、libssh2

### 4. 選び方の目安

| 状況 | 選ぶもの |
| --- | --- |
| 自分で新しくサーバを立てる | **SFTP（OpenSSH）** と rsync。SSHの1ポートで完結 |
| 相手先がFTPSしか対応していない | vsftpd / ProFTPD / SFTPGo でFTPS |
| 相手先が古いFTPしか話せない | 可能なら暗号化に切り替えを依頼。やむを得ない場合はVPN内に閉じる |
| クラウドストレージにSFTP口を付けたい | AWS Transfer Family、またはSFTPGo |
| 大量の差分バックアップ | rsync over SSH、またはrclone |
| 複数種類のストレージを1つのツールで扱いたい | rclone |
| ネットブート・機器の設定配布 | TFTP（閉じたLAN内のみ） |
| 巨大ファイルを遠距離で高速に送る | Aspera / Signiantなど |

### 5. セキュリティ・運用メモ

- FTPのデータ接続は別ポートを使うため、ファイアウォール/NATでは**パッシブモードのポート範囲**を固定して開ける必要がある

- FTPSは**パッシブ用のポート範囲 + TLS証明書**が必要

- SFTPは**22番だけ**で済むため、運用が楽

- 認証は**鍵認証**を基本にし、パスワード認証は無効化する

- 専用ユーザーを作って**chroot**し、シェルを与えない（`internal-sftp`）

- rsyncの鍵には `command=` / `rrsync` で実行できるコマンドを制限する

- 公開インターネットに出すなら、**fail2ban**などでブルートフォース対策をする

### 6. 補足: Claudeから使うには

- このチャットのClaudeの作業環境は外向き通信が許可リスト制のため、任意のFTP/SFTP/rsyncサーバへは基本的につながらない

- 自分のマシンやVPSで**Claude Code**を動かせば、そのマシンのネットワークと鍵を使ってSFTP/rsyncを実行できる

- 自動化するなら、**rclone** または **rsync + SSH鍵**のスクリプトにして、実行はご自身の環境側に置くのが現実的
