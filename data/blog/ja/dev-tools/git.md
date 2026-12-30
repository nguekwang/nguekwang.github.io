---
title: Git - 愚かなコンテンツトラッカー -
---

説明
     Git は高速でスケーラブルな分散型リビジョン管理システムであり、高水準の操作と内部への完全なアクセスの両方を提供する、
     非常に豊富なコマンドセットを備えている。

     まずは gittutorial(7) を参照し、次に有用な最小限のコマンドセットについて giteveryday(7) を参照されたい。より詳細な入門としては
     The Git User’s Manual[1] がある。

     基本的な概念を習得した後に、このページに戻って Git が提供するコマンドを学ぶことができる。個々の Git コマンドについては
     「git help command」で詳しく知ることができる。gitcli(7) マニュアルページでは、コマンドラインのコマンド構文の概要を説明している。

     最新の Git ドキュメントを整形しハイパーリンクを付けたものは、https://git.github.io/htmldocs/git.html または
     https://git-scm.com/docs で閲覧できる。


# `.git` ディレクトリ
- 通常のリポジトリ
    - name/.git/
- ベアリポジトリ
    - name.git/

`.git` ディレクトリの中身の一覧と解説は [git-dot-git.md](../git/) を参照。


ステージされていない変更（変更済みだが add されていないファイル）：
```sh
git restore <file>
git restore .
```
ステージ済みの変更（git add で追加したファイル）：
```sh
git restore --staged <file>  # Unstage specific file
git restore --staged .       # Unstage all files
```
コミット済みの変更（すでにコミットしたもの）：
```shell
git reset --soft HEAD~1      # Undo last commit, keep changes staged
git reset --mixed HEAD~1     # Undo last commit, keep changes unstaged 
  (default)
git reset --hard HEAD~1      # Undo last commit, discard all changes
```
特定のコミットにリセットする：
```plain text
git reset --hard <commit-hash>   # Reset to specific commit, discard 
  everything after
git reset --mixed <commit-hash>  # Reset to specific commit, keep changes 
  unstaged
```
ローカルの変更をすべて破棄する（ステージ済み・未ステージの両方）：
```shell
git reset --hard HEAD        # Reset to last commit
```
すでにプッシュしており、取り消したい場合：
```shell
git revert <commit-hash>     # Create new commit that undoes changes (safe 
  for shared branches)
```
## コミットのCRUD
### CREATE
### 変更の履歴を追加
```shell
git commit
```
### 削除の履歴(`git revert`)
### READ:
### LIST:
```shell
git log
```
### 個別:
```shell
git show <commit-id>
```
### UPDATE:
### DELETE: (レコードの削除/非推奨)
## CUI への愛
# CUI の重要性
字情報だけのやりとりになるので、遠隔地から操作しやすい、操作を自動化しやすいといった特徴があります。
文字情報のため、情報をインプットする方向が1次元に制限される。

多くの人がファイルが最小単位と勘違いしているが、Gitでは行が最小単位である。
#### マージの方法
**二股があって、両方で別々の箇所を変更した場合**
* 3-ways merge
1. Rebase
1. ブランチに**本流の変更を取り込む**
2. ブランチの変更を本流に取り込む

**二股があって、片方(大抵は派生した側)のみを変更した場合**
1. FF(Fast-forward)

```shell
export GIT_EDITOR=nvim
export GIT_PAGER=less
```
`git config`
`--global`

ここで変更された設定は、全てのレポジトリに反映される。

# ブランチを切り替える
```shell
git checkout my-branch
```

# フロー
## 確認
```shell
git branch # Local
git branch -r # Tracking
git branch -a # Lobal, Tracking
```

```shell
git branch 
```
## パラメーター

## オプション
git -f ...
git ...
### 2

```shell
git log
```

```shell
commit [HASh] (HEAD -> branch, orifin/branch)
```


# Gitのユーザーストーリー
## 変更のCRUD

### CREATE: 変更を加える
```sh
nvim XXX
```

### READ: 変更を確認する
```sh
git diff
```
で変更がdiff形式で見れるようになる

### UPDATE: 変更を編集する
```sh
nvim XXX
```

### DELETE: 変更を取り消す
ステージされていない変更（変更済みだが add されていないファイル）：
```sh
git restore <file>
git restore .
```
ステージ済みの変更（git add で追加したファイル）：
```sh
git restore --staged <file>  # Unstage specific file
git restore --staged .       # Unstage all files
```

コミット済みの変更（すでにコミットしたもの）：
```sh
git reset --soft HEAD~1      # Undo last commit, keep changes staged
git reset --mixed HEAD~1     # Undo last commit, keep changes unstaged 
  (default)
git reset --hard HEAD~1      # Undo last commit, discard all changes
```
特定のコミットにリセットする：
```
git reset --hard <commit-hash>   # Reset to specific commit, discard 
  everything after
git reset --mixed <commit-hash>  # Reset to specific commit, keep changes 
  unstaged
```

ローカルの変更をすべて破棄する（ステージ済み・未ステージの両方）：
```sh
git reset --hard HEAD        # Reset to last commit
```
すでにプッシュしており、取り消したい場合：
```sh
git revert <commit-hash>     # Create new commit that undoes changes (safe 
  for shared branches)
```

## コミットのCRUD
### CREATE
#### 変更の履歴を追加
```sh
git commit
```
#### 削除の履歴(`git revert`)
### READ: 
#### LIST: 
```sh
git log
```
#### 個別: 
```sh
git show <commit-id>
```

## 構成

- [git-config.md](../git-config/): `.gitconfig` の書式、場所、主要セクション、値の型、CLI クイックリファレンス
- [git-dot-git.md](../git/): `.git` ディレクトリを読み解く記事と中身の一覧
- [git-man.md](../git-man/): git(1) man page(SYNOPSIS, OPTIONS, GIT COMMANDS, GUIDES, 識別子・用語)
- [git-man-environment.md](../git-man/): git(1) man page の ENVIRONMENT VARIABLES 以降(DISCUSSION, SECURITY, FURTHER DOCUMENTATION, SEE ALSO)

## 補足メモ（Notion からのエクスポート）

### セットアップとワークフローの参照概要
1. 設定: `git config` / `git clone` / `git remote`
2. ブランチ操作: 確認 `git branch` / 分離 `git checkout` / 合流 `git merge`
3. 開発: 確認 (`git status` / `git log` / `git diff`) -> 追加 (`git add` / `git commit`) -> 削除/復元 (`git reset` / `git revert`)
4. リモートとの通信: `git push` / `git fetch` / `git pull`
5. ファイル管理: `git rm` / `git clean` / `git mv`
6. レポジトリの最適化/検査: `git gc`

ブランチとは。分ける(ブランチを切る) -> 開発を進める -> 戻す(マージする)。

マージの方法:
- 二股があって両方で別々の箇所を変更した場合: 3-ways merge / Rebase (1. ブランチに本流の変更を取り込む 2. ブランチの変更を本流に取り込む)
- 二股があって片方(大抵は派生した側)のみを変更した場合: FF (Fast-forward)

### 自分のアカウントのリポジトリ

```bash
git ls-files
git ls-files path/to/directory
```

[Git - ドキュメント](https://git-scm.com/doc) — リファレンス：セットアップと設定 / プロジェクトの取得と作成 / 基本 / ブランチとマージ / 検査

ブランチ/枝分かれ(レポジトリに含まれる)の一覧。アクティブブランチには先頭にアスタリスク(*)が表示される。

```bash
git branch      # ローカルリポジトリ内のブランチの一覧
git branch -a   # リモートリポジトリのブランチも含めた一覧 (-a は all)
```

インターネットを使う通信(`pull`/`push`)は `remote-repo` と `local-repo` の間でレポジトリ単位に行う。Gitの強みは、オフラインでも編集・更新できること。よって「1つのレポジトリ:1つのプロジェクト」としてレポジトリを作成すると良い。原則、`local-repo` でプログラミングをする — Gitは他のBashと同じでlocalで動作するコマンドだということを忘れてはいけない。

`local-repo` を作る: パソコンのどこかのディレクトリに複製される。ローカルディレクトリにあるフォルダをrepoにする、もしくは remote-repo から `clone` する:

```bash
git clone https://url.to.your.repository
```

clone = リモート(オンラインのデータ)のレポジトリをコピーしてデスクトップ(オフライン)のデータにすること。

edit / branch: src-codeを枝分かれさせるもの。本流(トランク/main)に合流させることができる。本流以外のブランチ同士をマージさせるのは無理。用途: メンテナンスと次期開発を分ける、ある機能の追加or バグ修正を他の開発に影響を与えずに行う。

なぜ `add` と `commit` を分けるのか: `commit` という単位自体が大事であるため(コメントもつく)。意味がある変更のひとまとまりを `commit` にする。

```bash
git add .          # 現在の作業ディレクトリ配下の全ファイルをIndex
git commit -m "commit_massage"
git log
git restore
```

`merge`(`merge-commit`) のバリエーション: merge(本流とブランチ どちらも変更あり) / fast-forward merge(本流変更なし) / ある branch の複数の commit 同士の merge。`revert` で新しいブランチを作成できる。

ローカルファイルも Git CUI から扱える:

```bash
# in usual cmd
git [command] C:/Users/yunai/Documents/GitHub/...
# in CUI Git
[command]
```

```bash
git remote -v
git add .
git commit -m "コミットメッセージ"
git push <リモート名> <ブランチ名>
git push origin master
```

ファイルへのアクセス（CUI Git）：`clone リポジトリのURL` -> `cd リポジトリ名` -> `code .` (VS Code で開く)。

GithubDesktop / git config / マージコンフリクトの解決方法は個別のNotionページとして参照されていたが、本ファイルの既存セクションでおおむね扱われている内容と重複。

## `.git` ディレクトリ

COMMIT_EDITMSG
config
description
FETCH_HEAD
HEAD
hooks
index
info
logs
modules
objects
ORIG_HEAD
packed-refs
refs
shallow

## CLIのGitは様々な勘違いを引き起こす
筆者はCLIのGitを本格的に使い始めて実質4カ月ほど経つ。主要20コマンド程位ならフラッグ(`-r`とや`-all`など)も含めて十分使えるようになり、「Gitのことが分かってきた」と勘違いしていた。

## 【結論】`.git`で遊ぼう
しかし実務等で使用していると、ところどころ自分が思ってない挙動をすることがあった。しかし、それらのバグを一つずつ丁寧に検証していくと、全て「`.git`ディレクトリへの理解が足りない」ことに帰着することが分かった。
以降では、筆者が「もっと早く知っておけばよかった（正しく理解していないといつか痛い目に遭う）」事項を幾つか紹介する。

![筆者の GitHub のコミット数のグラフ](../../../blog-images/git-dot-git/contributions.png)
*筆者の[GitHubアカウント](https://github.com/yunaimatsu)。留年回避に必死だったテスト期間は如実にコミット数が少ないのが分かる*

## 前提知識
基本的なLinux操作(本記事では`ls`(`l`), `tree`, `cd`を使います)、中級レベルのGitHub/Gitに関する知識。

## 1 `.git`ディレクトリを見る
そもそも、`.git`ディレクトリを見たことがあるだろうか。
```
$ ls -a
```
というコマンドで見つけることができる。`-a`というフラッグ（オプション）はallの略だ。本来`ls`コマンドでは表示されない`.`から始まるファイルも表示するためには`-a`フラッグをつける必要がある。

## 2 `.git`の中身を見る
```
$ cd .git && ls -a
```
というコマンドで`.git`ディレクトリの中へ入り、一覧を表示させる。
```
./
../
COMMIT_EDITMSG
FETCH_HEAD
HEAD
ORIG_HEAD
branches/
config
description
hooks/
index
info/
logs/
objects/
refs/
```
## 3 更に、それぞれの中身を見てみる
```
$ tree -L 2
```
このコマンドで、
```
COMMIT_EDITMSG
├── FETCH_HEAD
├── HEAD
├── ORIG_HEAD
├── branches
├── config
├── description
├── hooks
│   ├── applypatch-msg.sample
│   ├── commit-msg.sample
│   ├── fsmonitor-watchman.sample
│   ├── post-update.sample
│   ├── pre-applypatch.sample
│   ├── pre-commit.sample
│   ├── pre-merge-commit.sample
│   ├── pre-push.sample
│   ├── pre-rebase.sample
│   ├── pre-receive.sample
│   ├── prepare-commit-msg.sample
│   ├── push-to-checkout.sample
│   └── update.sample
├── index
├── info
│   └── exclude
├── logs
│   ├── HEAD
│   └── refs
├── objects
│   ├── 01
│   ├── 03
│   ├── 05
│   ├── 06

...

│   ├── f9
│   ├── fa
│   ├── fc
│   ├── fd
│   ├── fe
│   ├── info
│   └── pack
└── refs
    ├── heads
    ├── remotes
    └── tags

162 directories, 22 files
```
