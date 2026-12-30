---
title: Amazon Web Services（AWS）
genre: computers
---

# 目次

1. 目的
2. サービス分類スキーマ
3. meta / config
4. manipulation
5. 補助的操作
6. 主要概念
7. 一般的なアーキテクチャパターン
8. 有用なリソース

---


# 1 目的


本ページは、世界有数のクラウドコンピューティングプラットフォームであるAmazon Web Services（AWS）の体系的なリファレンスである。サービスと操作は**コマンド階層スキーマ**に従って整理する。これは、**meta / config**（プラットフォームレベルの設定とアイデンティティ）と**manipulation**（CRUDによって分割されるリソースのライフサイクル操作）からなる、MECEな2カテゴリ分類である。この構造は、CLIツール用のテンプレートを踏襲し、クラウドサービスの操作向けに適合させたものである。


---


# 2 サービス分類スキーマ


## トップレベルのカテゴリ


| カテゴリ | 説明 |
| ----------------- | ------------------------------------------------------------------------------------------------------- |
| **meta / config** | 認証、アクセス制御、監視、およびAWS自体の設定のためのプラットフォームレベルのサービス |
| **manipulation** | クラウドリソースを操作するサービス。さらにCRUDによって分類される |


## manipulationのサブカテゴリ


| サブカテゴリ | 説明 |
| ------------ | ------------------------------------------------------------------------------ |
| **Create** | 新しいクラウドリソース（インスタンス、バケット、データベース、関数など）をプロビジョニングする |
| **Read** | 既存のリソースを変更せずに照会、一覧表示、詳細表示、または監視する |
| **Update** | 既存のリソースを変更、スケーリング、パッチ適用、または再構成する |
| **Delete** | リソースを終了、削除、またはプロビジョニング解除する |


---


# 3 meta / config


AWS環境自体を構成、保護、統制するサービスであり、その中で稼働するワークロードを対象とするものではない。


### `IAM`：Identity and Access Management

- ユーザー、グループ、ロール、ポリシーを管理する
    - **ユーザー/グループ**：権限の範囲が限定された人間のアイデンティティ
    - **ロール**：サービスやクロスアカウントアクセスに割り当て可能なアイデンティティ
    - **ポリシー**：許可/拒否ルールを定義するJSONドキュメント
    - **最小権限の原則**：必要最小限の権限のみを付与する

### `Organizations`

- 単一のルートの下で複数のAWSアカウントを一元管理する
    - **サービスコントロールポリシー（SCP）**：アカウント全体にガードレールを適用する
    - **一括請求**：組織全体で請求を統合する

### `CloudTrail`

- AWSアカウント内で行われたすべてのAPI呼び出しの監査ログ
    - 誰が、いつ、どこから、何を行ったかを追跡する
    - CloudWatchと連携し、不審なアクティビティに対してアラートを発する

### `Config`

- AWSリソースの設定変更を継続的に追跡・記録する
    - コンプライアンスルールに照らしてリソースを評価する
    - リソースごとの完全な設定履歴を表示する

### `KMS`：Key Management Service

- データ暗号化用の暗号鍵を作成・管理する
    - S3、EBS、RDSをはじめ、大半のAWSサービスと連携する
    - カスタマー管理キー（CMK）およびAWS管理キーをサポートする

### `Secrets Manager`

- 認証情報やシークレットを安全に保存、ローテーション、取得する
    - RDS、Redshift、DocumentDBの自動ローテーション

### `WAF`：Web Application Firewall

- 一般的な攻撃手法（SQLi、XSSなど）からWebアプリケーションを保護する
    - CloudFront、API Gateway、ALBに関連付ける

### `Shield`

- DDoS防御サービス
    - **Standard**：自動的かつ常時有効な保護（無料）
    - **Advanced**：24時間365日対応のDDoS対応チームによる強化された保護

---


# 4 manipulation


クラウドリソースに対する主な作用によって整理したサービス。


## Create


**新しいリソースをプロビジョニングする**サービスと操作。


`EC2`：Elastic Compute Cloud

- クラウド上で仮想マシンインスタンスを起動する
    - インスタンスタイプ（CPU、メモリ、GPUの構成）を選択する
    - セキュリティグループ、キーペア、IAMロールを関連付ける
    - ベースOSとしてAMI（Amazon Machine Image）を選択する

`Lambda`

- イベントによってトリガーされるサーバーレス関数をデプロイする
    - ハンドラー、ランタイム（Python、Node.js、Goなど）、メモリを定義する
    - トリガー（API Gateway、S3イベント、SQS、EventBridge）を設定する

`ECS / EKS`

- コンテナ化されたワークロードを起動する
    - **ECS**：AWSが管理するDockerコンテナ
    - **EKS**：AWSが管理するKubernetesクラスター

`S3`：Simple Storage Service（バケットの作成）

- オブジェクトストレージのバケットを作成する
    - リージョン、バージョニング、アクセスポリシー、暗号化を設定する
    - 静的ウェブサイトホスティングまたはレプリケーションルールを有効にする

`RDS`：Relational Database Service

- マネージドリレーショナルデータベースのインスタンスをプロビジョニングする
    - エンジン：MySQL、PostgreSQL、Oracle、SQL Server、MariaDB
    - マルチAZ、ストレージタイプ、バックアップ保持期間を設定する

`DynamoDB`

- キー・バリュー構造またはドキュメント構造のNoSQLテーブルを作成する
    - パーティションキーと任意のソートキーを定義する
    - 読み取り/書き込みキャパシティモード（オンデマンドまたはプロビジョンド）を設定する

`VPC`：Virtual Private Cloud

- 分離された仮想ネットワークをプロビジョニングする
    - CIDRブロック、サブネット（パブリック/プライベート）、ルートテーブルを定義する
    - インターネットゲートウェイまたはNATゲートウェイを関連付ける

`Lambda` / `Step Functions`

- 複数ステップのサーバーレスワークフローをステートマシンとして構成する

---


## Read


既存のリソースを**照会、一覧表示、または監視する**サービスと操作。


`CloudWatch`

- すべてのAWSリソースにわたってメトリクス、ログ、アラームを監視する
    - **メトリクス**：CPU、メモリ、リクエスト数、エラー率
    - **ログ**：ログの一元的な取り込みとクエリ
    - **アラーム**：通知またはAuto Scalingのアクションをトリガーする
    - **ダッシュボード**：リソースの健全性をリアルタイムで可視化する

`EC2`：インスタンスの詳細表示

- 実行中、停止済み、または終了済みのインスタンスを一覧表示・検査する
    - 状態、タグ、リージョン、アベイラビリティーゾーンで絞り込む

`S3`：一覧表示/検査

- バケットとオブジェクトを一覧表示し、メタデータ、ACL、ポリシーを確認する

`RDS`：詳細表示

- インスタンスのステータス、エンドポイント、パラメータグループ、スナップショットを確認する

`Cost Explorer`

- AWSの支出傾向を時系列で分析する
    - サービス、リージョン、アカウント、タグで絞り込む
    - 過去の使用状況に基づいて将来のコストを予測する

`Trusted Advisor`

- コスト、パフォーマンス、セキュリティ、耐障害性、サービスの制限にわたる推奨事項を確認する

`Health Dashboard`

- AWSサービスの現在および過去のステータスとイベントを確認する

---


## Update


既存のリソースを**変更または再構成する**サービスと操作。


`EC2`：変更/サイズ変更

- インスタンスタイプを変更する（停止/起動が必要）
- セキュリティグループ、IAMロール、EBSボリュームを変更する

`Auto Scaling`

- 需要に応じてEC2インスタンスの数を自動的に調整する
    - **垂直スケーリング**：インスタンスサイズ（CPU/RAM）を増強する
    - **水平スケーリング**：ロードバランサーの背後にインスタンスを追加する
    - CloudWatchアラームによってトリガーされるスケーリングポリシーを定義する

`S3`：ポリシー/ライフサイクルルールの更新

- バケットポリシー、CORSルール、レプリケーション、ライフサイクルの移行を変更する
    - N日後にオブジェクトをGlacierに移行する
    - オブジェクトを自動的に失効させる

`RDS`：変更

- ストレージを拡張し、インスタンスクラスを変更し、パラメータグループを更新する
- マルチAZまたはリードレプリカを有効化/無効化する

`IAM`：ポリシーとロールの更新

- ユーザー、グループ、ロールに対してポリシーをアタッチまたはデタッチする
- アクセスキーをローテーションし、信頼関係を更新する

`ELB`：Elastic Load Balancing

- 負荷分散ルールを設定・更新する
    - **ALB**（Application）：パスまたはホストによるHTTP/HTTPSルーティング
    - **NLB**（Network）：TCP/UDPの超低レイテンシルーティング
    - **GLB**（Gateway）：サードパーティのアプライアンスにトラフィックをルーティングする

`Route 53`

- DNSレコードとルーティングポリシーを更新する
    - **シンプル/加重/レイテンシー/フェイルオーバー/位置情報**ルーティング

---


## Delete


リソースを**終了またはプロビジョニング解除する**サービスと操作。


`EC2`：インスタンスの終了

- インスタンスを完全に削除する。EBSルートボリュームはデフォルトで削除される
    - インスタンスを保持するには、終了（terminate）ではなく停止（stop）を使用する

`S3`：オブジェクト/バケットの削除

- 個々のオブジェクトを削除するか、バケットを空にしてバケット全体を削除する
    - バージョニングが有効なバケットでは、まずすべてのバージョンを削除する必要がある

`RDS`：インスタンスの削除

- データベースインスタンスを削除する。任意で最終スナップショットを作成できる
    - 自動バックアップはインスタンスとともに削除される

`Lambda`：関数の削除

- 関数とそのすべてのバージョンおよびエイリアスを削除する

`VPC`：削除

- 依存するすべてのリソース（サブネット、IGW、ルートテーブル）をデタッチ/削除した後にVPCを削除する

`CloudFormation`：スタックの削除

- スタックによってプロビジョニングされたすべてのリソースを1回の操作で削除する
    - 特定のリソースを保持するための削除ポリシーをサポートする

---


# 5 補助的操作


以下のサービスは、単一のリソースタイプに対するCRUDにきれいに対応しない。これらは複数のリソースのライフサイクルにまたがって動作するか、統合およびオーケストレーションの層として機能する。


### アプリケーション統合


分散システムを接続し、イベント駆動型アーキテクチャを実現するサービス。

- **SQS**：メッセージキューイング。プロデューサーとコンシューマーを分離する
- **SNS**：Pub/Sub通知。複数のサブスクライバーにファンアウトする
- **EventBridge**：サーバーレスイベントバス。AWSサービスやSaaSアプリからのイベントをルーティングする
- **API Gateway**：RESTful APIおよびWebSocket APIを公開・管理する。クライアントとバックエンドサービスの間に位置する

### 機械学習・AI


MLモデルを構築・デプロイするためのマネージドプラットフォーム。

- **SageMaker**：データ準備、トレーニング、デプロイを含むMLライフサイクル全体
- **Rekognition**：画像・動画分析
- **Comprehend**：NLP（感情分析、エンティティ抽出、キーフレーズ抽出）
- **Bedrock**：基盤モデル（Claude、Titan、Llamaなど）へのAPIアクセス

### コンテンツ配信

- **CloudFront**：グローバルCDN。エッジロケーションでコンテンツをキャッシュし、低レイテンシで配信する
- **Lightsail**：小規模プロジェクト向けの簡易VPS。コンピューティング、ストレージ、ネットワーキングをまとめて提供する

---


# 6 主要概念


## リージョンとアベイラビリティーゾーン


AWSのインフラストラクチャは、**リージョン**（地理的な区域）と、リージョン内で物理的に分離されたデータセンターである**アベイラビリティーゾーン**（AZ）に分かれている。複数のAZにまたがってデプロイすることで、高可用性と耐障害性が得られる。


## 責任共有モデル

- **AWSが責任を負うのは**、クラウド*の*セキュリティ、すなわちハードウェア、物理インフラストラクチャ、マネージドサービスの層である。
- **顧客が責任を負うのは**、クラウド*内の*セキュリティ、すなわちデータ、OSの設定、ネットワーク設定、IAMポリシーである。

## IAMと最小権限の原則


AWSリソースへのすべてのアクセスは**IAMポリシー**によって統制される。タスクの実行に必要な最小限の権限のみを常に付与すること。長期的なアクセスキーよりもロールを優先すること。


## Infrastructure as Code（IaC）

- **CloudFormation**：JSON/YAMLテンプレートを用いるAWSネイティブの宣言型IaC
- **CDK**：TypeScript、Python、Javaでインフラストラクチャを定義し、CloudFormationにコンパイルする
- **Terraform**：AWSプロバイダーを幅広くサポートする、広く普及したオープンソースのIaCツール

---


# 7 一般的なアーキテクチャパターン


| パターン | 主要サービス | ユースケース |
| --------------- | ------------------------------------- | -------------------------------------------------- |
| EC2上のモノリス | EC2、RDS、ELB | 従来型の単一サーバーアプリケーション |
| マイクロサービス | ECS/EKS、API Gateway、DynamoDB | コンテナ化され、独立してスケーリング可能なサービス |
| サーバーレス | Lambda、API Gateway、DynamoDB、S3 | イベント駆動型、サーバー管理不要 |
| データレイク | S3、Glue、Athena、Redshift | クエリ機能を備えた生データの一元的な保存 |
| 静的サイト | S3、CloudFront、Route 53 | 高性能な静的ウェブサイトの配信 |
| MLパイプライン | SageMaker、S3、Lambda、Step Functions | モデルのトレーニングから推論までの一貫した処理 |


---


# 8 有用なリソース

- [AWS公式ドキュメント](https://docs.aws.amazon.com/)
- [AWS Well-Architectedフレームワーク](https://aws.amazon.com/architecture/well-architected/)
- [AWS無料利用枠](https://aws.amazon.com/free/)
- [AWS認定パス](https://aws.amazon.com/certification/)

# AWS CLI（`aws`）：サブコマンドリファレンス

`aws`コマンドに続けて指定できるサブコマンドのMECEなリファレンスであり、
**CLIコマンド整理テンプレート**（`cli-command-template`スキルを参照）に基づいて構成している。すなわち、
**meta / config**と**manipulation**（CRUDで分割）の2つのトップレベルカテゴリに加え、
単一のリソースライフサイクルにきれいに対応しない操作のための**auxiliary**セクションを設ける。

> AWS自体のサービスレベル（概念的）の分類は、
> ページに記載している。本ページはその**コマンドライン**版であり、それらのサービスを`aws`からどのように操作するかを示す。

---

## コマンドの構造

```
aws <command> <subcommand> [parameters] [options]
     │         │             │           └─ --profile / --region / --output / --dry-run ...
     │         │             └─ resource args (--bucket, --key, ...)
     │         └─ operation (cp, sync, create-bucket, put-object, ...)
     └─ service (s3, s3api, ec2, iam, sts, configure, ...)
```

S3コマンドには2つの系統があり、あらかじめ区別しておく価値がある。

| コマンド | レベル | 使用する場面 |
| --- | --- | --- |
| `aws s3` | 高レベル | 日常的なファイル転送：`cp`、`sync`、`mv`、`ls`、`rm` |
| `aws s3api` | 低レベル | S3 REST APIと1対1で対応：バケット/オブジェクトのきめ細かな制御（ポリシー、ACL、パブリックアクセスブロック、暗号化） |

---

## meta / config

CLI自体を検査または設定するコマンド（アイデンティティ、認証情報、リージョン、出力）。
いずれもワークロードのリソースには触れない。

### `aws configure`

認証情報/リージョン/出力形式を設定・確認する。`~/.aws/credentials`および`~/.aws/config`に保存される。

  - `aws configure`：アクセスキー、シークレット、リージョン、出力を対話形式で設定する
  - `aws configure list`：解決済みの設定と各値の取得元を表示する
  - `aws configure get <key>`：単一の設定を読み取る（例：`region`）
  - `aws configure set <key> <value>`：単一の設定を書き込む
  - `aws configure import`：CSVから認証情報をインポートする
  - `aws configure sso`：IAM Identity Center（SSO）プロファイルを設定する
    - `--profile <name>`：`default`ではなく名前付きプロファイルを操作対象とする

### `aws sso`

  - `aws sso login`：現在のプロファイルでSSOセッションを開始する
  - `aws sso logout`：キャッシュされたSSO認証情報を消去する

### `aws sts`：Security Token Service（アイデンティティ/一時的な認証情報）

  - `aws sts get-caller-identity`：「自分は誰か」の確認（有効なアカウント、ユーザー/ロールのARN）
  - `aws sts assume-role --role-arn <arn> --role-session-name <name>`：ロールの一時的な認証情報を取得する

### グローバルなメタフラグとヘルパー

  - `aws --version`：CLIのバージョン
  - `aws help` / `aws <command> help`：組み込みマニュアル
  - `--profile <name>`：名前付き認証情報プロファイルを選択する
  - `--region <region>`：対象リージョンを上書きする
  - `--output json|text|table|yaml`：レスポンスの形式
  - `--dry-run`：アクションを実行せずに権限を検証する（多くの`ec2`/`s3api`呼び出しでサポートされている）

---

## manipulation

CRUDで分割したリソース操作。S3については完全に示す（「プライベートアップロード」の実例）。
その他のサービスも同一のパターンに従うため、簡潔に列挙する。

### Create

リソースを初期化/追加/アップロードする。

#### `aws s3 mb s3://<bucket>`
  - バケットを作成（make）する
  - `--region <region>`：バケットを作成するリージョン

#### `aws s3 cp <src> s3://<bucket>/<key>`
  - 単一のオブジェクトをコピー/**アップロード**する（ローカル->S3、S3->ローカル、S3->S3）
  - `--recursive`：ディレクトリツリー全体をコピーする
  - `--sse AES256 | aws:kms`：アップロード時のサーバー側暗号化
  - `--sse-kms-key-id <id>`：`--sse aws:kms`用のKMSキー
  - `--storage-class STANDARD_IA|GLACIER|...`：対象のストレージクラス
  - オブジェクトをプライベートに保つ必要がある場合は、`--acl public-read`を指定**しない**こと。省略すればバケットのデフォルト（プライベート）が維持される

#### `aws s3 sync <src> s3://<bucket>/<prefix>`
  - ディレクトリ内の変更されたファイルおよび新規ファイルのみをアップロードする（冪等）
  - `--delete`：ソースに存在しないファイルを宛先から削除する
  - `--exclude` / `--include`：globフィルター

#### `aws s3api put-object --bucket <b> --key <k> --body <file>`
  - 完全な制御が可能な低レベルの単一オブジェクトアップロード
  - `--server-side-encryption aws:kms`：暗号化
  - `--content-type` / `--metadata`：オブジェクトのメタデータ

#### その他のサービス（Create）
  - `aws ec2 run-instances`：VMインスタンスを起動する
  - `aws iam create-user` / `create-role` / `create-policy`
  - `aws lambda create-function`
  - `aws dynamodb create-table`
  - `aws rds create-db-instance`

### Read

変更を加えずに一覧表示/表示/詳細表示/照会する。

#### `aws s3 ls [s3://<bucket>[/<prefix>]]`
  - バケット、またはバケット/プレフィックス配下のオブジェクトを一覧表示する
  - `--recursive`：すべてのキーを再帰的に一覧表示する
  - `--human-readable --summarize`：サイズと合計

#### `aws s3api list-buckets` / `list-objects-v2 --bucket <b>`
  - すべてのレスポンスフィールドを含むプログラムによる一覧取得

#### `aws s3api get-object --bucket <b> --key <k> <outfile>`
  - 単一のオブジェクトをダウンロードする（低レベル）

#### `aws s3api get-public-access-block --bucket <b>`
  - バケットのパブリックアクセスブロック設定を確認する（プライベートであることを検証する）

#### `aws s3api get-bucket-policy --bucket <b>` / `get-bucket-encryption --bucket <b>`
  - バケットポリシー/デフォルトの暗号化設定を読み取る

#### その他のサービス（Read）
  - `aws ec2 describe-instances`：インスタンスを一覧表示/検査する
  - `aws iam list-users` / `get-role`
  - `aws cloudwatch get-metric-data` / `aws logs tail`
  - `aws sts get-caller-identity` *（metaでもある：アイデンティティの確認）*

### Update

既存のリソースを変更/設定/パッチ適用/有効化/無効化する。

#### `aws s3api put-public-access-block --bucket <b> --public-access-block-configuration ...`
  - **プライベートを強制する**：パブリックACLとポリシーをブロックする
  - `BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true`

#### `aws s3api put-bucket-policy --bucket <b> --policy <json>`
  - バケットポリシーを置き換える（アクセスの許可/拒否）。非公開を保つには`Principal:"*"`を省略する。

#### `aws s3api put-bucket-encryption --bucket <b> --server-side-encryption-configuration ...`
  - デフォルトのサーバー側暗号化（SSE-S3またはSSE-KMS）を設定する

#### `aws s3api put-bucket-versioning --bucket <b> --versioning-configuration Status=Enabled`
  - バージョニングを有効にする

#### `aws s3api put-bucket-lifecycle-configuration --bucket <b> --lifecycle-configuration ...`
  - N日後にGlacierへ移行する/オブジェクトを失効させる

#### その他のサービス（Update）
  - `aws ec2 modify-instance-attribute`
  - `aws iam attach-user-policy` / `put-user-policy` / `update-access-key`
  - `aws lambda update-function-code` / `update-function-configuration`
  - `aws rds modify-db-instance`

### Delete

削除/破棄する。

#### `aws s3 rm s3://<bucket>/<key>`
  - オブジェクトを削除する
  - `--recursive`：プレフィックス/すべてのオブジェクトを削除する

#### `aws s3 rb s3://<bucket>`
  - バケットを削除（remove）する
  - `--force`：先にバケットを空にしてから削除する

#### `aws s3api delete-object --bucket <b> --key <k> [--version-id <v>]`
  - 低レベルの削除。バージョニングが有効なバケットでは、各`--version-id`を削除する必要がある

#### その他のサービス（Delete）
  - `aws ec2 terminate-instances`
  - `aws iam delete-user` / `delete-role` / `delete-policy`
  - `aws lambda delete-function`
  - `aws cloudformation delete-stack`：スタック全体を削除する

---

## auxiliary

単一のCRUD動詞に対応しない操作（共有、署名付きURLの発行、リソース横断的なフロー）。

#### `aws s3 presign s3://<bucket>/<key> --expires-in <seconds>`
  - **有効期限付きの署名付きURL**を生成し、プライベートオブジェクトを公開せずに共有できるようにする
  - デフォルトの有効期限は3600秒。SigV4では最大7日

#### `aws s3 mv <src> <dst>`
  - 移動（コピー後に削除）：CreateとDeleteにまたがる

#### `aws s3 website s3://<bucket> --index-document index.html`
  - 静的ウェブサイトホスティングを設定する（アクセスのセマンティクスを変更するため、単純なCRUDではない）

#### `aws cloudformation deploy` / `aws ec2 wait <condition>`
  - 多数のリソースにまたがって動作するオーケストレーション/ポーリング用のヘルパー

---

## 実例：プライベートアップロード（S3に関する質問から）

すべてをプライベートに保ったまま、エンドツーエンドで実行する手順。

```bash
# 1. (meta) confirm identity
aws sts get-caller-identity

# 2. (Create) make a bucket
aws s3 mb s3://my-private-bucket --region ap-northeast-1

# 3. (Update) lock it down — block all public access
aws s3api put-public-access-block \
  --bucket my-private-bucket \
  --public-access-block-configuration \
  BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true

# 4. (Create) upload, encrypted, no public ACL
aws s3 cp ./secret.pdf s3://my-private-bucket/docs/secret.pdf --sse AES256

# 5. (Read) verify it is private
aws s3api get-public-access-block --bucket my-private-bucket

# 6. (auxiliary) share temporarily without going public
aws s3 presign s3://my-private-bucket/docs/secret.pdf --expires-in 3600
```

---

## 関連項目

- `[Amazon Web Services (AWS)](../../../../notion/export/computer-science/amazon-web-services-(aws)/index.md)`：サービスレベルのCRUD分類
- `cli-command-template`スキル -> *CLIコマンド整理テンプレート*：本ページが従うスキーマ
- [AWS CLIコマンドリファレンス](https://docs.aws.amazon.com/cli/latest/reference/)
