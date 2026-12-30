---
title: posix
---

```sh
ln -s # create symbolic
ln -n # normal
ln -f # force (remove old ones)
```

よい質問ですね！ Zsh で `HISTSIZE` と `SAVEHIST` に設定する数値は、**どれだけのコマンド履歴を保持するか**を制御しますが、それぞれ異なる役割を持っています。
### 1 `HISTSIZE`
* **意味**：**現在のシェルセッション中にメモリ上に保持される**履歴エントリの数。
* **効果**：
* *シェルの実行中に*さかのぼって参照できる過去のコマンドの数を制限します。
* 小さすぎる値（100 など）に設定すると、現在のセッションの直近 100 件のコマンドにしかアクセスできません。
* 大きな値（10,000 など）に設定すると、上矢印キーや `history` コマンドを使って、はるかに多くのコマンドにアクセスできます。
### 2 `SAVEHIST`
* **意味**：シェルの終了時に**履歴ファイル**（`$HISTFILE`）**に保存される**履歴エントリの数。
* **効果**：
* *セッション間で*永続的に保存される履歴の量を制御します。
* 小さすぎる値に設定すると、ターミナルを閉じたときに古いコマンドが失われます。
* 大きな値に設定すると、セッションをまたいでより多くの履歴が保持されます。
### これらの数値はなぜ重要なのか
* **ユーザー体験**：
履歴が多いほど過去のコマンドを思い出しやすく、アクセスも容易になるため、生産性の面で非常に役立ちます。
* **パフォーマンス**：
履歴サイズが非常に大きいと、シェルの起動がわずかに遅くなったり、履歴の閲覧時に若干の遅延が生じたりすることがありますが、最近のマシンでは通常無視できる程度です。
* **ディスク使用量**：
値を大きくすると履歴ファイルも大きくなりますが、通常はごく小さいままです（大きくても数 MB）。
### 一般的な値
* `HISTSIZE=10000`
* `SAVEHIST=10000`
これらは、豊富なコマンド履歴を求めるパワーユーザーによく使われる既定値です。
必要であれば、最適な値の選び方や、履歴の消去・バックアップの方法もご案内できます！
ログファイルのパスを指定する
```txt
.zsh_history
.wget-hsts
.python_history
ly-session.log
```

# Linux のプロンプト

シェルは“OSのインタフェースを受け持つソフトウェア”で、OSの中心部分（カーネル：[本連載第1回](https://atmarkit.itmedia.co.jp/ait/articles/1602/16/news016.html)
を参照）を覆う**“殻（shell）”**
をイメージさせるので、このように呼ばれています。

```python
sudo(supervisor do)
```

【完全版】ほしいファイルを5秒以内にみつけられるようになろう。

# 環境変数周りのコマンドたち

# `printenv`
# `export`
環境変数と定義を有効にする
# `env`


# 作成
```shell
touch foo.sh
```

# 編集
```shell
vi foo.sh
nano foo.sh
code foo.sh
```
# 構文
## シェルを決める
```sh
! /bin/sh
! /bin/bash
! /bin/zsh
```

# 作成と編集
```shell
vi foo.sh
```
# 実行
```sh
cd
```
```sh
cd ~
```
```sh
./foo.sh
```
# 削除

# sh


```shell
cd
```


```shell
cd ~
```


```shell
./foo.sh
```


# 削除


# sh env


## layout: '@layout/Layout.astro'


# bash


## sh env


## sh


# 削除


### シェルの種類
bash: Bourne Again Shell
Zsh でのみ使える機能を整理する

| 長形式 | 短形式 | 意味 |
|---|---|---|
| `errexit` | `-e` | いずれかのコマンドが 0 以外を返したら直ちに終了する |
| `nounset` | `-u` | 未設定の変数をエラーとして扱う |
| `pipefail` | — | 最後のコマンドだけでなく、パイプライン内のいずれかのコマンドが失敗したらパイプライン全体を失敗とする |
| `xtrace` | `-x` | 各コマンドを実行前に表示する（デバッグトレース） |
| `verbose` | `-v` | 各入力行を読み込んだ時点で表示する |
| `noclobber` | `-C` | `>` による既存ファイルの上書きを防ぐ |
| `noglob` | `-f` | ファイル名のグロブ（`*`、`?`、`[`）を無効にする |
| `allexport` | `-a` | すべての変数を自動的に環境へエクスポートする |
| `noexec` | `-n` | コマンドを読み込むが実行しない（構文チェック） |
| `notify` | `-b` | ジョブの終了を直ちに報告する |
| `monitor` | `-m` | ジョブ制御を有効にする |
| `onecmd` | `-t` | コマンドを 1 つ実行した後に終了する |
| `hashall` | `-h` | 検索したコマンドの場所を記憶する |
| `posix` | — | 厳格な POSIX 準拠モード |
| `history` | — | コマンド履歴を有効にする |
| `ignoreeof` | — | Ctrl-D でシェルを終了しない |
| `vi` | — | Vi 風のコマンドライン編集 |
| `emacs` | — | Emacs 風のコマンドライン編集 |
| `braceexpand` | `-B` | ブレース展開（`{a,b}`）を有効にする |
| `keyword` | `-k` | すべての代入引数をコマンドの環境に置く |
| `privileged` | `-p` | `$ENV` の処理を無効にし、起動ファイルを読み込まない |
| `functrace` | `-T` | `DEBUG`/`RETURN` トラップを関数に継承させる |
| `errtrace` | `-E` | `ERR` トラップを関数とサブシェルに継承させる |

# シェル

# メタ


# 実行


実行引数


`"${@}"` は、スクリプトまたは関数に渡されたすべての引数を、個別にクォートされた文字列として表す。


`"${*:1}"` も同様に振る舞うが、配列を扱う場合により一般的であり、`*`  は引数を単一の文字列として扱う。


`"$


# 制御


## ループ


```bash
for [VARIABLE] in [LIST]; do
    # processing
done
```


```bash
while [CONDITION]; do
    # processing
done
```


# 内容


## 名詞


### 変数


```bash
declare -a
```


```bash
declare
```


## 動詞

- ログイン方法
    - ローカル
    - SSH
    - v1（脆弱）
    - Rsa
    - v2
    - rsa
    - dsa

    `ssh-keygen`


    を実行すると、~/.sshディレクトリが作成される。


    rsaにはidentify id_rsa


    dsaにはid_dsa


    こうかいかぎ .pub というファイル

    - ftp, sftp
    - rdp
    - vnc
    - Web ベース
    - kerberos

シェルは， OS の機能を呼び出したり別のアプリケーションを呼び出したりするためのコマンド言語インタプリタです。


**#!/bin/sh**


sh(Bourne Shell)

> 
>
> bash（最もよく使う） ksそh
>
>
csh今は無き
tcsh
fish
zsh: Mac のデフォルト
ssh

## zsh の dotfiles
|                 | ログイン                          | 非ログイン          |
| --------------- | ------------------------------ | ------------------ |
| 対話型     | `.zshenv` `.zshrc` `.zprofile` | `.zshenv` `.zshrc` |
| 非対話型 | `.zshenv` `.zprofile`          | `.zshenv`          |

## bash


```shell
cd
```


```shell
cd ~
```


```shell
./foo.sh
```


# 削除

## シェル

### シェルの種類


bash: Bourne Again Shell


# シェル

- アップロードでファイルを作る


`"$


>bash（最もよく使う） ksそh

csh今は無き

tcsh

fish

zsh: Mac のデフォルト

ssh

# シェル

- アップロードでファイルを作る

# メタ

# 実行

実行引数

`"${@}"` は、スクリプトまたは関数に渡されたすべての引数を、個別にクォートされた文字列として表す。

`"${*:1}"` も同様に振る舞うが、配列を扱う場合により一般的であり、`*` は引数を単一の文字列として扱う。

`“$

# 制御

## ループ

```bash
for [VARIABLE] in [LIST]; do
    # processing
done
```

```bash
while [CONDITION]; do
    # processing
done
```

# 内容

## 名詞

### 変数

```bash
declare -a 
```

```bash
declare
```

## 動詞

- ログイン方法
  - ローカル
  - SSH
    - v1（脆弱）
      - Rsa
    - v2
      - rsa
      - dsa

  `ssh-keygen`

  を実行すると、~/.sshディレクトリが作成される。

  rsaにはidentify id_rsa

  dsaにはid_dsa

  こうかいかぎ .pub というファイル

  - ftp, sftp
  - rdp
  - vnc
  - Web ベース
  - kerberos

シェルは， OS の機能を呼び出したり別のアプリケーションを呼び出したりするためのコマンド言語インタプリタです。

**#!/bin/sh**

sh(Bourne Shell)

> bash（最もよく使う） ksそh

csh今は無き

tcsh

fish

zsh: Mac のデフォルト

ssh

# シェル


### シェルの種類


bash: Bourne Again Shell


SIGHUP は Unix 系オペレーティングシステムにおけるシグナルです。Signal Hang Up の略で、UNIX のシグナル体系における最初期のシグナルの一つです。

 SIGHUP とは
もともと SIGHUP（シグナル番号 1）は、プロセスが接続していた端末が切断されたこと、すなわちユーザーがモデムのセッションを切ったこと（これが「hang up」の由来です）をプロセスに通知するために使われていました。

現在でも制御端末が閉じられたことをプロセスに通知するために使われていますが、ほかの用途もあります。

 SIGHUP はいつ送られるか
プロセスが SIGHUP を受け取るのは次の場合です。

制御端末が閉じられたとき

例：シェルでコマンドを実行した後、ターミナルウィンドウを閉じた場合。

その端末にまだ接続されているすべての子プロセスが SIGHUP を受け取ります。

明示的に送ったとき：

bash
コピー
編集
kill -HUP <pid>
 SIGHUP を受け取ったプロセスはどうなるか
それはプロセスによって異なります。

デフォルトの動作：
-> プロセスを終了する。

カスタムの動作：
-> プロセスは SIGHUP を捕捉して、後処理を行ったり設定を再読み込みしたりできる。

例：
多くのデーモン（nginx、sshd など）は、SIGHUP を次のように解釈します。

「停止せずに設定を再読み込みせよ」

bash
コピー
編集
sudo kill -HUP $(pidof nginx)
 プログラムによる SIGHUP の扱い方
無視する：
c
コピー
編集
signal(SIGHUP, SIG_IGN);
捕捉する：
c
コピー
編集
void handle_sighup(int sig) {
    // 設定を再読み込みするか後処理を行う
}

signal(SIGHUP, handle_sighup);
 例（シェル）
bash
コピー
編集
# 長時間実行されるコマンドを開始する
sleep 1000
# その後ターミナルを閉じる

# `sleep` プロセスは SIGHUP を受け取って終了する
しかし、次のようにすると：

nohup sleep 1000 &
SIGHUP を無視し、ターミナルを閉じても実行を続けます。

### bindkey を割り当てたい Neovim コマンド
:PackerSync
:MarkdownPreview

### プログラミング言語・マークアップ形式ごとに色でスタイルを付ける

### Neovim のパッケージ/プラグイン管理を理解する yunaimatsu/dotfiles#42

`.local/share/...` はどのように機能するのか。
プラグインはどのようにインストールされるのか。
Neovim のエラーログのファイルはどこに保存されるのか。

`init.lua` を学んで、そのチートシートを書く

vim をマスターする
https://chatgpt.com/share/684da5a6-c758-8013-9866-7cd974bd77eb
https://www.amazon.co.jp/dp/B00HWLJI3U/ref=cm_sw_r_cp_ep_dp_7l4iAbP935H1B

Zsh を使用する際には、いくつかのファイルが生成されたり設定に使われたりします。重要な Zsh ファイルを以下に挙げます。

- `.zshrc`：Zsh のメインの設定ファイルで、対話型シェルで読み込まれる。
- `.zshenv`：環境変数のファイルで、（非対話型を含む）すべての種類のシェルで読み込まれる。
- `.zprofile`：.zshrc と同様だが、ログインシェルで読み込まれる。
- `.zlogin`：ログインシェルで .zshrc の後に実行される。
- `.zlogout`：ログインシェルからログアウトするときに実行される。
- `.zsh_history`：コマンド履歴を保存する。
- `.zcompdump`：読み込みを高速化するために補完データを保存する。

これらのファイルにより、Zsh の環境と動作を幅広くカスタマイズできます。

# Linux のプロンプト 1cdc60b0314b403a8ab8e641ec6349c7


# 環境変数


# 環境変数についてわかろう


## PATH


# `env`


## `env -i


## `env -0`


## `


# `printenv`


# `export`


# etc


## 環境変数


`/etc` ディレクトリの中身(System Identity & Locale, アカウント、ネットワーク、ブート ...)の一覧は [etc-directory.md](../etc-directory/) に分割した。


### 色の自動化ツール
#### カラーレイヤーを定義する
- 全般
  - シンプル
  - ミニマル
  - モノトーンカラー
    - ただし紫（ソフィアカラー）を使う
- 文字色
  - ウェイト
  - フォントファミリー
    - JetBrain
- 影
  - なし
#### 


# linux

Linux ディストリビューション・インストール(ISO の書き込み、ミラー、ventoy)は [lpov.md](../lpov/)、OS の種類(Android, DOS, iOS, Mac OS, Linux ディストリビューション)は [os-typology.md](../os-concepts-ja/) を参照。


## シェル 0e991a32a31e4cc49dbbaa7b43553d5e


`"$


> 
>
> bash（最もよく使う） ksそh
>
>

csh今は無き


tcsh


fish


zsh: Mac のデフォルト


ssh


## unix linux

# Unix/Linux


CLI はインタフェースである。


コマンドはプロセス（関数）である。したがって、入力/出力


## ファイルの内容を読む


Linux コマンドのドキュメント


Linux のディストリビューション


Linux のプロンプト


シェル

# エディタ

`cat` / `nl` / `head` / `tail` の使い方は [editor-pager.md](../editor-pager/) を参照。


# chsh


## layout: '@layout/Layout.astro'


# 本稿の前提


使用OS: Unix/Linux, Unix-/Linux-like distro(Ubuntu, CentOSなど)


# 現在使ってるシェルを確認しよう


```shell
echo $SHELL
```


これで、現在自分が使っているシェルが表示されます。
僕は以下のように帰ってきました。


```shell
echo $SHELL
/bin/sh
```


# 使用できるシェルの一覧を表示させよう


下のコマンドを実行すると、


```shell
cat /etc/shells
```


`cat`: ファイルの内容を表示するためのコマンドです。
`/`: ルートディレクトリを表します。
`etc/`: ET CETERAの略で、OSやソフトに関する設定ファイルが保管されているフォルダです。
`shells`: システム上で利用可能なシェルのリストが含まれているファイルです。


僕は以下のように表示されました。


```shell
$ cat /etc/shells
# List of acceptable shells for chpass(1).
# Ftpd will not allow users to connect who are not using
# one of these shells.

/bin/bash
/bin/csh
/bin/dash
/bin/ksh
/bin/sh
/bin/tcsh
/bin/zsh
# chsh `-s`
```


# Shellを変更する


`cat /etc/shells`の表示結果の中から任意のシェルを選択します。僕は`/bin/zsh`にします。


```shell
chsh -s /bin/zsh
```


`chsh`: _Ch_ange _sh_ellの略です。
`-s`: _S_hellの略です。この後にシェルのパス（住所）が来ることを表します。
`/`: ルートディレクトリを表します。
`bin/`: `bin`ディレクトリという、バイナリ（ゼロイチ）のファイルが保管されたフォルダを表します。
`zsh`: Z Shellというシェルの一種です。


# ターミナルの再起動


さて、これで無事に変更できたでしょうか。一度、冒頭で紹介したコマンドを実行してみましょう。


```shell
echo $SHELL
```


僕は、変更前の`/bin/sh`と表示されました。実は、シェルの変更を反映させるためには、一度ターミナルからログアウトする必要があります。下のどちらかのコマンドでログアウトできます。ログアウトした後は、普通にターミナルのウィンドウないしタブを閉じましょう。


```shell
logout
```


```shell
exit
```


そして再びターミナルを開きます。


```shell
echo $SHELL
```


僕のターミナルには`/bin/zsh`が返ってきました。
これで、無事にシェルを変えることが出来ました。


`chsh`: *Ch*ange *sh*ellの略です。
`-s`: *S*hellの略です。この後にシェルのパス（住所）が来ることを表します。

mv で、移動先のファイルを上書きしないように確認する方法がいくつかある。
1. -i オプション（上書き前に確認）
mv -i file.txt destination/
同名ファイルがあると、上書きするか確認してくれます
2. -n オプション（上書きしない）
mv -n file.txt destination/
既存ファイルがあれば上書きせず、そのままスキップします。

3. -b オプション（バックアップ作成）

mv -b file.txt destination/
上書き前に既存ファイルのバックアップ（file.txt~）を作成します。

2. エイリアスでデフォルト化（推奨）

あなたの dotfiles に以下を追加すれば、常に確認が入るようになります：

alias mv='mv -i'

dotfiles のどのシェル設定ファイル（.bashrc, .zshrc など）に追加したいか教えていただければ、追加しますよ。

これを、`cp` コマンドにも適用したい。

- [ ] XDG
- [ ] `$XDG_CACHE_HOME`
- [ ] `$XDG_RUNTIME_DIR`
- [ ] `$XDG_DATA_DIRS`
- [ ] `$XDG_CONFIG_DIRS`

# unix linux


[https://chatgpt.com/share/684da5a6-c758-8013-9866-7cd974bd77eb](https://chatgpt.com/share/684da5a6-c758-8013-9866-7cd974bd77eb)
[https://www.amazon.co.jp/dp/B00HWLJI3U/ref=cm_sw_r_cp_ep_dp_7l4iAbP935H1B](https://www.amazon.co.jp/dp/B00HWLJI3U/ref=cm_sw_r_cp_ep_dp_7l4iAbP935H1B)


# Zsh プロンプト関数（dash / 自分用）

DOGMA から移設した zsh プロンプト関数群。2 断片を合成している。v1 (asdf/venv/pyenv/nvm/kube/tf + right_line) と v2 (dash 用 right/left prompt)。

## v1: バージョン管理系 info 関数

```zsh
# direnv
direnv_info() {
if [ -n "$DIRENV_DIR" ]; then
printf "direnv active"
fi
}

# asdf
asdf_info() {
if command -v asdf >/dev/null 2>&1; then
printf "asdf"
fi
}

# python virtualenv
venv_info() {
if [ -n "$VIRTUAL_ENV" ]; then
printf "venv"
fi
}

# pyenv
pyenv_info() {
if [ -n "$PYENV_VERSION" ]; then
printf "pyenv %s" "$PYENV_VERSION"
fi
}

# nvm
nvm_info() {
if [ -n "$NVM_BIN" ]; then
printf "nvm"
fi
}

# kube
kube_info() {
if [ -n "$KUBECONFIG" ]; then
printf "kube"
fi
}

# terraform
tf_info() {
if [ -n "$TF_WORKSPACE" ]; then
printf "terraform %s" "$TF_WORKSPACE"
fi
}

# collect right info
right_line() {
parts=""

add() {
if [ -n "$1" ]; then
if [ -n "$parts" ]; then
parts="$parts  $1"
else
parts="$1"
fi
fi
}

add "$(status)"
add "$(exec_time)"
add "$(jobs_info)"
add "$(direnv_info)"
add "$(asdf_info)"
add "$(venv_info)"
add "$(conda_info)"
add "$(pyenv_info)"
add "$(goenv_info)"
add "$(nvm_info)"
add "$(rbenv_info)"
add "$(kube_info)"
add "$(tf_info)"
add "$(aws_info)"
add "$(gcloud_info)"
add "$(todo_info)"
add "$(taskwarrior_info)"
add "$(context_info)"
add "$(time_info)"

printf "%s\n" "$parts"
}
```

## v2: dash 用の右プロンプト風情報行

```zsh
# ===== Right prompt like info line for dash =====

last_status=0
last_start=0
last_end=0

# status
status() {
printf "status %s" "$last_status"
}

# execution time
exec_time() {
if [ "$last_start" -ne 0 ] && [ "$last_end" -ne 0 ]; then
t=$((last_end - last_start))
if [ "$t" -gt 0 ]; then
printf "time %s sec" "$t"
fi
fi
}

# background jobs count
jobs_info() {
c=$(jobs 2>/dev/null | wc -l | tr -d ' ')
if [ "$c" -gt 0 ]; then
printf "jobs %s" "$c"
fi
}

# conda
conda_info() {
if [ -n "$CONDA_DEFAULT_ENV" ]; then
printf "conda %s" "$CONDA_DEFAULT_ENV"
fi
}

# goenv
goenv_info() {
if [ -n "$GOENV_VERSION" ]; then
printf "goenv %s" "$GOENV_VERSION"
fi
}

# rbenv
rbenv_info() {
if [ -n "$RBENV_VERSION" ]; then
printf "rbenv %s" "$RBENV_VERSION"
fi
}

# cloud
aws_info() {
if [ -n "$AWS_PROFILE" ]; then
printf "aws %s" "$AWS_PROFILE"
fi
}

gcloud_info() {
if [ -n "$CLOUDSDK_CORE_PROJECT" ]; then
printf "gcloud %s" "$CLOUDSDK_CORE_PROJECT"
fi
}

# todo, task trackers
todo_info() {
if command -v todo.sh >/dev/null 2>&1; then
printf "todo"
fi
}

taskwarrior_info() {
if command -v task >/dev/null 2>&1; then
printf "task"
fi
}

time_info() {
date "+time %H:%M:%S"
}

context_info() {
printf "%s@%s" "$(id -un)" "$(hostname)"
}

# left prompt helpers
os() { uname; }
cwd() { printf "%s" "$PWD"; }
gitinfo() {
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || return
b=$(git rev-parse --abbrev-ref HEAD 2>/dev/null)
printf "git %s" "$b"
}
pc() {
if [ "$(id -u)" -eq 0 ]; then printf "#"; else printf ">"; fi
}

prompt() {
printf "%s\n" "$(right_line)"
printf "%s %s %s %s " "$(os)" "$(cwd)" "$(gitinfo)" "$(pc)"
}

# command timing hooks
precmd() {
last_status=$?
last_end=$(date +%s)
}

preexec() {
last_start=$(date +%s)
}
```

参考: 背景色 `#e1e1e1`。

## 5 `file` コマンドの出力の読み方（ELF バイナリ例）

```sh
$ file /bin/ls
```

- `ELF 64-bit LSB pie executable`: 64ビットの ELF 形式の実行ファイル（Position-Independent Executable）
- `x86-64`: CPU アーキテクチャが x86-64
- `dynamically linked`: 動的リンクを使用
- `interpreter /lib64/ld-linux-x86-64.so.2`: プログラムの実行に使用される動的リンカ
- `BuildID[sha1]=...`: ビルド固有の識別子
- `for GNU/Linux 3.2.0`: GNU/Linux カーネル 3.2.0 以降を対象
- `stripped`: デバッグ情報が削除されている
