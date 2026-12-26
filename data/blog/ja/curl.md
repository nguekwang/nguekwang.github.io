---
title: curl
genre: linux
---

### 1 プロトコルとの通信

curlを用いて、多様なプロトコルと通信する。

HTTP / HTTPS（Webリクエスト）

FTP / FTPS（ファイル転送）

SFTP / SCP（安全なファイル転送）

SMB / SMBs（Windows共有）

FILE（ローカルファイル）

LDAP / LDAPS

MQTT

IMAP / SMTP / POP3

RTMP（ストリーミング）

GOPHER

### 2 リクエストの種類とメソッド

HTTPリクエストメソッドを制御する。

GET（デフォルト）

POST（-d または --data）

PUT（-T または --upload-file）

DELETE、PATCH、OPTIONSなど（-X）

HEADリクエスト（-I または --head）



---

3. データの取り扱い

特定の方法でデータを送受信する。

フォームデータのアップロード（-F）

生のボディデータの送信（-d、--data-raw、--data-binary）

出力のダウンロードと保存（-o、-O）

ダウンロードの再開（-C -）

標準出力、ファイル、またはパイプへの出力



---

4. ヘッダーとCookieの管理

ヘッダーとセッションデータをカスタマイズする。

カスタムヘッダーの追加（-H）

Cookieの付与（--cookie）

Cookieのファイルへの保存（--cookie-jar）

ヘッダーのみの読み取り（-I）

User-Agentの変更（-A）



---

5. 認証とセキュリティ

リクエストを保護する。

Basic認証（-u user:pass）

Bearerトークン（-H "Authorization: Bearer ..."）

クライアント証明書（--cert、--key）

CAバンドルまたはSSLの制御（--cacert、--insecureなど）

SFTP用のSSH鍵



---

6. リダイレクトと接続動作

curlの接続方法とリクエストの追従方法を制御する。

リダイレクトの追従（-L）

リダイレクトの深さの制限（--max-redirs）

タイムアウトの制御（--connect-timeout、--max-time）

失敗時の再試行（--retry）

転送速度の制限（--limit-rate）

IPv4/IPv6の優先指定（-4、-6）



---

7. デバッグと出力の制御

リクエストの検査とデバッグを支援する。

詳細出力（-v）

ヘッダーの表示（-i）

サイレントモード（-s）

リクエスト/レスポンス全体のダンプ（--trace、--trace-ascii）

所要時間の計測（-w）



---

8. プロキシとネットワークのオプション

ネットワークのルーティングを管理する。

HTTP/SOCKSプロキシの使用（-x、--socks5）

インターフェースの設定（--interface）

特定のDNSサーバーの使用（--dns-servers）

認証情報のための.netrcファイルの使用



---

これらのカテゴリーのいずれかについて、チートシート、図、または実例が必要であればお知らせください。

# curl


### 1 プロトコルとの通信


curlを用いて、多様なプロトコルと通信する。


HTTP / HTTPS（Webリクエスト）


FTP / FTPS（ファイル転送）


SFTP / SCP（安全なファイル転送）


SMB / SMBs（Windows共有）


FILE（ローカルファイル）


LDAP / LDAPS


MQTT


IMAP / SMTP / POP3


RTMP（ストリーミング）


GOPHER


### 2 リクエストの種類とメソッド


HTTPリクエストメソッドを制御する。


GET（デフォルト）


POST（-d または --data）


PUT（-T または --upload-file）


DELETE、PATCH、OPTIONSなど（-X）


HEADリクエスト（-I または --head）


3. データの取り扱い


特定の方法でデータを送受信する。


フォームデータのアップロード（-F）


生のボディデータの送信（-d、--data-raw、--data-binary）


出力のダウンロードと保存（-o、-O）


ダウンロードの再開（-C -）


標準出力、ファイル、またはパイプへの出力


4. ヘッダーとCookieの管理


ヘッダーとセッションデータをカスタマイズする。


カスタムヘッダーの追加（-H）


Cookieの付与（--cookie）


Cookieのファイルへの保存（--cookie-jar）


ヘッダーのみの読み取り（-I）


User-Agentの変更（-A）


5. 認証とセキュリティ


リクエストを保護する。


Basic認証（-u user:pass）


Bearerトークン（-H "Authorization: Bearer ..."）


クライアント証明書（--cert、--key）


CAバンドルまたはSSLの制御（--cacert、--insecureなど）


SFTP用のSSH鍵


6. リダイレクトと接続動作


curlの接続方法とリクエストの追従方法を制御する。


リダイレクトの追従（-L）


リダイレクトの深さの制限（--max-redirs）


タイムアウトの制御（--connect-timeout、--max-time）


失敗時の再試行（--retry）


転送速度の制限（--limit-rate）


IPv4/IPv6の優先指定（-4、-6）


7. デバッグと出力の制御


リクエストの検査とデバッグを支援する。


詳細出力（-v）


ヘッダーの表示（-i）


サイレントモード（-s）


リクエスト/レスポンス全体のダンプ（--trace、--trace-ascii）


所要時間の計測（-w）


8. プロキシとネットワークのオプション


ネットワークのルーティングを管理する。


HTTP/SOCKSプロキシの使用（-x、--socks5）


インターフェースの設定（--interface）


特定のDNSサーバーの使用（--dns-servers）


認証情報のための.netrcファイルの使用


これらのカテゴリーのいずれかについて、チートシート、図、または実例が必要であればお知らせください。
