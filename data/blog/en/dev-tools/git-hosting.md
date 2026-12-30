---
title: Github
genre: dev-tools
---

# GitHub, GitLab, Gitea, Bitbucket, ...知ってる？Gitホスティングサービスとは

GitHubは、作れる。
bareリポジトリについて

# GitHubを作ろう！

Forgejo, Gitea系
GitLab


# GithubDesktop

`Ctrl + P`

Desktopの変更をGithubにPUSH

`Ctrl + Shift + P`

GithubからFETCH

# gh


## `gh`プラグイン

主なghプラグインとその用途

1. gh-copilot

GitHub Copilotの機能を統合する。


CLI上で直接、コードスニペットや提案の生成を支援する。


ターミナルを離れることなく、手早くコードを生成したり支援を受けたりするのに役立つ。

1. gh-issues

組み込みのgh issueコマンドを超える、強化されたissue管理機能を提供する。


一括編集、フィルタリング、複数のissueの同時管理。


issueの多いプロジェクトにおけるトリアージとワークフローの高速化。

1. gh-prs

高度なプルリクエストワークフロー。


追加のフィルタを用いた一覧表示、承認、マージ、ステータス確認に対応する。


特に大規模なリポジトリにおいて、PRをより効率的に管理するのに役立つ。

1. gh-release

CLIからGitHub Releasesを容易に管理する。


リリースの作成、編集、削除。


リリースへのバイナリ/アセットのアップロード。


自動化スクリプトやリリースパイプラインに有用である。

1. gh-org

組織レベルのタスクを管理する。


メンバーやチームの一覧表示、組織設定の管理。


Web UIを使用せずに組織の管理作業を簡素化する。

1. gh-gist

GitHub Gistを手早く作成・管理する。


スニペットのアップロードや自分のGistの取得。


コードスニペットやメモをその場で共有するのに便利である。

1. gh-notify

ターミナルで通知を受け取る。


既読にする、フィルタリングする、開くといったコマンドでGitHubの通知を管理する。


アプリを切り替えることなく最新の状況を把握できる。

1. gh-projects

CLIからGitHub Projectsのボードを管理する。


プロジェクトボード上のカード/issueの作成、更新、移動。


プロジェクト管理をCLIのワークフローに統合するのに最適である。


# `gh`プラグイン


主なghプラグインとその用途

1. gh-copilot

GitHub Copilotの機能を統合する。


CLI上で直接、コードスニペットや提案の生成を支援する。


ターミナルを離れることなく、手早くコードを生成したり支援を受けたりするのに役立つ。

1. gh-issues

組み込みのgh issueコマンドを超える、強化されたissue管理機能を提供する。


一括編集、フィルタリング、複数のissueの同時管理。


issueの多いプロジェクトにおけるトリアージとワークフローの高速化。

1. gh-prs

高度なプルリクエストワークフロー。


追加のフィルタを用いた一覧表示、承認、マージ、ステータス確認に対応する。


特に大規模なリポジトリにおいて、PRをより効率的に管理するのに役立つ。

1. gh-release

CLIからGitHub Releasesを容易に管理する。


リリースの作成、編集、削除。


リリースへのバイナリ/アセットのアップロード。


自動化スクリプトやリリースパイプラインに有用である。

1. gh-org

組織レベルのタスクを管理する。


メンバーやチームの一覧表示、組織設定の管理。


Web UIを使用せずに組織の管理作業を簡素化する。

1. gh-gist

GitHub Gistを手早く作成・管理する。


スニペットのアップロードや自分のGistの取得。


コードスニペットやメモをその場で共有するのに便利である。

1. gh-notify

ターミナルで通知を受け取る。


既読にする、フィルタリングする、開くといったコマンドでGitHubの通知を管理する。


アプリを切り替えることなく最新の状況を把握できる。

1. gh-projects

CLIからGitHub Projectsのボードを管理する。


プロジェクトボード上のカード/issueの作成、更新、移動。


プロジェクト管理をCLIのワークフローに統合するのに最適である。


# git lfs


## 手順

```shell
git lfs install # Initialize git-lfs in the repository
git lfs track "<pattern>" # Create `.gitattributes` which tells git-lfs which files to track 
git add .gitattributes
git add <large-files>
git commit -m'<commit-message>' # Commit .gitattributes and large files at the same time
git push
```


# 手順


```shell
git lfs install # Initialize git-lfs in the repository
git lfs track "<pattern>" # Create `.gitattributes` which tells git-lfs which files to track 
git add .gitattributes
git add <large-files>
git commit -m'<commit-message>' # Commit .gitattributes and large files at the same time
git push
```


主なghプラグインとその用途

1. gh-copilot

GitHub Copilotの機能を統合する。

CLI上で直接、コードスニペットや提案の生成を支援する。

ターミナルを離れることなく、手早くコードを生成したり支援を受けたりするのに役立つ。


2. gh-issues

組み込みのgh issueコマンドを超える、強化されたissue管理機能を提供する。

一括編集、フィルタリング、複数のissueの同時管理。

issueの多いプロジェクトにおけるトリアージとワークフローの高速化。


3. gh-prs

高度なプルリクエストワークフロー。

追加のフィルタを用いた一覧表示、承認、マージ、ステータス確認に対応する。

特に大規模なリポジトリにおいて、PRをより効率的に管理するのに役立つ。


4. gh-release

CLIからGitHub Releasesを容易に管理する。

リリースの作成、編集、削除。

リリースへのバイナリ/アセットのアップロード。

自動化スクリプトやリリースパイプラインに有用である。


5. gh-org

組織レベルのタスクを管理する。

メンバーやチームの一覧表示、組織設定の管理。

Web UIを使用せずに組織の管理作業を簡素化する。


6. gh-gist

GitHub Gistを手早く作成・管理する。

スニペットのアップロードや自分のGistの取得。

コードスニペットやメモをその場で共有するのに便利である。


7. gh-notify

ターミナルで通知を受け取る。

既読にする、フィルタリングする、開くといったコマンドでGitHubの通知を管理する。

アプリを切り替えることなく最新の状況を把握できる。


8. gh-projects

CLIからGitHub Projectsのボードを管理する。

プロジェクトボード上のカード/issueの作成、更新、移動。

プロジェクト管理をCLIのワークフローに統合するのに最適である。

# `gh`コマンドリファレンス

MECEな構成：各コマンドはちょうど1つのカテゴリにのみ現れる。

---

## 1 アカウントと認証

ID、認証情報、CLIの設定を管理する。

| コマンド | 用途 |
|---------|---------|
| `gh auth` | GitHubアカウントの認証と管理 |
| `gh config` | CLI設定（エディタ、ページャ、プロトコルなど）の読み書き |
| `gh ssh-key` | GitHubアカウントのSSH鍵の管理 |
| `gh gpg-key` | GitHubアカウントのGPG鍵の管理 |
| `gh alias` | コマンドのショートカットの作成と管理 |

**`gh auth`のサブコマンド**
- `login` / `logout`：アカウントの追加または削除
- `status`：有効なアカウントとトークンの状態を表示
- `refresh`：認証情報を更新
- `switch`：複数のアカウント間で切り替え
- `token`：有効なトークンを出力
- `setup-git`：認証に`gh`を使用するようgitを設定

**`gh config`のサブコマンド**
- `get` / `set`：キーの読み取りまたは書き込み
- `list`：すべての設定を表示
- `clear-cache`：CLIのキャッシュを消去

**`gh alias`のサブコマンド**
- `set` / `delete`：エイリアスの作成または削除
- `list`：すべてのエイリアスを表示
- `import`：YAMLファイルからエイリアスを一括インポート

---

## 2 リポジトリ

リポジトリとコードスニペットの作成、クローン、管理を行う。

| コマンド | 用途 |
|---------|---------|
| `gh repo` | リポジトリのライフサイクル全体の管理 |
| `gh gist` | GitHub Gist（単一ファイルのスニペット）の管理 |

**`gh repo`のサブコマンド**
- `create` / `delete`：リポジトリの新規作成または削除
- `clone` / `fork`：ローカルコピー
- `list`：ユーザー/組織のリポジトリを列挙
- `view`：リポジトリを開く、または内容を確認
- `edit`：設定（公開範囲、トピックなど）を変更
- `rename` / `archive` / `unarchive`
- `sync`：上流の変更をフォークに取り込む
- `set-default`：現在のディレクトリのデフォルトリポジトリを固定
- `deploy-key`：デプロイキーの管理
- `gitignore` / `license`：テンプレートの閲覧
- `autolink` / `ruleset`：リポジトリの高度な設定

**`gh gist`のサブコマンド**
- `create` / `delete`：Gistの新規作成または削除
- `clone`：ローカルコピー
- `edit` / `rename`：内容またはファイル名の変更
- `list` / `view`：自分のGistの閲覧

---

## 3 コラボレーション

日常的なレビューのワークフローであるプルリクエスト、issue、ラベルを管理する。

| コマンド | 用途 |
|---------|---------|
| `gh pr` | プルリクエストのライフサイクル |
| `gh issue` | issueのライフサイクル |
| `gh label` | ラベルの管理 |

**`gh pr`のサブコマンド**
- `create` / `close` / `reopen` / `merge` / `revert`
- `list` / `view` / `status`
- `checkout`：PRのブランチをローカルにチェックアウト
- `diff`：変更されたファイルを表示
- `edit`：タイトル、本文、担当者、ラベルなどを更新
- `review`：承認/変更要求/コメント
- `comment`：コメントを追加
- `ready`：ドラフトPRを準備完了としてマーク
- `checks`：CIのステータスを表示
- `update-branch`：ベースブランチをリベース/マージで取り込む
- `lock` / `unlock`：会話をロック

**`gh issue`のサブコマンド**
- `create` / `close` / `reopen` / `delete`
- `list` / `view` / `status`
- `edit`：フィールドを更新
- `comment`：コメントを追加
- `develop`：リンクされたブランチを管理
- `transfer`：別のリポジトリに移動
- `pin` / `unpin`
- `lock` / `unlock`

**`gh label`のサブコマンド**
- `create` / `delete` / `edit`
- `list`：リポジトリ内のラベルを一覧表示
- `clone`：あるリポジトリから別のリポジトリへラベルをコピー

---

## 4 プロジェクトと組織

GitHub Projectsのボードと組織のメンバーシップを管理する。

| コマンド | 用途 |
|---------|---------|
| `gh project` | GitHub Projects（v2）のボードとアイテム |
| `gh org` | 組織の一覧表示 |

**`gh project`のサブコマンド**
- `create` / `delete` / `close` / `copy`
- `edit`：名前または説明を変更
- `list` / `view`
- `mark-template`：テンプレートプロジェクトとしてマーク
- `link` / `unlink`：リポジトリまたはチームに紐付け
- `field-create` / `field-delete` / `field-list`
- `item-create` / `item-add` / `item-edit` / `item-archive` / `item-delete` / `item-list`

**`gh org`のサブコマンド**
- `list`：認証済みユーザーの組織を一覧表示

---

## 5 CI/CD（GitHub Actions）

ワークフロー、実行、キャッシュ、およびそれらが使用するシークレット/変数を管理する。

| コマンド | 用途 |
|---------|---------|
| `gh workflow` | ワークフロー定義の管理 |
| `gh run` | ワークフロー実行の確認と制御 |
| `gh cache` | Actionsキャッシュの管理 |
| `gh secret` | 暗号化されたシークレットの管理 |
| `gh variable` | 平文の変数の管理 |

**`gh workflow`のサブコマンド**
- `list` / `view`
- `run`：`workflow_dispatch`イベントをトリガー
- `enable` / `disable`

**`gh run`のサブコマンド**
- `list` / `view` / `watch`
- `cancel` / `rerun` / `delete`
- `download`：アーティファクトを取得

**`gh cache`のサブコマンド**
- `list` / `delete`

**`gh secret`のサブコマンド**
- `set` / `delete` / `list`

**`gh variable`のサブコマンド**
- `set` / `get` / `delete` / `list`

---

## 6 リリース

バージョン付きの成果物を公開・配布する。

| コマンド | 用途 |
|---------|---------|
| `gh release` | GitHub Releasesと添付アセットの管理 |

**`gh release`のサブコマンド**
- `create` / `delete` / `edit`
- `list` / `view`
- `upload` / `download`：アセットの管理
- `delete-asset`：単一のアセットを削除
- `verify` / `verify-asset`：Sigstoreのアテステーションを確認

---

## 7 開発環境

クラウドベースの開発環境。

| コマンド | 用途 |
|---------|---------|
| `gh codespace`（`gh cs`） | GitHub Codespacesの作成と接続 |

**`gh codespace`のサブコマンド**
- `create` / `delete` / `stop` / `rebuild`
- `list` / `view` / `edit`
- `ssh`：SSHセッションを開く
- `code`：VS Codeで開く
- `jupyter`：JupyterLabで開く
- `cp`：codespaceとの間でファイルをコピー
- `ports`：転送されたポートを一覧表示
- `logs`：codespaceのログをストリーミング

---

## 8 検索とナビゲーション

コンテンツを検索し、概要をひと目で把握する。

| コマンド | 用途 |
|---------|---------|
| `gh search` | GitHub全体の全文検索 |
| `gh browse` | GitHubのURLをブラウザで開く |
| `gh status` | 自分の未解決のPR、issue、通知をリポジトリ横断で概観 |

**`gh search`のサブコマンド**
- `repos` / `code` / `commits` / `issues` / `prs`

---

## 9 拡張性とAPI

APIへの直接アクセス、拡張機能、ツール連携。

| コマンド | 用途 |
|---------|---------|
| `gh api` | 認証済みのREST APIまたはGraphQL APIの呼び出し |
| `gh extension` | サードパーティ製`gh`プラグインのインストールと管理 |
| `gh attestation` | Sigstoreによる成果物アテステーションの作成と検証 |
| `gh completion` | シェル補完スクリプトの生成 |
| `gh copilot` | GitHub Copilot CLIとの統合（プレビュー） |

**`gh api`の主なフラグ**
- `-X METHOD`：HTTPメソッドを上書き
- `-F key=value`：型付きフィールド（JSONへの型変換）
- `-f key=value`：生の文字列フィールド
- `--paginate`：全ページを自動取得
- `--jq`：jqで出力をフィルタリング
- `--template`：Goテンプレートで整形
- `graphql`エンドポイント：API v4を使用

**`gh extension`のサブコマンド**
- `install` / `remove` / `upgrade`
- `list` / `search` / `browse`
- `create`：新しい拡張機能の雛形を作成
- `exec`：名前を指定して拡張機能を実行

```sh
git lfs install # Initialize git-lfs in the repository
git lfs track "<pattern>" # Create `.gitattributes` which tells git-lfs which files to track 
git add .gitattributes
git add <large-files>
git commit -m'<commit-message>' # Commit .gitattributes and large files at the same time
git push
```
