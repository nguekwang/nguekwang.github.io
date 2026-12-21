---
title: 歴史を知っておくと理解しやすい！
genre: dev-tools
---

1. **アジャイル**
1. **DevOps**
1. **CI/CD**


# 速く開発したい つよつよエンジニアたちが始めたアジャイル開発
**開発途中で発生する変更や問題点に柔軟に対応していく開発方式です。**
しかし、前提としてチーム全員に高度な開発力が必要で、綿密なコミュニケーションを取れる組織体制を整えていないと品質が担保されません。

ちなみに、**アジャイル**の対義語である**ウォーターフォール**開発とは、
[ **要件定義**->**設計書**->**実装**->**テスト** ]
という工程を前から順番に厳守する開発手法のことで、アジャイルよりも**高い品質を担保**できますが、**柔軟性は低い**です。

# "DevOps"とは、開発チームに安寧をもたらす平和の思想
ソフトウェア業界に新しい風を吹き込むアジャイル開発ですが、
迂闊に導入を進めてしまうと、開発チームのオフィスは**争いが絶えない火の海**と化してしまいます。なぜなら、**開発チーム**と**運用チーム**(**インフラチーム**)の利害が対立するようになるからです。

#### 開発チームの主張‍
**小さい単位のリリース沢山させて欲しい！**
アジャイル開発のようなある意味 "雑" な開発では、
大きな改修を一気にリリースするのは怖い！
だから、小さな新機能や小さなバグ改修をちまちまとリリースしたい！

#### 運用チームの主張
**リリースの数をなるべく少なくしてほしい！**
開発チームは簡単に「リリースしてほしい」なんて言ってくるが、
リリースとは**非常に手間/時間がかかり**、かつ**少しのミスが致命的ダメージを与えてしまう**大変な業務なんだ！
なぜこのストレス/プレッシャーにもっと多く晒されなければならないんだ

### DevOpsとは平和思想だ
できるだけ沢山リリースしたい開発チームと、
できるだけリリースを減らしたい運用チーム。
その両者の利害をピッタリ調整するような方針を提示する、
いわば "**平和思想**" こそが**DevOps**なのです。

そんなありがたいDevOpsの教えはズバリ
**リリースをガンガン増やせ**！！というものです。
ただし
"**運用チームの負担はほぼ0になるようにしてね**"
という条件付きです。

#### 開発チームの業務の変化
開発チームは、運用チームを頼ることなく、
自分たちでも沢山リリースできるようになります。
また、自分が書いたコードなので、
リリース後にアラートやエラーが発生しても
簡単に改修することができます。

#### 運用チームの業務の変化
自動化や仕組み化によってリリース作業が非常に楽になります。
リリース業務の手間が大きく減ったので、
本業である環境の整備や保守/運用に
より多くの時間を投下することができるようになります。

もしこれらを本当に実現できたら、総じて、
**簡単に**、**迅速に**、**安全に**、
リリース作業をできるようになります。

# CI/CDツールが 平和思想 "DevOps" を実現する
あまりに都合のいい平和思想ですが、
CD/CIツールを使えば実現できます。
## CIとは
## CDとは
継続的デリバリー/デプロイ

# CircleCIがやはり強い

## アプリの種類ごとの使い方
### Webアプリ
### モバイルアプリ
### デスクトップアプリ

## セットアップの流れ
1. CircleCIプロジェクトを作る
1. `.circleci/config.yml`を追加する

# CircleCIとは?
「**CircleCIとはなんぞや？**」と聞かれたら、
とりあえず
**`.circleci/config.yml`というYAMLファイルに「ワークフロー」を設定すること**
だと思ってもらって大丈夫だと思います。

# CircleCIは、開発を楽チンにするためにある!
多くのチーム開発において、開発は以下のような順番で行われます。
1. **設計**: 計画を立てる
1. **実装**: 実際にコードを書く
1. **テスト**: バグらないかどうか確認する
1. **デプロイ**: 書いたコードをサーバーにアップロードする

しかし、これらを実際に行うのは非常に大変で、手間がかかります。

現在は、**実装**で書いたコードは**GitHub**(要はコードを保管するGoogleDriveのようなストレージ)にアップロードする(**PUSHする**)ことが普通です。

一つのプロジェクトには一つの**GitHubレポジトリ**(フォルダ)があります。

そして、一つの**GitHubレポジトリ**に一つの**CircleCIプロジェクト**があります。

そして、一つの**CircleCIプロジェクト**に対応する**GitHubレポジトリ**には
**`.circleci/config.yml`** というファイルが存在します。

# ワークフローの一生を見てみよう！
「**ワークフロー**」とは、沢山の処理が集まったものです。
ここから、一つのワークフローが、
1. **なにでできているのか**
1. **どのようにコード化されているのか**
1. **どのように実行が始まるのか**
1. **ワークフローの終わり**

という観点で解説していきます。

## 1 「ワークフロー」はなにでできているのか
1. **ワークフロー**: 色んなジョブを組み合わせたものこと。
1. **ジョブ**: 色んなステップを組み合わせたもの。
1. **ステップ**: １つの処理のこと。
1. (1) **ワークフロー** > (2) **ジョブ** > (3) **ステップ**

大枠を理解するには、一旦ジョブやステップなどの細かい事項は無視して進めると良いかもしれません。
ただ、実際の業務で使うのであれば、ワークフローの知識だけではたりません。以下、ジョブとステップそれぞれについても解説します。

## 2 ワークフローはどのようにコード化されているのか
```yaml
workflows:
  version: 2
  1st_workflow:
    jobs: # ここから下にジョブを書いていく
      - job_1_1 # 1つ目のジョブ
      - job_1_2 # 2つ目のジョブ
      - job_1_3 # 3つ目のジョブ...
```
「**1. 「ワークフロー」はなにでできているのか**」でも書いた通り、<br>**ワークフロー**は、いくつかの**ジョブ**からできています(**ジョブ**は1つしかなくても良い)。<br>そして、**ワークフロー**の中の**ジョブ**たちは、すべて**同時並行で実行**されます。

しかし、同時並行で動いて欲しくないこともあります。つまりは
**1つ目が終わったら2つ目、2つ目が終わったら3つ目...**
というように実行させたいこともあります。

その場合は、`requires`という**ステップ**を追加して、以下のような工夫をします。
"require"とは「必要とする」という意味ですね。
つまり、「実行するのに〇〇というジョブが必要」ということを書いているのです。
```yaml
workflows:
  version: 2 # これはワークフロー自体とは関係ない。使うCircleCIのバージョンを指定している。
  1st_workflow:
    jobs:
      - job_1_1:
          # job_1_1内のステップ達...
      - job_1_2:
          requires:
            - job_1_1 # ←これをつけておくと、"job_1_1"の後に下のステップが実行される
          # job_1_2内のステップ達...
      - job_1_3:
          requires:
            - job_1_2 # ←これをつけておくと、"job_1_2"の後に下のステップが実行される
          # job_1_3内のステップ達...
```

### executorsキー
`executors`を使うと、複数のジョブで共通の実行環境を使い回せます(CircleCI 2.1以降)。
```yaml
version: 2.1 # 2.1以降じゃないとexecutors使えない
executors:
  my-executor:
    docker:
      - image: cimg/ruby:2.7.1-node
jobs:
  build:
    executor: my-executor
    steps:
      - run: echo Hello World
```

### commandsキー
`commands`を使うと、複数のジョブで再利用できるステップのまとまりを定義できます。
```yaml
version: 2.1 # 2.1以降じゃないとcommands使えない
commands:
  sayhello:
    steps:
      - run: echo Hello World

jobs:
  build:
    docker:
      - image: cimg/base:2024.01
    steps:
      - sayhello
```

## 3 「ワークフロー」の始まり(トリガー)
実際にコード化することができたら、実行します！
「ワークフロー」は原則、**GitHubにPUSH**された瞬間に実行されます。
* プッシュ(デフォルト)
* スケジュール
1. **設計**: 計画を立てる
1. **実装**: 実際にコードを書く(書き終わったら**GitHubにPUSHする**)
1. **テスト**: バグらないかどうか確認する
1. **デプロイ**: 書いたコードをサーバーにアップロードする

## 4 ワークフローの終わり
ワークフローが
* **RUNNING**：実行中
* **NOT RUN**：まだ実行していない
* **CANCELLED**：実行がキャンセルされた
* **FAILING**：ジョブが失敗したが、ほかのジョブが実行中である
* **FAILED**：ジョブが失敗し、ワークフローの実行が終了した
* **SUCCESS**：ジョブがすべて成功し、ワークフローの実行が終了した
* **ON HOLD**：ジョブが承認されるのを待機している
* **NEEDS SETUP**：ワークフローの設定方法に間違いがある

## ワークフローは沢山追加できる
ここまでワークフローの一生を見てきました。
<br>実は、ワークフローとは1つの`config.yml`に幾つでも定義することができます。
<br>以下のように`workflows`の下に自由に追加できます。
<br>様々なワークフローを定義して、どんどん開発を楽チンにしましょう！
```yaml
workflows:
  version: 2
  1st_workflow: # 実施は自由に「ワークフロー」に名前をつけられるよ
    jobs:
      - job_1_1
      - job_1_2
      - job_1_3
  2nd_workflow: # 実施は自由に「ワークフロー」に名前をつけられるよ
    jobs:
      - job_2_1
      - job_2_2
      - job_2_3
  3rd_workflow: # 実施は自由に「ワークフロー」に名前をつけられるよ
    jobs:
      - job_3_1
      - job_3_2
      - job_3_3
  4th_workflow: # 実施は自由に「ワークフロー」に名前をつけられるよ
    jobs:
      - job_4_1
      - job_4_2
      - job_4_3
  5th_workflow: # 実施は自由に「ワークフロー」に名前をつけられるよ
    jobs:
      - job_5_1
      - job_5_2
      - job_5_3
```

【参考文献】
1. https://circleci.com/docs/
1. 浦井 誠人; 大竹 智也; 金 洋国. **CircleCI実践入門──CI/CDがもたらす開発速度と品質の両立**<br>WEB+DB PRESS plus (Japanese Edition) (p. 147). 株式会社技術評論社. Kindle Edition.

# ジョブとは、ステップを集めたもの
ジョブをいくつか集めてワークフローになる。

# ジョブは主に「(1)実行環境」と「(2)ステップ」でできている！
ジョブの構成要素は以下の通りです。

## 1 「実行環境」とは、「パソコンの種類」のこと！
「**実行環境**」とは、「**パソコンの種類**」のことだと思ってください。
「**実行環境**」の具体的には、以下のようなものがります。
* **Docker** (`docker`)
* **Mac** (`macos`)
* **Linux** (`machine`)

### Docker
Dockerをジョブの**実行環境**として使用する場合、以下の情報を登録できます。
#### 必須
|キー|データ型|選択肢|記述|
|---|---|---|---|
|`image`|文字列||実行環境として使用したいDockerイメージ|
#### オプション
|キー|データ型|選択肢|記述|
|---|---|---|---|
|`name`|文字列||他のコンテナからアクセスする際のDockerの名前(ホスト名)。|
|`user`|文字列||コンテナ内でコマンドを実行するユーザを指定|
|`entrypoint`|文字列, リスト||コンテナの起動時に実行されるコマンド|
|`command`|文字列, リスト||エントリーポイントの引数を指定する。エントリーポイントが定義されていなければコンテナ起動時にPID1となるコマンドになる|
|`environment`|マップ||環境変数|
|`auth`|マップ|||Docker loginで使用する認証情報を指定する|
|`aws_auth`|マップ||ECRにホストされているイメージを使用するための認証情報に指定する|

```yaml
jobs:
  my-job:
    docker:
      image: # 必須
      name:
      entrypoint:
      command:
      user:
      environment:
      auth:
      aws_auth:
```
### Dockerの例
```yaml
jobs:
  my-example-job:
    docker:
      image: node:14
      name: my-docker-container # 初期値はlocalhost経由でアクセス可能
      entrypoint: ["/bin/sh", "-c"] # 文字列/リスト。Dockerコンテナの起動時に実行されるコマンドで指定。Dockerfileのエントリーポイントを上書き。
      command: ["echo", "Hello World"] # 文字列/リスト。エントリーポイントの引数を指定。エントリーポイントがない場合はコンテナ起動時にPID1となるコマンドになる。
      user: "1001:1001" # 文字列。コンテナ内でコマンドを実行するユーザを指定。
      environment: # マップ。環境変数。
        NODE_ENV: production
        API_KEY: abcdef12345
      auth: # マップ。`docker login`で使用する認証情報を指定する。
        username: my-username
        password: my-password
        aws_auth: # ECRにホストされているイメージを使用するための認証情報を指定する。
          access_key_id: YOUR_AWS_ACESS_KEY
          secret_access_key: YOUR_AWS_SECRET_KEY
          region: us-west-1
```
### Mac
```yaml
jobs:
  my-job:
    macos:
      xcode: # 文字列、必須。VMにインストールするバージョンを指定する。
```

### Machine
#### 必須
|**キー**|**データ型**|**記述**|
|---|---|---|
|`image`|文字列|Specifies the image to use. For available images, refer to "Available machine images".|

#### オプション
|**キー**|**データ型**|**記述**|
|---|---|---|
|`docker_layer_caching`|ブーリアン|使うイメージを指定するSpecify `true` to enable Docker layer caching. A paid account is required to use this feature.|

```yaml
jobs:
  my-job:
    image: # 文字列 使用するイメージをAvailable machine imagesから指定する。
    docker_layer_caching: # ブーリアン Dockerレイヤキャッシングを有効にする。有償アカウントが必要。
```

## 2 「ステップ」とは
ジョブより小さい単位の処理。

ワークフローは、ファイルを処理することができる(`persist_to_workspace`)。

## 3 その他のキー
(1)「**実行環境**」・(2)「**ステップ**」を定義したら、**ジョブ**は完成も同然です。他に指定できるキー:
`shell`
`environment`
`parallelism`
`working_directory`
`resource_class`
```yaml
jobs:
  my-job:
    # ↓↓↓必須
    docker:
      - image: circleci/node:14.17-browsers
    # ↑↑↑必須

    # ↓↓↓ここから任意
    shell: /bin/bash --login
    environment:
      NODE_ENV: production
      APP_VERSION: 1.0.0
    parallelism: 3
    working_directory: ~/my-app
    resource_class: medium
    # ↑↑↑ここまで任意

    # ↓↓↓必須
    steps:
      - checkout
      - run:
          name: Print Environment and Working Directory
          command: |
            echo "Running in environment $NODE_ENV"
            echo "Working directory is $(pwd)"
            echo "Parallel instance: $CIRCLE_NODE_INDEX"
    # ↑↑↑必須
```

# ステップ: 0から作っても、テンプレを使ってもいい！
1. オリジナルのステップを作る
1. 元々用意されてるステップを使う

## オリジナルのステップを作る
### runキーの設定内容

|**キー**|**型**|**説明**|**初期値**|
|---|---|---|---|
| `command` (必須) |文字列|シェルが実行するコマンドを設定する|-|
|`name`|文字列| UIに表示するためのステップのタイトルを設定する。初期値はcommandの文字列 |
|`shell`| 文字列   | コマンド実行に用いるシェルを設定する。初期値は/bin/sh -eo pipefail。 詳しくはコラム「シェルオプションの初期値」を参照 |
|`environment`|文字列|commandのローカルスコープとなる環境変数を設定する|
|`background`|真偽値|バックグラウンドで実行するかどうかを設定する。初期値は`false`|
|`working_directory`| 文字列   | 実行ディレクトリを設定する。ジョブのworking_directoryからの相対パス。初期値は`/` |
|`no_output_timeout`| 文字列   |`"20m"`, `"1.25h"`, `"5s"`のように単位付き数値で、出力のないコマンドの実行可能時間を設定する。何も指定しない場合はタイムアウトする |
|`when`|文字列|ステップをいつ実行するかを設定する。`always`、`on_success`、`on_fail`の中から1つを指定する。初期値は`on_success`|
```yaml
jobs:
  my-job:
    docker:
      - image: my-docker-image
    steps:
      - checkout
      - run:
          name: Print Environment and Working Directory
          command: echo Hello World!
          shell:
          environment:
          background:
          working_directory:
          no_output_timeout:
          when:
```

```yaml
jobs:
  my-job:
    docker:
      - image: my-docker-image
    steps:
      - checkout
      - run:
          name: Print Environment and Working Directory
          command: echo Hello World!
```

## 元々用意されてるステップを使う

### 条件によって実行するステップを変える
```yaml
jobs:
  my-job:
    docker:
      - image: my-docker-image
    steps:
      - when:
          condition:
          steps:
            - run: echo "Hello World!"
      - unless:
          condition:
            - run: echo "Condition not met"
```
条件の演算子: `and` / `or` / `equal` / `not`

### 主なビルトインステップ
- setup_remote_docker
- save_cache/restore_cache
- deploy (非推奨)
- store_artifacts
- store_test_results
- persist_to_workspace/attach_workspace
- add_ssh_keys

# パフォーマンス改善・フロー改善
以下の2つの観点で最適化する。
* パフォーマンス改善
* フロー改善

## パフォーマンス改善
大規模な開発だと、すべてのテストが完了するのに10分~1時間かかることもある。Pushを躊躇っちゃうし、テストが走ってる間時間を持て余し、開発チーム全体の効率を下げてしまう。改善策:
1. 複数ジョブの並行処理
1. ジョブ内の複数ステップの並行処理(有料プラン)
1. キャッシュ
1. リソースクラスの変更

### キャッシュ
CircleCIに関わらず、高速化/最適化にはキャッシュは不可欠です。パッケージのインストール時間の短縮に有効。

その他の最適化ポイント:
- 最適化済みDockerイメージ
- テストサマリ
- ジョブ内並列実行
- リソースクラス

## フロー改善
こちらは、ヒューマンエラーが起きた時に行います。
一般的なテストでは検知できないものも含めて、最大限チーム開発における作業を仕組み化する。
