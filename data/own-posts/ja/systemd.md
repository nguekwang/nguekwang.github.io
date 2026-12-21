---
title: Systemd とはなにか、なぜ必要なのか
genre: linux
---

```
notes
なぜsystemdの記事を書き、読むのか
systemdはなぜ存在するのか(約割)
systemdはどのようにその約割を果たすのか(機能、動詞)
systemdの実態は何か(単位、ディレクトリ構成、名詞)
```

## 本記事のゴール
- systemdを使って、自らの環境を最適化できるようになる
- systemdで様々なプロセスをラッピングすることで、
  自らの安定した環境の維持を美しく自動でかつ透明性を保って管理/維持できるようになる

## 役割(動詞)
プロセスの始まり、途中、終わりを、標準化された操作：`start` / `stop` / `status` / `enable` で全サービスを同じ作法で扱える。
### 0 コードで、設定を管理できる
- 依存・順序の宣言：`After=` `Wants=` `Requires=` で「ネット接続後に起動」などを1行で指定。待ちループ不要。
- リソース制限：`MemoryMax=` `CPUQuota=` などで使用量に上限をかけられる（cgroup 連携）。
### 1 initシステム
```
PID 1 — the init system started by the kernel after initramfs hands off to the real root.
```
- 起動タイミング制御：`enable` でログイン時や起動時の自動立ち上げを宣言的に設定。
### 2 常に1本のプロセスを走らせる
- 自動復活：`Restart=on-failure` で、プロセスが落ちても自動で再起動。監視ループを自分で書かなくてよい。
  -> 0になることを防ぐ
- 多重起動防止: PIDファイルや flock を自前で持たなくてよい。
  -> 2以上になることを防ぐ
- きれいな停止：`stop` / `restart` で子プロセスまで確実に終了。シグナル処理を手書きしなくてよい。
### 3 ログの集計や確認ができる
- ログ一元化：`journalctl --user -u 名前` でそのサービスのログだけ追える。リダイレクト管理が不要。

## 単位、ディレクトリ構成(名詞)
### unit file: ディスク上の設定ファイル。「稼働するための指示書」です
### unit: その定義を systemd がメモリに読み込んで管理している実行時のインスタンス。「稼働中の実体」です
**種別**
| Type | Description |
| :--- | :--- |
| `service` | Background daemons (nginx, sshd, etc.) |
| `socket` | Socket-activated units |
| `target` | Grouping / sync points (analogous to runlevels) |
| `device` | Kernel device units |
| `mount` | Filesystem mount points |
| `automount` | On-demand automount points |
| `swap` | Swap space |
| `timer` | Cron-like scheduled units |
| `path` | Path-based activation |
| `slice` | cgroup resource management groups |
| `scope` | Externally created processes |
- .service — プログラムやデーモンを管理する。最もよく使う
- .socket — ソケット（ネットワーク/IPC）を管理し、アクセス時にサービスを起動する
- .target — 複数のユニットをグループ化した「状態」。ランレベルに相当
- .device — udev が認識したカーネルデバイスを表す
- .mount — ファイルシステムのマウントポイントを管理する
- .automount — オンデマンドで自動マウントする仕組み
- .swap — スワップ領域を管理する
- .timer — cron のように定期実行やタイマー起動を行う
- .path — ファイルやディレクトリの変化を監視して起動する
- .slice — プロセスを階層的にグループ化してリソース（CPU・メモリなど）を管理する
- .scope — systemd 自身が起動したのではない、外部で生成されたプロセスを管理する

```ini
[Unit]


[Service]


[Install]
```

## 実際の操作方法

`systemctl [OPTIONS...] COMMAND [UNIT...]` の詳細は次のファイルに分割した。

- [systemctl-unit-commands.md](../../../en/blog/systemctl-unit-commands/): 基本の構文、1. Unit Commands(list-units, status, show, start, stop ... whoami)
- [systemctl-unit-file-commands.md](../../../en/blog/systemctl-unit-file-commands/): 2. Unit File Commands(list-unit-files, enable, disable, mask, link ...)
- [systemctl-manager-commands.md](../../../en/blog/systemctl-manager-commands/): 3. Machine / 4. Job / 5. Environment / 6. Manager State Commands、対象の確認
- [systemctl-options.md](../../../en/blog/systemctl-options/): オプション、common queries、`--state` / `--type` values と OPTIONS 一覧
- [systemctl-exit-status-environment.md](../../../en/blog/systemctl-exit-status-environment/): EXIT STATUS、ENVIRONMENT、See also、NOTES


# systemctl


`systemctl` is the primary command-line interface for interacting with **systemd**, the init system and service manager used on modern Linux distributions including Ubuntu.


On a typical Ubuntu server, services like MariaDB are managed as systemd units — they run persistently in the background and are configured to start automatically on boot.


---


## Basic Commands


| Command                            | Description                             |
| ---------------------------------- | --------------------------------------- |
| `sudo systemctl start <service>`   | Start a service                         |
| `sudo systemctl stop <service>`    | Stop a service                          |
| `sudo systemctl restart <service>` | Restart a service                       |
| `sudo systemctl status <service>`  | Check the current status                |
| `sudo systemctl enable <service>`  | Enable auto-start on boot               |
| `sudo systemctl disable <service>` | Disable auto-start on boot              |
| `sudo systemctl daemon-reload`     | Reload systemd after editing unit files |


---


## Registering a Custom Service


To register your own application as a systemd service, create a **unit file** at `/etc/systemd/system/<your-service>.service`.


### Unit File Structure


```plain text
[Unit]
Description=My Application
After=network.target

[Service]
Type=simple
User=ubuntu
WorkingDirectory=/home/ubuntu/myapp
ExecStart=/usr/bin/node /home/ubuntu/myapp/index.js
Restart=on-failure

[Install]
WantedBy=multi-user.target
```


### Key Fields


| Field               | Description                                                                              |
| ------------------- | ---------------------------------------------------------------------------------------- |
| `After=`            | Defines startup ordering dependency (e.g., `mariadb.service`, `network.target`)          |
| `User=`             | The OS user under which the process runs                                                 |
| `WorkingDirectory=` | Working directory for the process                                                        |
| `ExecStart=`        | The command to run — must be an absolute path                                            |
| `Restart=`          | Restart policy: `on-failure`, `always`, `no`, etc.                                       |
| `WantedBy=`         | The target that "wants" this service; `multi-user.target` is standard for server daemons |


### Registration Steps


```bash
# 1. Reload systemd to recognize the new unit file
sudo systemctl daemon-reload

# 2. Enable the service to start on boot
sudo systemctl enable myapp

# 3. Start the service immediately
sudo systemctl start myapp

# 4. Verify it is running
sudo systemctl status myapp
```


---


## How It Works in Production


On a real Ubuntu server, services are almost always managed via `systemctl`. Once `enable`d, a service starts automatically after every reboot — so in practice, operators rarely need to run `start` manually. The typical mental model is: **the service is always running in the background**, managed silently by systemd.


## permanent / temporary の対比

- **permanent**（再起動をまたいで持続する設定）
  - `enable`
  - `disable`
- **temporary**（現在の実行状態のみに作用する）
  - `start`, `stop`
  - `restart`
  - `status`

`daemon-reload`
