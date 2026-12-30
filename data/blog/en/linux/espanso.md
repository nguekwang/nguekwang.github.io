---
title: espanso
genre: linux
---

## main

# Espanso

# INCANTATIONES
## 名前空間
| マッチファイル名 | 接頭辞 | 説明 |
|:---:|:---:|:---:|
|proofreading.yml|`pr:`|各オプションで校正の厳しさと文体を指定する|
|translation.yml|`tr:`|各オプションで翻訳先の言語を指定する|

## 前提条件
Espansoを使用する。

## セットアップ
> Archlinux
```sh
make espanso
make <category-name>
```
> Macbook
```sh
make espanso-mac
make <category-name>
```

## Windowsにおける`espanso edit`
`espanso edit`は、環境変数`EDITOR`／`VISUAL`で指定されたエディタでマッチファイルを開く。Windowsでは、espanso自体の設定ファイルはこの動作に影響しない。エディタはシステムまたはユーザーの環境変数で設定する必要があり、設定されていない場合はメモ帳が使用される。

VSCodeで開くようにするには、次の手順を行う。
1. **設定 > システム > バージョン情報 > システムの詳細設定 > 環境変数**を開く。
2. 名前を`EDITOR`、値を`code`とする新しい変数（ユーザーまたはシステム）を追加する。
   - `code`が`PATH`に含まれている必要がある（VSCodeのインストーラーには「PATHへの追加」オプションがある。含まれていない場合は、インストーラーを再実行するか、`%LOCALAPPDATA%\Programs\Microsoft VS Code\bin`を`PATH`に追加する）。
3. 新しい環境変数を読み込ませるため、ターミナル（および実行中であればespanso）を再起動する。

PowerShellで同じ設定を行う1行のコマンド（ユーザーレベル）：
```powershell
[Environment]::SetEnvironmentVariable("EDITOR", "code", "User")
```

## Slackのメンションが機能しないプレーンテキストになる問題

症状：Slackの定型文スニペットを展開すると、テキスト自体は正しく入力されるが、`@name`が本来の（強調表示され、通知が送られる）メンションにならず、灰色のプレーンテキストのまま残る。

原因：Slackが本来のメンションを作成するのは、Slack自身のオートコンプリートのドロップダウンから候補を*確定*した場合（Tab／Enter／クリック）に限られる。入力または貼り付けられた`@name`というテキストをSlackが自動的に変換することはなく、espansoによる貼り付けや入力が完了しても、この確定は発生しない。

対処法：スニペットの`replace`文字列で、メンションを`@name\t`（名前の直後にリテラルのTab）と記述する。`Inject`バックエンドでは、このTabは実際にシミュレートされたキー押下となるため、スニペットの残りの部分が続く前に、Slackのドロップダウンで強調表示されている候補が確定される。これは手動でTabを押した場合と同じである。パターンについては`espanso/match/slack.yml`を、アプリ固有の上書き設定については`espanso/config/slack.yml`を参照のこと（この設定では`backend:
Inject`を固定し、Tabが送信される前にSlackのドロップダウンが描画される時間を確保するため、入力の注入にわずかな遅延を加えている。速すぎると、確定すべき候補が表示される前にTabが届き、メンションは再び機能しなくなる）。

注記：
- クリップボードを用いた注入では、これはまったく実現できない。貼り付けられた`\t`は単なるタブ文字であり、SlackのUIが反応するキー入力ではないためである。
- Slackのドロップダウンですぐに正しい人物が強調表示されるよう、十分に特定できるハンドルを使用すること。
- 特殊メンション（`@channel`、`@here`、`@everyone`）は、入力されたテキストのままで常に有効であり、Tabで確定する手法は不要である。
