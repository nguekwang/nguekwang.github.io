---
title: IaC、PaC
---

命名規則を IaC するなら、`人が読むルール文書` ではなく `機械が評価できるルールセット` に落とすのが中心になる。実務では「生成」「検証」「例外管理」を分けると運用しやすい。

## 基本方針

- 命名規則を `YAML` / `JSON` / `HCL` で定義する
- Terraform や Pulumi では、その定義から名前を組み立てる
- CI で「規則違反の名前」を検出する
- 例外は手動運用にせず、例外リストもコード管理する

## 設計イメージ

名前を以下のような要素に分解する。

- `org`
- `env`
- `region`
- `system`
- `resource_type`
- `sequence`

これを `"{org}-{env}-{region}-{system}-{resource_type}-{sequence}"` のようなテンプレートで管理する。

例：

```yaml
naming:
  separator: "-"
  parts:
    - org
    - env
    - region
    - system
    - resource_type
    - sequence
  constraints:
    max_length: 63
    allowed_charset: "^[a-z0-9-]+$"
  abbreviations:
    production: prd
    staging: stg
    japan-east: jpe1
    storage_account: st
```

## IaC への組み込み方

1. 名前を各 module 内で自由に書かせない
2. 共通 module / helper 経由で生成する
3. `locals` や共通関数に寄せる
4. provider ごとの差分を吸収する

Terraform の例：

```hcl
locals {
  name = join("-", [
    var.org,
    var.env,
    var.region,
    var.system,
    var.resource_type,
    format("%02d", var.sequence)
  ])
}
```

provider ごとの差分としては、Azure Storage の短い制限や S3 のグローバル一意制約などをルール化して吸収する。

## 検証の仕組み

- `tflint` の custom rule
- `OPA/Rego` や `Conftest`
- `pre-commit` で静的チェック
- CI で plan 対象の resource 名を検証

Rego と相性が良く、「env は `dev|stg|prd` のみ」「S3 bucket は 63 文字以下」のような制約を policy 化しやすい。

## 運用で効くアイデア

- 略語辞書を中央管理する
- resource type ごとに命名プロファイルを持つ
- 例外は `exceptions.yaml` に期限付きで記録する
- 名前そのものに意味を詰め込みすぎず、足りない情報は tag / label に逃がす

## 進め方

- まず `命名要素の分解` を決める
- 次に `クラウド横断の共通ルール` と `クラウド固有制約` を分離する
- 最後に `生成 module` と `検証 policy` をセットで入れる

---

## 命名規則（Casing スタイル一覧）

## 区切り文字なし
### `flatcase`
### `camelCase`
### `PascalCase`

## アンダースコア`_`
### `snake_case`
### `SCREAMING_SNAKE_CASE`

## ハイフン`-`
### `kebab-case`
### `Train-Case`

## ドット`.`
### `dot.case`

Markdown ファイルの一般的な命名規則

1. 小文字とハイフン（Web および Git リポジトリに推奨）

getting-started.md

project-overview.md

理由：ハイフンを用いると、可読性と URL との互換性が向上する。



2. スネークケース（一部のコードベースで一般的）

getting_started.md

project_overview.md

理由：読みやすく、アンダースコアを用いるプログラミング環境との相性が良い。



3. PascalCase または CamelCase（一般的ではないが、一部のプロジェクトで使用される）

GettingStarted.md

ProjectOverview.md

理由：比較的読みやすいが、Markdown ファイルではあまり用いられない。




特殊な命名パターン

ベストプラクティス

可読性を高めるため、小文字とハイフンを使用する（file-name.md）。

ファイルの内容が分かるよう、説明的な名前にする（doc1.md ではなく setup-guide.md）。

プロジェクトの文書には標準的な名前を使用する（README.md、CHANGELOG.md）。

スペースは避ける（代わりにハイフンまたはアンダースコアを使用する）。


.md ファイルについて、具体的なユースケースはあるだろうか。
