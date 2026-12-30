---
title: openid
---

[https://auth0.com/resources/ebooks/oauth-openid-connect-professional-guide]

# アクセストークンとリフレッシュトークン：学習ノート

1. トークンとは何か
2. アクセストークンとリフレッシュトークンの比較
3. トークンの発行方法（OAuth 2.0フロー）
4. 認証サーバーとAPIサーバーは同一マシンを共有できるか
5. ポート番号とは何か、またどのような概念に対応するか
6. 要点のまとめ

---


# 1 トークンとは何か


現代の認証システムにおいて、**トークン**とは、ユーザーまたはクライアントがリソースへのアクセスを認可されていることを証明する、有効期間の短い資格情報である。クライアントは、リクエストのたびにユーザー名とパスワードを送信するのではなく、ログインに成功した後にトークンを受け取り、以降のAPI呼び出しの認証にそのトークンを使用する。


---


# 2 アクセストークンとリフレッシュトークンの比較


| 項目 | アクセストークン | リフレッシュトークン |
| --- | --- | --- |
| **目的** | 保護されたAPIリソースへのアクセスを許可する | 新しいアクセストークンを取得するために使用する |
| **有効期間** | 短い（数分から数時間） | 長い（数日から数か月） |
| **送信先** | リクエストのたびにAPIサーバーへ送信 | 更新時に認証サーバーのみへ送信 |
| **漏洩リスク** | 高い（頻繁に使用されるため） | 低い（安全に保管され、送信されることがまれなため） |


**たとえ：** アクセストークンは一時的な入館証、リフレッシュトークンは古い入館証の期限が切れた際に新しい入館証を申請するための書類と考えるとよい。


---


# 3 トークンの発行方法（OAuth 2.0フロー）


## ステップ1：初回ログイン（認可コードフロー）


クライアントは認証サーバーにPOSTリクエストを送信する。


```javascript
POST /oauth/token
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code
&code=<authorization_code>
&client_id=<your_client_id>
&client_secret=<your_client_secret>
&redirect_uri=https://your-app.com/callback
```


認証サーバーは両方のトークンを返す。


```json
{
  "access_token": "eyJhbGci...",
  "token_type": "Bearer",
  "expires_in": 3600,
  "refresh_token": "dGhpcyBp..."
}
```


## ステップ2：アクセストークンの使用


クライアントは、Authorizationヘッダーを介してすべてのAPIリクエストにアクセストークンを付与する。


```javascript
Authorization: Bearer eyJhbGci...
```


## ステップ3：アクセストークンの更新


アクセストークンの有効期限が切れると、クライアントはリフレッシュトークンを使用して新しいアクセストークンを取得する。


```javascript
POST /oauth/token

grant_type=refresh_token
&refresh_token=dGhpcyBp...
&client_id=<your_client_id>
&client_secret=<your_client_secret>
```


## ステップ4：完全な再ログイン


リフレッシュトークン自体の有効期限が切れた場合、ユーザーは最初からログインし直さなければならない。


---


# 4 認証サーバーとAPIサーバーは同一マシンを共有できるか


**可能であり、小規模なシステムでは一般的である。** 重要なのは、_論理的分離_と_物理的分離_の区別である。


| 分離の種類 | 説明 | 例 |
| --- | --- | --- |
| **論理的分離** | 同一マシン上の異なるプロセス/ポート | ポート8080 = 認証、ポート8000 = API |
| **物理的分離** | 完全に別個のマシンまたはマネージドサービス | エンタープライズ環境で一般的 |


**大規模環境で物理的分離が推奨される理由：**

- APIサーバーが侵害されても、認証サーバーは影響を受けない。
- 障害が隔離され、一方がクラッシュしても他方は停止しない。
- APIレイヤーが侵害されても、リフレッシュトークンは漏洩しない。

**実践上の指針：**


| 規模 | 推奨構成 |
| --- | --- |
| 個人/小規模プロジェクト | 同一マシンで問題ない |
| 中規模SaaS | 論理的分離（同一マシンでも可） |
| エンタープライズ | 物理的分離（専用サーバーまたはマネージド認証サービス） |


---


# 5 ポート番号とは何か、またどのような概念に対応するか


**ポート番号**とは、トランスポート層（OSI第4層）で割り当てられる数値識別子（0～65535）であり、同一マシン上で動作する異なるプロセスやサービスを区別するために用いられる。


**概念の対応関係：**


| 構成要素 | たとえ |
| --- | --- |
| IPアドレス | 建物の住所：マシンを識別する |
| ポート番号 | 部屋番号：そのマシン上の特定のサービス/プロセスを識別する |
| 待ち受けプロセス | 居住者：実際にリクエストを処理するサービス |


本スレッドの文脈では次のとおりである。


```javascript
localhost:8080  →  Auth Server process
localhost:8000  →  API Server process
```


両サービスは同一の物理マシン（同一のIP）上で動作しているが、異なるポートで待ち受けているため、論理的には分離されている。


**OSI/ネットワークとの対応関係：**


| 階層 | ポート番号が対応するもの |
| --- | --- |
| トランスポート層（L4） | プロセスのソケットの識別子 |
| OSレベル | 特定のプロセスにバインドされたソケット |
| アプリケーションレベル | 名前付きのサービスまたはデーモン |
| マイクロサービス | サービスエンドポイント |
| URL | `http://localhost:8080` の `:8080` の部分 |


---


# 6 要点のまとめ

- **アクセストークン**は、すべてのAPIリクエストに使用される有効期間の短い資格情報である。**リフレッシュトークン**は有効期間が長く、再ログインを必要とせずにアクセストークンを更新するためだけに存在する。
- トークンは標準的なOAuth 2.0フローによって発行される。すなわち、ログイン -> 両方のトークンを受け取る -> アクセストークンを使用する -> 期限切れ時に更新する -> リフレッシュトークンの期限切れ時に再ログインする、という流れである。
- 認証サーバーとAPIサーバーは**同一マシンを共有できる**が、論理的に分離（異なるポート/プロセス）すべきである。エンタープライズ規模では、セキュリティと障害の隔離のために物理的分離が推奨される。
- **ポート番号**は、_サービスエンドポイント_または_プロセスバインディング_という概念に対応する。IPアドレスが「どのマシンか」に答えるのと同様に、ポート番号は「このマシン上のどのサービスか」に答える。

# gpg


GPGの基本的な使い方をご説明します。


## 1 GPG鍵の作成


```bash
gpg --full-generate-key
```


対話形式で以下を選択します：

- 鍵の種類（通常は RSA を選択）
- 鍵のサイズ（2048以上、推奨は4096ビット）
- 有効期限（0 = 無期限、または期間を指定）
- 名前とメールアドレス
- パスフレーズ（鍵を保護するパスワード）

作成後、鍵のIDを確認：


```bash
gpg --list-keys
```


## 2 ファイルを暗号化（鍵をかける）


```bash
# 特定の受信者用に暗号化
gpg --encrypt --recipient メールアドレスまたは鍵ID ファイル名

# 自分用に暗号化（対称暗号化）
gpg --symmetric ファイル名
```


例：


```bash
gpg --encrypt --recipient user@example.com document.txt
# → document.txt.gpg が作成されます

gpg --symmetric secret.txt
# → パスワードを入力して secret.txt.gpg が作成されます
```


## 3 暗号化を解除（復号化）


```bash
gpg --decrypt 暗号化ファイル名 > 出力ファイル名

# または、元のファイル名で自動的に復号化
gpg --decrypt 暗号化ファイル名.gpg
```


例：


```bash
gpg --decrypt document.txt.gpg > document.txt
# または
gpg document.txt.gpg  # 自動的に document.txt が作成されます
```


パスフレーズの入力を求められるので、鍵作成時に設定したパスワードを入力してください。


**よく使うオプション：**

- `--armor` または `-a`：テキスト形式（ASCII armor）で出力
- `--output` または `-o`：出力ファイル名を指定

何か具体的な用途があれば、より詳しくご説明できます！


## セキュリティ

## gpg

GPGの基本的な使い方をご説明します。


## 1 GPG鍵の作成


```bash
gpg --full-generate-key
```


対話形式で以下を選択します：

- 鍵の種類（通常は RSA を選択）
- 鍵のサイズ（2048以上、推奨は4096ビット）
- 有効期限（0 = 無期限、または期間を指定）
- 名前とメールアドレス
- パスフレーズ（鍵を保護するパスワード）

作成後、鍵のIDを確認：


```bash
gpg --list-keys
```


## 2 ファイルを暗号化（鍵をかける）


```bash
# 特定の受信者用に暗号化
gpg --encrypt --recipient メールアドレスまたは鍵ID ファイル名

# 自分用に暗号化（対称暗号化）
gpg --symmetric ファイル名
```


例：


```bash
gpg --encrypt --recipient user@example.com document.txt
# → document.txt.gpg が作成されます

gpg --symmetric secret.txt
# → パスワードを入力して secret.txt.gpg が作成されます
```


## 3 暗号化を解除（復号化）


```bash
gpg --decrypt 暗号化ファイル名 > 出力ファイル名

# または、元のファイル名で自動的に復号化
gpg --decrypt 暗号化ファイル名.gpg
```


例：


```bash
gpg --decrypt document.txt.gpg > document.txt
# または
gpg document.txt.gpg  # 自動的に document.txt が作成されます
```


パスフレーズの入力を求められるので、鍵作成時に設定したパスワードを入力してください。


**よく使うオプション：**

- `--armor` または `-a`：テキスト形式（ASCII armor）で出力
- `--output` または `-o`：出力ファイル名を指定

何か具体的な用途があれば、より詳しくご説明できます！

# 参考文献
https://auth.pilcrowonpaper.com/

## セキュリティ

## gpg

GPGの基本的な使い方をご説明します。


## 1 GPG鍵の作成


```bash
gpg --full-generate-key
```


対話形式で以下を選択します：

- 鍵の種類（通常は RSA を選択）
- 鍵のサイズ（2048以上、推奨は4096ビット）
- 有効期限（0 = 無期限、または期間を指定）
- 名前とメールアドレス
- パスフレーズ（鍵を保護するパスワード）

作成後、鍵のIDを確認：


```bash
gpg --list-keys
```


## 2 ファイルを暗号化（鍵をかける）


```bash
# 特定の受信者用に暗号化
gpg --encrypt --recipient メールアドレスまたは鍵ID ファイル名

# 自分用に暗号化（対称暗号化）
gpg --symmetric ファイル名
```


例：


```bash
gpg --encrypt --recipient user@example.com document.txt
# → document.txt.gpg が作成されます

gpg --symmetric secret.txt
# → パスワードを入力して secret.txt.gpg が作成されます
```


## 3 暗号化を解除（復号化）


```bash
gpg --decrypt 暗号化ファイル名 > 出力ファイル名

# または、元のファイル名で自動的に復号化
gpg --decrypt 暗号化ファイル名.gpg
```


例：


```bash
gpg --decrypt document.txt.gpg > document.txt
# または
gpg document.txt.gpg  # 自動的に document.txt が作成されます
```


パスフレーズの入力を求められるので、鍵作成時に設定したパスワードを入力してください。


**よく使うオプション：**

- `--armor` または `-a`：テキスト形式（ASCII armor）で出力
- `--output` または `-o`：出力ファイル名を指定

何か具体的な用途があれば、より詳しくご説明できます！



# セキュリティ


## gpg

GPGの基本的な使い方をご説明します。


## 1 GPG鍵の作成


```bash
gpg --full-generate-key
```


対話形式で以下を選択します：

- 鍵の種類（通常は RSA を選択）
- 鍵のサイズ（2048以上、推奨は4096ビット）
- 有効期限（0 = 無期限、または期間を指定）
- 名前とメールアドレス
- パスフレーズ（鍵を保護するパスワード）

作成後、鍵のIDを確認：


```bash
gpg --list-keys
```


## 2 ファイルを暗号化（鍵をかける）


```bash
# 特定の受信者用に暗号化
gpg --encrypt --recipient メールアドレスまたは鍵ID ファイル名

# 自分用に暗号化（対称暗号化）
gpg --symmetric ファイル名
```


例：


```bash
gpg --encrypt --recipient user@example.com document.txt
# → document.txt.gpg が作成されます

gpg --symmetric secret.txt
# → パスワードを入力して secret.txt.gpg が作成されます
```


## 3 暗号化を解除（復号化）


```bash
gpg --decrypt 暗号化ファイル名 > 出力ファイル名

# または、元のファイル名で自動的に復号化
gpg --decrypt 暗号化ファイル名.gpg
```


例：


```bash
gpg --decrypt document.txt.gpg > document.txt
# または
gpg document.txt.gpg  # 自動的に document.txt が作成されます
```


パスフレーズの入力を求められるので、鍵作成時に設定したパスワードを入力してください。


**よく使うオプション：**

- `--armor` または `-a`：テキスト形式（ASCII armor）で出力
- `--output` または `-o`：出力ファイル名を指定

何か具体的な用途があれば、より詳しくご説明できます！


```bash
gpg --decrypt 暗号化ファイル名 > 出力ファイル名

# または、元のファイル名で自動的に復号化
gpg --decrypt 暗号化ファイル名.gpg
```


例：


```bash
gpg --decrypt document.txt.gpg > document.txt
# または
gpg document.txt.gpg  # 自動的に document.txt が作成されます
```


パスフレーズの入力を求められるので、鍵作成時に設定したパスワードを入力してください。


**よく使うオプション：**

- `--armor` または `-a`：テキスト形式（ASCII armor）で出力
- `--output` または `-o`：出力ファイル名を指定

何か具体的な用途があれば、より詳しくご説明できます！
GPGの基本的な使い方をご説明します。

## 1 GPG鍵の作成

```bash
gpg --full-generate-key
```

対話形式で以下を選択します：
- 鍵の種類（通常は RSA を選択）
- 鍵のサイズ（2048以上、推奨は4096ビット）
- 有効期限（0 = 無期限、または期間を指定）
- 名前とメールアドレス
- パスフレーズ（鍵を保護するパスワード）

作成後、鍵のIDを確認：
```bash
gpg --list-keys
```

## 2 ファイルを暗号化（鍵をかける）

```bash
# 特定の受信者用に暗号化
gpg --encrypt --recipient メールアドレスまたは鍵ID ファイル名

# 自分用に暗号化（対称暗号化）
gpg --symmetric ファイル名
```

例：
```bash
gpg --encrypt --recipient user@example.com document.txt
# → document.txt.gpg が作成されます

gpg --symmetric secret.txt
# → パスワードを入力して secret.txt.gpg が作成されます
```

```bash
gpg --decrypt 暗号化ファイル名 > 出力ファイル名

# または、元のファイル名で自動的に復号化
gpg --decrypt 暗号化ファイル名.gpg
```


例：


```bash
gpg --decrypt document.txt.gpg > document.txt
# または
gpg document.txt.gpg  # 自動的に document.txt が作成されます
```


パスフレーズの入力を求められるので、鍵作成時に設定したパスワードを入力してください。


**よく使うオプション：**

- `--armor` または `-a`：テキスト形式（ASCII armor）で出力
- `--output` または `-o`：出力ファイル名を指定

何か具体的な用途があれば、より詳しくご説明できます！

## 3 暗号化を解除（復号化）

```bash
gpg --decrypt 暗号化ファイル名 > 出力ファイル名

# または、元のファイル名で自動的に復号化
gpg --decrypt 暗号化ファイル名.gpg
```

例：
```bash
gpg --decrypt document.txt.gpg > document.txt
# または
gpg document.txt.gpg  # 自動的に document.txt が作成されます
```

パスフレーズの入力を求められるので、鍵作成時に設定したパスワードを入力してください。

---

**よく使うオプション：**
- `--armor` または `-a`：テキスト形式（ASCII armor）で出力
- `--output` または `-o`：出力ファイル名を指定

何か具体的な用途があれば、より詳しくご説明できます！

## 2 ファイルを暗号化（鍵をかける）


```bash
# 特定の受信者用に暗号化
gpg --encrypt --recipient メールアドレスまたは鍵ID ファイル名

# 自分用に暗号化（対称暗号化）
gpg --symmetric ファイル名
```


例：


```bash
gpg --encrypt --recipient user@example.com document.txt
# → document.txt.gpg が作成されます

gpg --symmetric secret.txt
# → パスワードを入力して secret.txt.gpg が作成されます
```


## 3 暗号化を解除（復号化）
