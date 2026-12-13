---
title: openid
---

[https://auth0.com/resources/ebooks/oauth-openid-connect-professional-guide]

# Access Tokens vs Refresh Tokens — Learning Notes

1. What Are Tokens?
2. Access Token vs Refresh Token
3. How Tokens Are Issued (OAuth 2.0 Flow)
4. Can the Auth Server and API Server Share the Same Machine?
5. What Is a Port Number — and What Concept Does It Correspond To?
6. Key Takeaways

---


# 1. What Are Tokens?


In modern authentication systems, **tokens** are short-lived credentials that prove a user or client has been authorized to access a resource. Rather than sending a username and password with every request, clients receive tokens after a successful login and use those tokens to authenticate subsequent API calls.


---


# 2. Access Token vs Refresh Token


| Property          | Access Token                             | Refresh Token                        |
| ----------------- | ---------------------------------------- | ------------------------------------ |
| **Purpose**       | Grants access to protected API resources | Used to obtain a new access token    |
| **Lifespan**      | Short (minutes to hours)                 | Long (days to months)                |
| **Sent to**       | API server on every request              | Auth server only, when renewing      |
| **Exposure risk** | Higher (used frequently)                 | Lower (stored securely, rarely sent) |


**Analogy:** Think of the access token as a temporary visitor badge, and the refresh token as the document that lets you request a new badge once the old one expires.


---


# 3. How Tokens Are Issued (OAuth 2.0 Flow)


## Step 1 — Initial Login (Authorization Code Flow)


The client sends a POST request to the auth server:


```javascript
POST /oauth/token
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code
&code=<authorization_code>
&client_id=<your_client_id>
&client_secret=<your_client_secret>
&redirect_uri=https://your-app.com/callback
```


The auth server responds with both tokens:


```json
{
  "access_token": "eyJhbGci...",
  "token_type": "Bearer",
  "expires_in": 3600,
  "refresh_token": "dGhpcyBp..."
}
```


## Step 2 — Using the Access Token


The client attaches the access token to every API request via the Authorization header:


```javascript
Authorization: Bearer eyJhbGci...
```


## Step 3 — Refreshing the Access Token


When the access token expires, the client uses the refresh token to get a new one:


```javascript
POST /oauth/token

grant_type=refresh_token
&refresh_token=dGhpcyBp...
&client_id=<your_client_id>
&client_secret=<your_client_secret>
```


## Step 4 — Full Re-login


When the refresh token itself expires, the user must log in again from the beginning.


---


# 4. Can the Auth Server and API Server Share the Same Machine?


**Yes — and it is common in smaller systems.** The key distinction is between _logical separation_ and _physical separation_.


| Separation Type | Description                                      | Example                           |
| --------------- | ------------------------------------------------ | --------------------------------- |
| **Logical**     | Different processes / ports on the same machine  | Port 8080 = Auth, Port 8000 = API |
| **Physical**    | Completely separate machines or managed services | Common in enterprise environments |


**Why physical separation is recommended at scale:**

- If the API server is compromised, the auth server remains intact.
- Failures are isolated — a crash on one does not bring down the other.
- Refresh tokens are not exposed even if the API layer is breached.

**Practical guideline:**


| Scale                     | Recommended Setup                                                |
| ------------------------- | ---------------------------------------------------------------- |
| Personal / small projects | Same machine is fine                                             |
| Mid-size SaaS             | Logical separation (same machine acceptable)                     |
| Enterprise                | Physical separation — dedicated servers or managed auth services |


---


# 5. What Is a Port Number — and What Concept Does It Correspond To?


A **port number** is a numeric identifier (0–65535) assigned at the transport layer (OSI Layer 4) to distinguish between different processes or services running on the same machine.


**Conceptual mapping:**


| Component         | Analogy                                                                    |
| ----------------- | -------------------------------------------------------------------------- |
| IP Address        | Building address — identifies the machine                                  |
| Port Number       | Apartment number — identifies the specific service/process on that machine |
| Listening Process | The resident — the service that actually handles the request               |


In the context of this thread:


```javascript
localhost:8080  →  Auth Server process
localhost:8000  →  API Server process
```


Both services run on the same physical machine (same IP), but they are logically separate because they listen on different ports.


**OSI / Networking mapping:**


| Layer                | What port number corresponds to                |
| -------------------- | ---------------------------------------------- |
| Transport Layer (L4) | Identifier for a process socket                |
| OS level             | A socket bound to a specific process           |
| Application level    | A named service or daemon                      |
| Microservices        | A service endpoint                             |
| URL                  | The `:8080` portion of `http://localhost:8080` |


---


# 6. Key Takeaways

- **Access tokens** are short-lived credentials used for every API request. **Refresh tokens** are long-lived and exist solely to renew access tokens without requiring re-login.
- Tokens are issued via a standard OAuth 2.0 flow: login → receive both tokens → use access token → refresh when expired → re-login when refresh token expires.
- The auth server and API server **can share the same machine**, but should be logically separated (different ports/processes). Physical separation is recommended for security and fault isolation at enterprise scale.
- A **port number** corresponds to the concept of a _service endpoint_ or _process binding_ — it answers "which service on this machine?", just as an IP address answers "which machine?".

# gpg


GPGの基本的な使い方をご説明します。


## 1. GPG鍵の作成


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


## 2. ファイルを暗号化（鍵をかける）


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


## 3. 暗号化を解除（復号化）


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


## security

## gpg

GPGの基本的な使い方をご説明します。


## 1. GPG鍵の作成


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


## 2. ファイルを暗号化（鍵をかける）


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


## 3. 暗号化を解除（復号化）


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

# References
https://auth.pilcrowonpaper.com/

## security

## gpg

GPGの基本的な使い方をご説明します。


## 1. GPG鍵の作成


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


## 2. ファイルを暗号化（鍵をかける）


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


## 3. 暗号化を解除（復号化）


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



# security


## gpg

GPGの基本的な使い方をご説明します。


## 1. GPG鍵の作成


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


## 2. ファイルを暗号化（鍵をかける）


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


## 3. 暗号化を解除（復号化）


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

## 1. GPG鍵の作成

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

## 2. ファイルを暗号化（鍵をかける）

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

## 3. 暗号化を解除（復号化）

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

## 2. ファイルを暗号化（鍵をかける）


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


## 3. 暗号化を解除（復号化）
