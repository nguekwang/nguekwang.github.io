---
title: posix
---

```sh
ln -s # create symbolic
ln -n # normal
ln -f # force (remove old ones)
```

Great question! The numbers you set for `HISTSIZE` and `SAVEHIST` in Zsh control **how much command history you keep**, but they serve different roles:
### 1. `HISTSIZE`
* **What it means**: The number of history entries **kept in memory during your current shell session**.
* **Effect**:
* This limits how many previous commands you can scroll back through *while the shell is running*.
* If you set it too low (like 100), you’ll only be able to access the last 100 commands from your current session.
* If you set it high (like 10,000), you can access many more commands using the up-arrow or `history` command.
### 2. `SAVEHIST`
* **What it means**: The number of history entries **saved to the history file** (`$HISTFILE`) when your shell exits.
* **Effect**:
* Controls how much history is stored persistently *between sessions*.
* If you set it too low, older commands will be lost when you close your terminal.
* Setting it to a higher number preserves more history across sessions.
### Why do these numbers matter?
* **User experience**:
More history means better recall and easier access to old commands, which is super useful for productivity.
* **Performance**:
Very large history sizes may slightly slow down shell startup or cause minor lag when browsing history, but on modern machines this is usually negligible.
* **Disk usage**:
History files grow larger with bigger values, but typically they remain very small (a few MB at most).
### Typical values
* `HISTSIZE=10000`
* `SAVEHIST=10000`
These are common defaults for power users who want a deep command history.
If you want, I can help you choose the best values or show how to clear or backup your history!
Designate the log file path
```txt
.zsh_history
.wget-hsts
.python_history
ly-session.log
```

# Prompt of Linux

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

# Edition
```shell
vi foo.sh
nano foo.sh
code foo.sh
```
# Syntax
## Decide the shell
```sh
! /bin/sh
! /bin/bash
! /bin/zsh
```

# Creation and Edition
```shell
vi foo.sh
```
# Execution
```sh
cd
```
```sh
cd ~
```
```sh
./foo.sh
```
# Deletion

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


# Deletion


# sh env


## layout: '@layout/Layout.astro'


# bash


## sh env


## sh


# Deletion


### Types of shell
bash: Bourne Again Shell
Organize the features available only in Zsh

| Long-form | Short-form | Semantics |
|---|---|---|
| `errexit` | `-e` | Exit immediately if any command returns non-zero |
| `nounset` | `-u` | Treat unset variables as an error |
| `pipefail` | — | Pipeline fails if any command in it fails, not just the last |
| `xtrace` | `-x` | Print each command before executing (debug trace) |
| `verbose` | `-v` | Print each input line as it's read |
| `noclobber` | `-C` | Prevent `>` from overwriting existing files |
| `noglob` | `-f` | Disable filename globbing (`*`, `?`, `[`) |
| `allexport` | `-a` | Auto-export all variables to the environment |
| `noexec` | `-n` | Read commands but don't execute (syntax check) |
| `notify` | `-b` | Report job termination immediately |
| `monitor` | `-m` | Enable job control |
| `onecmd` | `-t` | Exit after executing one command |
| `hashall` | `-h` | Remember command locations as they're looked up |
| `posix` | — | Strict POSIX compliance mode |
| `history` | — | Enable command history |
| `ignoreeof` | — | Don't exit shell on Ctrl-D |
| `vi` | — | Vi-style command-line editing |
| `emacs` | — | Emacs-style command-line editing |
| `braceexpand` | `-B` | Enable brace expansion (`{a,b}`) |
| `keyword` | `-k` | Place all assignment args in the environment for a command |
| `privileged` | `-p` | Disable `$ENV` processing, don't read startup files |
| `functrace` | `-T` | `DEBUG`/`RETURN` traps inherited by functions |
| `errtrace` | `-E` | `ERR` trap inherited by functions and subshells |

# Shell

# Meta


# Execution


execution arg


`"${@}"` represents all the arguments passed to the script or functions as separate quoted strings.


`"${*:1}"` behaves similarly but is more common for working with arrays, where `*`  treats the arguments as a single string.


`"$


# Control


## Loop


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


# Content


## Noun


### variable


```bash
declare -a
```


```bash
declare
```


## Verb

- log-in method
    - local
    - SSH
    - v1(fragile)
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
    - web-based
    - kerberos

シェルは， OS の機能を呼び出したり別のアプリケーションを呼び出したりするためのコマンド言語インタプリタです。


**#!/bin/sh**


sh(Bourne Shell)

> 
>
> bash(we use most frequently) ksそh
>
>
csh今は無き
tcsh
fish
zsh: mac defalut
ssh

## dotfiles of zsh
|                 | Login                          | Non-login          |
| --------------- | ------------------------------ | ------------------ |
| Interactive     | `.zshenv` `.zshrc` `.zprofile` | `.zshenv` `.zshrc` |
| Non-interactive | `.zshenv` `.zprofile`          | `.zshenv`          |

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


# Deletion

## shell

### Types of shell


bash: Bourne Again Shell


# Shell

- アップロードでファイルを作る


`"$


>bash(we use most frequently) ksそh

csh今は無き

tcsh

fish

zsh: mac defalut

ssh

<h1 id="shell">Shell</h1>
<ul>
<li>アップロードでファイルを作る</li>
</ul>
<h1 id="meta">Meta</h1>
<h1 id="execution">Execution</h1>
<p>execution arg</p>
<p><code>"${@}"</code> represents all the arguments passed to the script
or functions as separate quoted strings.</p>
<p><code>"${*:1}"</code> behaves similarly but is more common for
working with arrays, where <code>*</code> treats the arguments as a
single string.</p>
<p>`“$</p>
<h1 id="control">Control</h1>
<h2 id="loop">Loop</h2>
<div class="sourceCode" id="cb1"><pre
class="sourceCode bash"><code class="sourceCode bash"><span id="cb1-1"><a href="#cb1-1" aria-hidden="true" tabindex="-1"></a><span class="cf">for</span> <span class="ex">[VARIABLE]</span> in <span class="pp">[</span><span class="ss">LIST</span><span class="pp">]</span><span class="kw">;</span> <span class="cf">do</span></span>
<span id="cb1-2"><a href="#cb1-2" aria-hidden="true" tabindex="-1"></a>    <span class="co"># processing</span></span>
<span id="cb1-3"><a href="#cb1-3" aria-hidden="true" tabindex="-1"></a><span class="cf">done</span></span></code></pre></div>
<div class="sourceCode" id="cb2"><pre
class="sourceCode bash"><code class="sourceCode bash"><span id="cb2-1"><a href="#cb2-1" aria-hidden="true" tabindex="-1"></a><span class="cf">while</span> <span class="ex">[CONDITION]</span><span class="kw">;</span> <span class="cf">do</span></span>
<span id="cb2-2"><a href="#cb2-2" aria-hidden="true" tabindex="-1"></a>    <span class="co"># processing</span></span>
<span id="cb2-3"><a href="#cb2-3" aria-hidden="true" tabindex="-1"></a><span class="cf">done</span></span></code></pre></div>
<h1 id="content">Content</h1>
<h2 id="noun">Noun</h2>
<h3 id="variable">variable</h3>
<div class="sourceCode" id="cb3"><pre
class="sourceCode bash"><code class="sourceCode bash"><span id="cb3-1"><a href="#cb3-1" aria-hidden="true" tabindex="-1"></a><span class="bu">declare</span> <span class="at">-a</span> </span></code></pre></div>
<div class="sourceCode" id="cb4"><pre
class="sourceCode bash"><code class="sourceCode bash"><span id="cb4-1"><a href="#cb4-1" aria-hidden="true" tabindex="-1"></a><span class="bu">declare</span></span></code></pre></div>
<h2 id="verb">Verb</h2>
<ul>
<li><p>log-in method</p>
<ul>
<li>local</li>
<li>SSH
<ul>
<li>v1(fragile)
<ul>
<li>Rsa</li>
</ul></li>
<li>v2
<ul>
<li>rsa</li>
<li>dsa</li>
</ul></li>
</ul></li>
</ul>
<p><code>ssh-keygen</code></p>
<p>を実行すると、~/.sshディレクトリが作成される。</p>
<p>rsaにはidentify id_rsa</p>
<p>dsaにはid_dsa</p>
<p>こうかいかぎ .pub というファイル</p>
<ul>
<li>ftp, sftp</li>
<li>rdp</li>
<li>vnc</li>
<li>web-based</li>
<li>kerberos</li>
</ul></li>
</ul>
<p>シェルは， OS
の機能を呼び出したり別のアプリケーションを呼び出したりするためのコマンド言語インタプリタです。</p>
<p><strong>#!/bin/sh</strong></p>
<p>sh(Bourne Shell)</p>
<blockquote>
<p>bash(we use most frequently) ksそh</p>
</blockquote>
<p>csh今は無き</p>
<p>tcsh</p>
<p>fish</p>
<p>zsh: mac defalut</p>
<p>ssh</p>

# shell


### Types of shell


bash: Bourne Again Shell


SIGHUP is a signal in Unix-like operating systems. It stands for Signal Hang Up and is one of the original signals in the UNIX signal system.

🔍 What Is SIGHUP?
Originally, SIGHUP (signal number 1) was used to notify a process that the terminal it was connected to had been disconnected—i.e., the user hung up their modem session (hence "hang up").

Today, it’s still used to notify processes of a controlling terminal being closed, but it also has other uses.

🧠 When Is SIGHUP Sent?
A process receives SIGHUP when:

The controlling terminal is closed

e.g., You run a command in a shell and then close the terminal window.

All child processes still attached to the terminal will receive SIGHUP.

You explicitly send it:

bash
Copy
Edit
kill -HUP <pid>
🛠 What Happens When a Process Receives SIGHUP?
That depends on the process:

Default behavior:
→ Terminate the process.

Custom behavior:
→ A process can catch SIGHUP and perform cleanup or reload its config.

Example:
Many daemons (like nginx, sshd, etc.) interpret SIGHUP as:

"Reload your config without stopping."

bash
Copy
Edit
sudo kill -HUP $(pidof nginx)
💡 How Programs Handle SIGHUP
Ignore it:
c
Copy
Edit
signal(SIGHUP, SIG_IGN);
Catch it:
c
Copy
Edit
void handle_sighup(int sig) {
    // Reload config or clean up
}

signal(SIGHUP, handle_sighup);
🧪 Example (Shell)
bash
Copy
Edit
# Start a long-running command
sleep 1000
# Then close the terminal

# The `sleep` process will get a SIGHUP and terminate
But if you do:

nohup sleep 1000 &
It will ignore SIGHUP and keep running even if you close the terminal.

### Neovim commands which I want assign bindkey
:PackerSync
:MarkdownPreview

### Style with color to each programming language and markup format

### Understand Neovim package/plugin management yunaimatsu/dotfiles#42

How does `.local/share/...` work?
How are plugins installed?
Where are the files of log error of Neovim stored in?

Learn `init.lua` to write cheat sheet of it

Be master of vim
https://chatgpt.com/share/684da5a6-c758-8013-9866-7cd974bd77eb
https://www.amazon.co.jp/dp/B00HWLJI3U/ref=cm_sw_r_cp_ep_dp_7l4iAbP935H1B

When using Zsh, several files can be generated or used for configuration. Here's a list of important Zsh files:

- `.zshrc`: The main configuration file for Zsh, loaded for interactive shells.
- `.zshenv`: Environment variables file, loaded for all shell types (including non-interactive).
- `.zprofile`: Similar to .zshrc, but loaded for login shells.
- `.zlogin`: Executed after .zshrc for login shells.
- `.zlogout`: Executed when logging out of a login shell.
- `.zsh_history`: Stores command history.
- `.zcompdump`: Stores completion data for faster loading.

These files allow for extensive customization of the Zsh environment and behavior.

# Prompt of Linux 1cdc60b0314b403a8ab8e641ec6349c7


# environment variable


# 環境変数についてわかろう


## PATH


# `env`


## `env -i


## `env -0`


## `


# `printenv`


# `export`


# etc


## environment variable


`/etc` ディレクトリの中身(System Identity & Locale, アカウント、ネットワーク、ブート ...)の一覧は [etc-directory.md](../../../en/blog/etc-directory/) に分割した。


### Color automizer
#### Define color layer
- General
  - Simple
  - Minimal
  - Monotone color
    - But use purple(Sophia color)
- Character color
  - Weight
  - Font family
    - JetBrain
- Shadow
  - None
#### 


# linux

Linux ディストリビューション・インストール(ISO の書き込み、ミラー、ventoy)は [lpov.md](../../../en/blog/lpov/)、OS の種類(Android, DOS, iOS, Mac OS, Linux ディストリビューション)は [os-typology.md](../../../en/blog/os-typology/) を参照。


## Shell 0e991a32a31e4cc49dbbaa7b43553d5e


`"$


> 
>
> bash(we use most frequently) ksそh
>
>

csh今は無き


tcsh


fish


zsh: mac defalut


ssh


## unix linux

# Unix/Linux


CLI is INTERFACE.


Command is process(function). So, input/output


## Read the content of files


Linux command documentation


Distribution of Linux


Prompt of Linux


Shell

# editor

`cat` / `nl` / `head` / `tail` の使い方は [editor-pager.md](../../../en/blog/editor-pager/) を参照。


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


# Zsh prompt functions (dash / 自分用)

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

## v2: dash 用 right prompt like info line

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

## 5. `file` コマンドの出力の読み方（ELF バイナリ例）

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
