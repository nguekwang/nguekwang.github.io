---
title: 開発関連の雑多なメモ
---

独立したファイルを設けるほどではない雑多なメモ。ワークフローの規約、応用情報技術者試験の用語、セキュリティ・ソフトウェア工学関連の諸用語を収める。

## タスク管理を md ファイルに統一している理由

カスタマイズが無限にできるから。Notion も Google Tasks も GitHub Issues も、集約型の SaaS アプリケーションであるため仕様に縛られ、カスタマイズできない。

「バグが発生したり、メンテナンスが大変」という懸念が以前あったが、個人最適化による不労所得を目指す者としてそれを理由に妥協するのは情けないので却下する。

## ドキュメントを「読む」な！

「ドキュメントを読めるようになるべき」は本当か？

ドキュメントは、あなたが思うほどしっかりしていない。そもそもプログラミング自体が「永遠の未完成」である。

「検索型」読みと「探索的」読み

## 機能 :: Issue :: ブランチ :: プルリクエスト

[デプロイスクリプトとテンプレート](https://docs.inedo.com/docs/buildmaster-deployment-scripts)

[構成管理ツール — 構成管理の自動化とは？構成管理ツール導入のメリットと注意点を解説！](https://www.ntt.com/business/services/xmanaged/lp/column/Kompira_Configuration-Management-Automation.html)

**Issue**

1. ラベル

**ブランチ**

1. main ブランチにチェックアウトする
2. main ブランチを更新する
3. 新しいブランチを作成する
4. コミットを追加する
5. リモートにプッシュする

**PR**

1. PR を発行する
2. 以下の情報を追加する
   a. レビュアー
   b. ラベル
   c. CI/CD

## デバッグ

- ペイロード(フロント)
- レスポンス(バック)
1. 絵を描く。
2. 技術検証->実現できる！
3. データのモデリング(E-R図)。

[ルール] 分からない->調べる->調べてもよく分からない事があれば、

[意義] いろんな技術を学ぶこと。大規模新機能の開発をできるようにするための小規模機能追加、バグ改修。

## アジャイル関連

### アジャイルモデリング

どうやって効率的にモデリングを行うかという原則や価値、プラクティスを集めたもの。

### インセンティブデッキ

10の質問で視界共有

### プランニングポーカー

工数をお互いに考え、全員の答えが一緒になるまで行う。

### ユーザーストーリーマッピング

利用者の時間軸・優先順位の軸で配置して視覚化する

## 稼働率

直列・並列の英語表記

- 直列 -> Series
- 並列 -> Parallel

例: 直列回路 -> Series circuit / 並列回路 -> Parallel circuit

**稼働率の求め方**

稼働率 (Availability, A) は、システムが正常に稼働している割合を示す指標で、以下の式で求められる。

```
A = 稼働時間 (Uptime) / (稼働時間 (Uptime) + 故障時間 (Downtime))
```

**直列システムの稼働率**

直列構成では、すべての部品が正常でないとシステム全体が動作しない。全体の稼働率は、各コンポーネントの稼働率の積で求める。

```
A_series = A1 × A2 × A3 × ... × An
```

（例）3つの機器の稼働率が 0.99, 0.98, 0.97 の場合、`A_series = 0.99 × 0.98 × 0.97 = 0.941`

**並列システムの稼働率**

並列構成では、どれか1つでも動作していればシステムは稼働できる。全体の稼働率は、「故障率 (1 - A)」の積を使って求める。

```
A_parallel = 1 - (1 - A1) × (1 - A2) × (1 - A3) × ... × (1 - An)
```

（例）2つの機器の稼働率が 0.95, 0.90 の場合、`A_parallel = 1 - (1 - 0.95) × (1 - 0.90) = 1 - 0.005 = 0.995` -> 並列では全体の稼働率が向上しやすい。

直列と並列の組み合わせによっても稼働率が変わるので、実際のシステムに応じて適切な構成を選ぶことが重要。

## 研究開発の各段階

- 研究: 魔の川
- 開発: 死の谷
- 事業化: ダーウィンの海
- 産業化

## ベイズ統計

ベイズの定理を理論の基礎として、過去に起きた事象の確率を利用して未知のパラメータに対する確率分布を推定しようとする統計学の理論。観測データを得ることで事前知識を更新して、より正確な事後分布の推定を行う。

## 認証・パスワード攻撃の種類

- **辞書攻撃**: 一般的な単語や人名からパスワードのリストを作成し、ログインを試行する
- **レインボーテーブル攻撃**: 想定しうるパスワードとそのハッシュ値との対のリストを用いて、入手したハッシュ値からパスワードを効率的に解析する
- **パスワードリスト攻撃**: 別サイトから流出した利用者IDとパスワードのリストを用いて他のWebサイトに対してログインする
- **ショルダーハッキング**: ピクチャパスワードは、任意の画像と画像上で行われる特定のジェスチャや操作合わせて認証を行う方式

## ISO/IEC 9126 — ソフトウェア品質特性

ISO/IEC 9126 は、ソフトウェア品質の評価に関する国際規格である。6つの主要な特性を通じてソフトウェア製品の品質を測定するための枠組みを提供しており、各特性はさらに副特性に分けられる。

1. **機能性** — 必要な機能や特徴を提供するソフトウェアの能力。
   - 合目的性、正確性、相互運用性、標準適合性、セキュリティ
2. **信頼性** — 所定の条件下で、規定された性能水準を維持するソフトウェアの能力。
   - 成熟性、障害許容性、回復性
3. **使用性** — ソフトウェアの使いやすさ。
   - 理解性、習得性、運用性、魅力性
4. **効率性** — 消費する資源の量に対するソフトウェアの性能。
   - 時間効率性、資源効率性
5. **保守性** — 初回リリース後にソフトウェアを修正する際の容易さ。
   - 解析性、変更性、安定性、試験性
6. **移植性** — ある環境から別の環境へソフトウェアを移す能力。
   - 環境適応性、設置性、共存性、置換性

## SAML 認証

SAML（Security Assertion Markup Language）認証は、特にシングルサインオン（SSO）システムで広く使われる、ユーザーの認証情報を安全に交換するための標準プロトコル。

**基本構成要素**

- アイデンティティプロバイダ（IdP）: ユーザーの認証を担当するサーバー。ユーザーの資格情報を確認し、認証結果をサービスプロバイダ（SP）に送信する。
- サービスプロバイダ（SP）: ユーザーがアクセスしようとするアプリケーションやサービス。IdPから送られた認証情報を元に、ユーザーのアクセスを許可する。
- アサーション（Assertion）: IdPがSPに送る、ユーザー認証に関する情報を含むXMLメッセージ。

**認証フロー**

1. ユーザーがSPにアクセスし、未認証ならIdPにリダイレクトされる
2. IdPがユーザーに認証情報を要求し、認証する
3. 認証成功後、IdPはSAMLアサーションを生成しユーザー経由でSPに送信する
4. SPがアサーションを検証し、正当であればアクセス権を与える

**SAML vs. OAuth vs. OpenID Connect**

- SAMLは主にエンタープライズシステムやWebアプリケーションで使われ、XMLベースであるため設定がやや複雑
- OAuthはモバイルやAPIアクセス向けの認証・認可に特化
- OpenID ConnectはOAuth 2.0を拡張し、ユーザー認証情報も取得できるため、特にウェブサービスやモバイルアプリでよく使用される

## ナッシュ均衡

ナッシュ均衡とは、ゲーム理論における概念で、各プレイヤーが自分の戦略を最適化している状態を指す。具体的には、他のプレイヤーの戦略が固定されているときに、自分の戦略を変更しても利益が得られない状態。つまり、全てのプレイヤーが自分の最適な選択をしており、誰も一方的に戦略を変更して自分にとって有利になることはないという状態。

応用情報の問題の解き方(小手先テクニック/考え方):

1. 各主体の利益に注目する
2. 注目した主体のそれぞれの戦略について、相手が取った戦略によって相手を奪い合うシェアがどれだけ変わるのか確かめる

## 応用情報のための細かい労務周りの事項

- 労働者派遣法では、派遣労働者が同一の組織単位で働ける期間を最大で3年と定めている。
- 派遣労働者を特定・指名してはいけない
- 派遣先は、派遣労働者から申し出を受けた場合、派遣元と連携して苦情の対応に当たる必要がある

## 応用情報のための略字

- CRM
- SFA(Sales Force Automation)
- ERP(Enterprise Resource Planning)
- SCM（Software Configuration Management）: ソフトウェアの開発過程で、ソースコードやドキュメント、設定ファイルなどの変更を管理・制御する手法やツール。主に、バージョン管理、変更追跡、ビルド管理、リリース管理などを含む。
- SIEM (Security Information and Event Management)
- CMDB (構成管理DB)

## DNS / DNSSEC

DNSSEC（Domain Name System Security Extensions）は、暗号署名を用いて DNS データの完全性を保護し、DNS スプーフィングやキャッシュポイズニングなどの攻撃を防ぐ。ルート DNS サーバから個々のドメインに至るまでの信頼の連鎖を確立する。主要なレコードには RRSIG（署名）、DNSKEY（公開鍵）、DS（親ゾーンと子ゾーンを結び付ける）がある。

- 長所: DNS スプーフィングを防ぐ、インターネットのセキュリティを強化する、安全なアプリケーションを支える（例：電子メールのセキュリティのための DANE）
- 短所: 実装が複雑、DNS 応答のサイズが増大する、普遍的には採用されていない

## Fibre Channel

コンピュータと周辺機器を高速かつロスレスで接続するデータ転送規格。

## SBOM (Software Bill of Materials)

ソフトウェアに含まれるコンポーネントやライブラリの一覧（部品表）を示す文書。

- 目的: ソフトウェアの透明性を確保し、セキュリティリスクを管理する
- 内容: 使用されているオープンソースやサードパーティ製のライブラリ情報
- メリット: 脆弱性の特定（影響を受けるコンポーネントの把握）、ライセンス管理（違反リスクの回避）、サプライチェーンセキュリティの向上

米国政府のサイバーセキュリティ強化施策の一環として注目されており、NISTやISOの標準化も進んでいる。

## 耐タンパ性

- ESD、チップ検査
- 物理的な解析に対して内部回路が破壊されるようにすると耐タンパ性を高める
- 内部のメモリを物理アドレスに合わせて整然と配置すると容易に把握できるので Tamper Resistance が下がる

**コンパイルの流れ**: ソースコード -> 字句解析 -> 構文解析 -> 意味解析 -> 最適化 -> 目的プログラム

**関連用語**

- Exploit Code: ソフトウェアの脆弱性を悪用するコード
- Signature Code: マルウェアを特定するための特徴的なコード。マルウェア対策ソフトによるマルウェアの検知にも用いられる
- MAC(Message Authentication Code): メッセージとシークレットデータから計算されるハッシュコード。メッセージの改竄検知に用いられる
- OTP(One-time Password Login Authentication Code)

## RDBMS：チェックポイント

RDBMS におけるチェックポイントとは、データベースの状態をディスクに保存する処理であり、変更されたデータ（ダーティページ）をメモリからフラッシュする。安定した回復点を記録することで回復時間を短縮し、クラッシュ後に REDO/UNDO ログを必要とする範囲を最小限に抑える。

- 即時制約 Immediate constraint
- 遅延制約 Deferred constraint

## コードコメントの規約

1. コンベンションを決めて、遵守する
   ```sh
   TODO:
   FIXME:
   XXX: 大きな問題がある
   ```
2. やりそうな失敗を改めて周知しておく。
   ```sh
   MAX_CPACITY_MB = 100; # サーバーサイドの上限値
   ```
3. 自分が書いたコードの注意点・不十分な点を書いておく
   ```sh
   # ここは無理やりなので修正
   # 高速なアルゴリズムに変更が必要
   # エラー処理がざっくりすぎる。分割が必要
   ```
4. そのソースコードにした理由が不明確な時記述
   ```sh
   # 回りくどいが、OOのため、あえてこうしている
   # 時間の問題で修正していない
   ```

## 問題解決の一般フロー（自分用メモ）

1. 問題を把握する
2. 前提条件を軽く抑える
3. 最終的に欲しい変数(出力)を把握する
4. インプットとして与えられる値がどのように処理されて出力になっていくのか把握する
5. 必要に応じてフロー図を描く
6. コードに落とす

観点: 内部構造/ロジック、入力、出力。

AIによって明確になった「手作業」の本質的な存在意義: 脳死で「全てAI」は逆に非効率だったりする。「PCのショートカットキーなど、そもそもAIを使うための地盤となるスキル」は結局必要。AIでプログラミングを学習して痛感したのは、AIが書いたコードを自分で理解したり微調整したりする必要があり、それには詳細も含めたプログラミングコードの深い知識や、無駄なく手を動かせるスキルが要る、ということ。

## 機能仕様：会議名をケバブケースのブランチトピックに正規化する

**目的**: `mtg` ウィザードにおいて、会議名から生成されるブランチトピックをケバブケースに正規化し、ブランチ名として安全な名前をユーザーが手動で整形しなくて済むようにする。

**範囲**

- トピックのスラッグ化の際に空白をハイフンに置換する
- 小文字化し、連続する区切り文字を1つにまとめる
- 先頭・末尾のハイフンを除去する
- 確定前に、生成されるブランチ/トピックのプレビューを表示する
- `scripts/utils/start-meeting-branch.sh` のケバブケース要件と挙動を一致させる

**受け入れ基準**

- `many questions` と入力すると、トピック `many-questions` が得られる
- 生成されるブランチ名が `yyyy-mm-dd-hh-mm-discuss_topic` の形式として引き続き有効である
- 作成前に、プレビューによって最終的なブランチ/トピックが明示される

## kanata（キーボードリマッパー）インストールガイド

**Arch Linux（AUR）**

```sh
# Using yay (or paru)
yay -S kanata
# Or manually
git clone https://aur.archlinux.org/kanata.git
cd kanata
makepkg -si
```

注: ビルドに失敗する場合は、先に `rustup update stable` を実行する。

**Gentoo（ソースからコンパイル）**

```sh
emerge -av dev-lang/rust
git clone https://github.com/jtroo/kanata
cd kanata
cargo build --release
sudo cp target/release/kanata /usr/local/bin/
```

**Void Linux（ソースからコンパイル）**

```sh
sudo xbps-install -S rust cargo
git clone https://github.com/jtroo/kanata
cd kanata
cargo build --release
sudo cp target/release/kanata /usr/local/bin/
```

**ビルド済みバイナリ（全ディストリビューション共通）**

```sh
wget https://github.com/jtroo/kanata/releases/latest/download/kanata-linux-x64.tar.gz
tar -xzf kanata-linux-x64.tar.gz
sudo mv kanata /usr/local/bin/
sudo chmod +x /usr/local/bin/kanata
```

**インストール後の設定**

```sh
# Create uinput group and add your user
sudo groupadd uinput
sudo usermod -aG input,uinput $USER
# Create udev rule
sudo tee /etc/udev/rules.d/99-kanata.rules <<EOF
KERNEL=="uinput", MODE="0660", GROUP="uinput", OPTIONS+="static_node=uinput"
EOF
sudo udevadm control --reload-rules && sudo udevadm trigger
# Log out and back in for groups to take effect
```

`~/.config/kanata/config.kbd` に設定ファイルを作成し、`sudo kanata --cfg ~/.config/kanata/config.kbd` でテストする。必要に応じて systemd サービスとして実行する。

```ini
# /etc/systemd/system/kanata.service
[Unit]
Description=Kanata keyboard remapper
Documentation=https://github.com/jtroo/kanata

[Service]
Type=simple
ExecStart=/usr/local/bin/kanata --cfg /home/$USER/.config/kanata/config.kbd

[Install]
WantedBy=default.target
```

```sh
sudo systemctl enable --now kanata
```

簡単な設定例（Caps Lock -> Escape に割り当てる）：

```
(defsrc
  caps a s d f
)
(deflayer base
  esc a s d f
)
```

## git lfs / pacman mirrorlist に関するメモ

`git pull` だけではLFSファイルの実体は取得されない。クライアントごとに `git lfs install` を実行する必要がある（`.git` フォルダの中にLFS関連の処理が追加されるため）。`git lfs pull` が別途必要。

Archのパッケージ(repo)は分散されている。そのパッケージをサーブしているサーバのURLリストが `mirrorlist`。`/etc/pacman.d/` 以下にある。

- `reflector`: Arch Linuxで使えるミラーリスト更新ツール
- `pacman-mirrors`: Manjaroでのみ使える同等のツール

| ファイル・ディレクトリ名 | 説明 |
| --- | --- |
| `mirrorlist.pacnew` | `pacman-mirrors` や `pacman` のアップグレード時に、新しい `mirrorlist` を上書きしないよう自動生成される「新しいバージョン」。手動で比較・統合が必要（`diff` などを使って）。 |
| `gnupg/` ディレクトリ | `pacman-key --init` や `pacman-key --populate` によって自動生成される GPG キーリング（公開鍵のデータベース）。通常ユーザーが直接編集することはない。 |

## リポジトリ・記事の保守に関するアイデア（未実装の提案）

**Markdown のリンティング・校正**

- `markdownlint` を導入し、一貫した Markdown スタイルを強制する（設定は `.markdownlint.json`）。
- `textlint` を導入し、よくある文法上の誤りを検出するとともに文体ルールを強制する（日本語・英語のルールセット）。
- 利点: スタイルガイドの遵守を自動化し、一貫性を高め、AI エージェントが単一のコマンドで書式の問題を修正できるようになる。

**ファイル命名規則**

- 記事ファイルに `YYYY-MM-DD-kebab-case-title.md` を採用し、既存のファイルもこれに合わせて改名したうえで、規則を一元的に文書化する。
- 利点: 曖昧さを減らし、スクリプト化・自動化を簡素化し、ナビゲーションを容易にする。

**YAML フロントマター**

- 標準のメタデータフィールド群（`title`、`date`、`category`、`tags`、`author`）を定義し、既存のすべての Markdown ファイルに追加する。
- 利点: 構造化されたインデックス作成が可能になり、AI エージェントがサイト全体にわたって対象を絞った更新を行えるようになるほか、静的サイトジェネレーターの慣習（Jekyll、Hugo）とも整合する。

## ESM / CommonJS モジュールシステム（JS）

分類軸：

| 分類軸 | 内容 |
| --- | --- |
| **1. モジュール形式** | CommonJS（Node.js） vs ES Modules（ブラウザ・モダンJS） |
| **2. exportの種類** | Named Export（名前付き） vs Default Export（デフォルト） |
| **3. importの方法** | 静的import vs 動的import（`import()`） |
| **4. 実行環境** | ブラウザ vs Node.js |

### 1 モジュール形式

**CommonJS（Node.js専用、HTML/CSSでは不可）**

```js
// utils.js
const hello = () => console.log("Hello");
module.exports = { hello };
// main.js
const { hello } = require('./utils');
hello();
```

主にNode.jsの `require()` / `module.exports` で使用。フロントエンドでは非推奨（`<script>`では使えない）。

**ES Modules（ECMAScript Modules、HTMLでも使える）**

```js
// utils.js
export function greet(name) {
  console.log(`Hello, ${name}`);
}
// main.js
import { greet } from './utils.js';
greet('YuNai');
```

ブラウザでも `type="module"` を使えば使用可能。ファイル拡張子 `.js` を忘れないこと。

### 2 エクスポート

**Named Export**

```js
// math.js
export const add = (a, b) => a + b;
export const sub = (a, b) => a - b;
// main.js
import { add, sub } from './math.js';
```

複数の関数・定数を個別にエクスポート可能。`import { 名前 }` で受け取る。

**Default Export**

```js
// hello.js
export default function hello() {
  console.log("Hello");
}
// main.js
import hello from './hello.js';
hello();
```

ファイルごとに1つだけ設定可能。`import 名前` で受け取る（`{}`なし）。

### 3 インポート

**静的 import（トップレベル）**

```js
import { something } from './file.js';
```

実行時に事前ロードされる。モジュールの構造が明確。

**動的 `import()`（関数内・必要時）**

```js
async function loadUtil() {
  const { default: hello } = await import('./hello.js');
  hello();
}
```

実行時に必要なときだけ読み込む（コード分割に便利）。条件付きやユーザーアクション後に有効。

### 4 実行環境

ブラウザでESMを使う：

```html
<script type="module" src="main.js"></script>
```

`type="module"` を忘れると動かない。相対パスと拡張子 `.js` 必須。

CSSは `@import` の形で可能：

```css
/* main.css */
@import url('reset.css');
body {
  font-family: sans-serif;
}
```

JSからCSSを動的に読み込む場合：

```js
const link = document.createElement("link");
link.rel = "stylesheet";
link.href = "styles.css";
document.head.appendChild(link);
```

## Promise と async/await の比較

| カテゴリ | 内容 | コード例 |
| --- | --- | --- |
| 1. Promiseの生成 | `new Promise((resolve, reject) => {...})` | |
| 2. 成功時の処理 | `.then(...)` | |
| 3. 失敗時の処理 | `.catch(...)` | |
| 4. 最終的な処理 | `.finally(...)` | |
| 5. 並列処理（複数Promiseの操作） | `Promise.all`, `Promise.race`, `Promise.allSettled`, `Promise.any` | |
| 6. async/awaitと併用 | `async function` の中で `await` 付きで呼ぶ | |

`new Promise(executor)` の `executor` は、`resolve`/`reject` という2つのコールバック関数を受け取る関数。

- `resolve(<any>)`: Promise内部の状態を`fulfilled`にし、`.then()`に引数を渡す
- `reject(<any>)`（`Error`オブジェクトが好ましい）: Promise内部の状態を`rejected`にし、`.catch()`に引数を渡す

比較例：

```js
function fetchUser() {
  return new Promise((resolve) => {
    setTimeout(() => resolve("User A"), 1000);
  });
}
function fetchPosts(user) {
  return new Promise((resolve) => {
    setTimeout(() => resolve([`Post 1 by ${user}`, `Post 2 by ${user}`]), 1000);
  });
}
function fetchComments(posts) {
  return new Promise((resolve) => {
    setTimeout(() => resolve(posts.map(post => `Comment on ${post}`)), 1000);
  });
}
```

Promiseチェーン：

```js
fetchUser()
  .then(user => {
    console.log("User:", user);
    return fetchPosts(user);
  })
  .then(posts => {
    console.log("Posts:", posts);
    return fetchComments(posts);
  })
  .then(comments => {
    console.log("Comments:", comments);
  })
  .catch(error => {
    console.error("Error:", error);
  });
```

async/await版：

```js
async function run() {
  try {
    const user = await fetchUser();
    console.log("User:", user);
    const posts = await fetchPosts(user);
    console.log("Posts:", posts);
    const comments = await fetchComments(posts);
    console.log("Comments:", comments);
  } catch (error) {
    console.error("Error:", error);
  }
}
run();
```

## Django チュートリアルの抜粋 — モデル、管理画面、テンプレートを用いたビュー

**モデルを定義する**（`models.py`）：

```python
from django.db import models
# Create your models here.
class Database(models.Model):
    slug = models.SlugField()
    # ...fields...
```

**マイグレーションを適用する：**

```sh
python3 manage.py makemigrations
python3 manage.py migrate
```

**管理画面に登録する**（`admin.py`）：

```python
from django.contrib import admin
from .models import Database
admin.site.register(Database)
```

**関連モデルとフォーム**（`models.py` / `forms.py`）：

```python
class Comment(models.Model):
    item = models.ForeignKey(Database, related_name="data", on_delete=models.CASCADE)
```

```python
from django import forms
from .models import Comment
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["item_1", "item_2", "item_3"]
```

**1. テンプレート上で DB の内容を反復表示する**（`views.py` / `base.html`）：

```python
from .models import Database
def view(request):
    data = Database.objects.all()
    return render(request, "path/to/page", {"data": data})
```

```html
{% for datum in data %}
  {{ datum }}
{% endfor %}
```

**2. レコードごとの詳細ページ**（`urls.py` / `views.py` / `detail.html`）：

```python
from <your_app>.views import view
urlpatterns = [
    path('admin/', admin.site.urls),
    path('<slug:slug>/', view, name='detail'),
]
```

```python
def view(request, slug):
    datum = Database.objects.get(slug=slug)
    return render(request, "detail.html", {"datum": datum})
```

```html
{% extends "base.html" %} {% block content %}
{{ datum.item_1 }} {{ datum.item_2 }} {{ datum.item_3 }}
{% endblock %}
```

詳細ページへのリンク：

```html
<a href="{% url 'detail' datum.slug %}">Read more</a>
```

## CSS `box-sizing`

1. **`content-box`**（初期値）— `width`/`height` はコンテンツ部分だけを対象にする（padding/borderは外に足される）
2. **`border-box`** — `width`/`height` に padding と border を含めて計算する
3. **`inherit`** — 親要素の `box-sizing` を継承する

## 実装したいサイト案

- 検索アルゴリズムの可視化・学習サイト
  - TF-IDF
  - BM25
- PMBOK 学習サイト
- IPA（情報処理推進機構）学習サイト — 要
- ピンイン学習サイト

### 開発工程

要件定義 -> 設計 -> 実装

### コンセプト

- 他の人が学習できる
- 直感的に理解できる
