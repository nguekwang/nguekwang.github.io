---
title: 'Linux userland tools: coreutils, util-linux, shadow'
genre: linux
---

## coreutils

- Available commands
```bash
coreutils /usr/bin/
coreutils /usr/bin/[
coreutils /usr/bin/b2sum
coreutils /usr/bin/base32
coreutils /usr/bin/base64
coreutils /usr/bin/basename
coreutils /usr/bin/basenc
coreutils /usr/bin/cat
coreutils /usr/bin/chgrp
coreutils /usr/bin/chmod
coreutils /usr/bin/chown
coreutils /usr/bin/chroot
coreutils /usr/bin/cksum
coreutils /usr/bin/comm
coreutils /usr/bin/cp
coreutils /usr/bin/csplit
coreutils /usr/bin/cut
coreutils /usr/bin/date
coreutils /usr/bin/dd
coreutils /usr/bin/df
coreutils /usr/bin/dir
coreutils /usr/bin/dircolors
coreutils /usr/bin/dirname
coreutils /usr/bin/du
coreutils /usr/bin/echo
coreutils /usr/bin/env
coreutils /usr/bin/expand
coreutils /usr/bin/expr
coreutils /usr/bin/factor
coreutils /usr/bin/false
coreutils /usr/bin/fmt
coreutils /usr/bin/fold
coreutils /usr/bin/groups
coreutils /usr/bin/head
coreutils /usr/bin/hostid
coreutils /usr/bin/id
coreutils /usr/bin/install
coreutils /usr/bin/join
coreutils /usr/bin/link
coreutils /usr/bin/ln
coreutils /usr/bin/logname
coreutils /usr/bin/ls
coreutils /usr/bin/md5sum
coreutils /usr/bin/mkdir
coreutils /usr/bin/mkfifo
coreutils /usr/bin/mknod
coreutils /usr/bin/mktemp
coreutils /usr/bin/mv
coreutils /usr/bin/nice
coreutils /usr/bin/nl
coreutils /usr/bin/nohup
coreutils /usr/bin/nproc
coreutils /usr/bin/numfmt
coreutils /usr/bin/od
coreutils /usr/bin/paste
coreutils /usr/bin/pathchk
coreutils /usr/bin/pinky
coreutils /usr/bin/pr
coreutils /usr/bin/printenv
coreutils /usr/bin/printf
coreutils /usr/bin/ptx
coreutils /usr/bin/pwd
coreutils /usr/bin/readlink
coreutils /usr/bin/realpath
coreutils /usr/bin/rm
coreutils /usr/bin/rmdir
coreutils /usr/bin/seq
coreutils /usr/bin/sha1sum
coreutils /usr/bin/sha224sum
coreutils /usr/bin/sha256sum
coreutils /usr/bin/sha384sum
coreutils /usr/bin/sha512sum
coreutils /usr/bin/shred
coreutils /usr/bin/shuf
coreutils /usr/bin/sleep
coreutils /usr/bin/sort
coreutils /usr/bin/split
coreutils /usr/bin/stat
coreutils /usr/bin/stdbuf
coreutils /usr/bin/stty
coreutils /usr/bin/sum
coreutils /usr/bin/sync
coreutils /usr/bin/tac
coreutils /usr/bin/tail
coreutils /usr/bin/tee
coreutils /usr/bin/test
coreutils /usr/bin/timeout
coreutils /usr/bin/touch
coreutils /usr/bin/tr
coreutils /usr/bin/true
coreutils /usr/bin/truncate
coreutils /usr/bin/tsort
coreutils /usr/bin/tty
coreutils /usr/bin/uname
coreutils /usr/bin/unexpand
coreutils /usr/bin/uniq
coreutils /usr/bin/unlink
coreutils /usr/bin/users
coreutils /usr/bin/vdir
coreutils /usr/bin/wc
coreutils /usr/bin/who
coreutils /usr/bin/whoami
coreutils /usr/bin/yes
```

## shadow

- Available commands
```bash
shadow /usr/bin/
shadow /usr/bin/chage
shadow /usr/bin/chgpasswd
shadow /usr/bin/chpasswd
shadow /usr/bin/faillog
shadow /usr/bin/getsubids
shadow /usr/bin/gpasswd
shadow /usr/bin/groupadd
shadow /usr/bin/groupdel
shadow /usr/bin/groupmod
shadow /usr/bin/grpck
shadow /usr/bin/grpconv
shadow /usr/bin/grpunconv
shadow /usr/bin/newgidmap
shadow /usr/bin/newuidmap
shadow /usr/bin/newusers
shadow /usr/bin/passwd
shadow /usr/bin/pwck
shadow /usr/bin/pwconv
shadow /usr/bin/pwunconv
shadow /usr/bin/useradd
shadow /usr/bin/userdel
shadow /usr/bin/usermod
```

## 一覧を表示

## 追加

## 削除

## 編集

## ログイン情報`finger`

## ログイン履歴`last`/`lastlog`

## ログイン(ユーザ変更)`su`

#### ユーザを変更する

```shell
su
```

```shell
sudo
```

|  | `user-` | `group-` |
| --- | --- | --- |
| **追加する** `-add` | `useradd` | `groupadd` |
| **削除する** `-del` | `userdel` | `groupadd` |
| **編集する** `-mod` | `usermod` | `groupmod` |

### 

|  |  | `g-`/`gr-` |
| --- | --- | --- |
| `passwd` | `passwd` | `gpasswd` |
| `pwck` | `pwck` | `gpwcd` |
| `passwd` | `passwd` | `gpasswd` |

#### CRUD of users and groups

|  | User(`user-`) | Group(`group-`) |
| --- | --- | --- |
| Create(`-add`) | `useradd` | `groupadd` |
| Read |  |  |
| Update(`-mod`) | `usermod` | `groupmod` |
| Delete(`-del`) | `userdel` | `groupdel` |

```bash
users # Host - Users
groups # Which group does the user belong to?
whoami
```

#### CRUD of PASSWORD

**Password itself**

`passwd`,`gpasswd`

`chpasswd`

**Password expiration period**

`chage`

`chsh`

```bash
chsh -s <shell-name>
chsh -l
```

- High-level tools
  adduser
  deluser

#### 

#### `id`

```bash
id -u
id -g
id -G
id -n
id -z
```

`/etc/shadow`

- Obsolete commands to convert/unconvert shadow files
  `pwconv`, `pwunconv` , `grpconv`, `grpunconv` exist in `/bin` but not used by users manually.
  `pwck`, `grpck`
  `vipw`, `vigr` exist in `/bin` but not used by users manually.

`/etc/passwd`

**storing password hashes** and **password aging information**.

#### HTTP server

`htpasswd`

`htdigest`

#### Aren’t used widely.

`chfn`

They create

## user group

### permission

### chmod

## `chmod` command

## パーミッションとは

Permissionは英語で「許可」を表す。Linux用語としてのパーミッションも同じ意味であるが、実際に使ってみないとその意義や役割が分からない。それは本稿の中で挟む「演習」を実践してみてほしい。

### Linux上で扱われるパーミッションの種類

兎にも角にも、本稿のポイントは、

#### （ア）全てのファイル・ディレクトリに

#### （イ）３種類のパーミッションが

#### （ウ）３者ごとに決められる

ということだ。これだけだと良く分からないので、これをより詳細に見てみよう。

#### 「３種類の」パーミッション

1. ファイルを読む権利(`r`)
たとえば、`cat`コマンドや`more`コマンド、 `less`コマンドでファイルの中身を見る権利の事だ。

1. ファイルに書き込む権利(`w`)
これは、ファイルを開いて内容を編集する権利のことだ。

1. ファイルを実行する権利(`x`)

> ( )内のアルファベットはそれぞれ、読む(**r**ead)書く(**w**rite)実行する(**ex**ecute)から来ています。

#### 「３者に対する」パーミッション

- そのファイルを持っている人（ユーザ）

- そのファイルを持っているグループ

- その他の人（ユーザ）

#### 「それぞれのファイル」のパーミッション

それぞれのファイルごとに、「３種類の」「３者に対する」パーミッションが存在する。
確認する方法は以下の通り。

```
$ ls -l
```

そして、下は実際の僕のLinux上の画面だ。

左の方に`drwxr-xr-x` `-rwx------` `-rw-r--r--` `-rw-r--r--`という見慣れない文字列がある。これこそがパーミッションを表す記号（パーミッションコード）なのだ。次節から、それを分解して見てみよう。

[image: ](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3629535/cf7e6c94-404d-dbfb-2179-2a830b907b34.png)

## パーミッションコードの構成

まず、パーミッションコードは１０桁である。分解すると、１・３・３・３の４つの塊に更に分解できる。

#### １文字目：ファイルの種類

1. ファイル()

1. シンボリック(`l`)

1. ディレクトリ(`d`)

1. キャラクタデバイス(`c`)

1. ソケット(`s`)

1. ブロックファイル(`b`)

1. FIFO(`p`)

1. その他(`?`)

#### ３・３・３文字目：ユーザ・グループ・その他のユーザのパーミッション

（以下：復習）

> 「それぞれのファイルに、３種類のパーミッションが、３者ごとに決められる。」

これが基本である。

３種類のパーミッション
→ファイルを読む権利(`r`)・ファイルに書き込む権利(`w`)・ファイルを実行する権利(`x`)

３者に対するパーミッション
→①ユーザに対するパーミッション・➁グループに対するパーミッション・③その他のユーザに対するパーミッション
（以上：復習）

これをもとに、実際のパーミッションコードを読解してみよう。

[image: ](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3629535/bb7759a2-5986-a8bf-5b5e-484b4ceadf4e.png)

#### `drwxr-xr-x`

`d`:ディレクトリである。
`rwx`: ①所有ユーザに、読む権利・書き込む権利・実行する権利がある。
`r-x`: ➁所有グループに、読む権利・実行する権利がある。
`r-x`: ③その他のユーザに、読む権利・実行する権利がある。

#### `rwx------`

- :ファイルである。
`rwx`: ①所有ユーザに、読む権利・書き込む権利・実行する権利がある。
`--`: ➁所有ユーザを除く所有グループには、三つの内いずれの権利もない。
`--`: ③その他のユーザには、三つの内いずれの権利もない。

#### `rw-r--r--`

- : ファイルである。
`rw-`: ①所有ユーザに、読む権利・書き込む権利がある。
`r--`: ➁所有グループに、読む権利のみある。
`r--`: ③その他のユーザに、読む権利のみある。

#### `rw-r--r--`

- : ファイルである。
`rw-`: ①所有ユーザに、読む権利・書き込む権利がある。
`r--`: ➁所有グループに、読む権利のみある。
`r--`: ③その他のユーザに、読む権利のみある。

## 2種類の数字版パーミッションコード(2進数/8進数)

以上まででパーミッションコードの構造が分かった。また、実際にどのような形式でコードが出力されるかも理解した。
ここから、そのパーミッションコードを業務で使うための事項を抑える。具体的には、ファイルやディレクトリのパーミッションコードを確認したり変更したりする段階に入る。そのためには、2進数バージョンと8進数バージョンという、2種類のパーミッションコードを理解する必要がある。
数字版のパーミッションコードでは、最初の一文字目(`d` `-` `c` `l`など)は無視し、残りの9文字の有無で数値化する。

### 2進数バージョン

`r` `w` `x` があったら1、なかったら(`-`)0。

#### `drwxr-xr-x`

`d`: 数字版パーミッションコードでは、最初の文字は無視。
`rwx`: 111
`r-x`: 101
`r-x`: 101

#### `drwxr-xr-x`

`d`: 数字版パーミッションコードでは、最初の文字は無視。
`rwx`: 111
`r-x`: 101
`r-x`: 101

#### `rwx------`

- : 数字版パーミッションコードでは、最初の文字は無視。
`rwx`: 111
`--`: 000
`--`: 000

#### `rw-r--r--`

- : 数字版パーミッションコードでは、最初の文字は無視。
`rw-`: 110
`r--`: 100
`r--`: 100

#### `rw-r--r--`

- : 数字版パーミッションコードでは、最初の文字は無視。
`rw-`: 110
`r--`: 100
`r--`: 100

### 8進数バージョン

8進数バージョンでは、2進数バージョンを全て8進数化する。

#### `rwx------`

- : 数字版パーミッションコードでは、最初の文字は無視。
`rwx`: 111 →7
`r-x`: 101 →5
`r-x`: 101 →5

#### `rw-r--r--`

- : 数字版パーミッションコードでは、最初の文字は無視。
`rw-`: 110 →6
`r--`: 100 →4
`r--`: 100 →4

#### `rw-r--r--`

- : 数字版パーミッションコードでは、最初の文字は無視。
`rw-`: 110 →6
`r--`: 100 →4
`r--`: 100 →4

次に、それらがどのように必要なのか実感するため、まずは業務で使うコマンドを俯瞰しよう。

#### パーミッションコードを確認する

```
$ ls -l [ファイル・ディレクトリ名]
```

これは先ほども確認した。例えば、`main.py`というファイルのパーミッションを知りたい時は、

```
$ ls -l main.py
```

とすればよい。引数無しの以下のコマンド

```
$ ls -l
```

を実行すると、カレントディレクトリすべてのファイル・フォルダのパーミッションコードが列挙されて表示される。

#### パーミッションコードを変更する

```
$ chmod [8進数パーミッションコード] [ファイル・ディレクトリ名]
```

これにより、`[ファイル・ディレクトリ名]`で指定したファイル・ディレクトリの権限設定を、`[8進数パーミッションコード]`のようにすることができる。

例えば、`main.py`というファイルの、所有ユーザと所有グループには「読む・書き換える・実行する」権利を与え、その他のユーザには「読む・実行する」権利を与えるコマンドは以下の通り。

```
$ chmod 775 main.py
```

> 775 → 7-7-5 → 111-111-101 → rwxrwxr-x

## 最後に

やや詰め込み過ぎた感はあったが、Linuxの権限について必要な事項は完全に網羅した。是非とも、実際に自分のLinux環境で色々触り、業務でも使ってみてほしい。
P.S. umaskについても言及する必要がありそうなので、近いうちにこの記事を編集する形で付け足す。

### user group

#### CRUD of users and groups

|  | User(`user-`) | Group(`group-`) |
| --- | --- | --- |
| Create(`-add`) | `useradd` | `groupadd` |
| Read |  |  |
| Update(`-mod`) | `usermod` | `groupmod` |
| Delete(`-del`) | `userdel` | `groupdel` |

```bash
users # Host - Users
groups # Which group does the user belong to?
whoami
```

#### CRUD of PASSWORD

**Password itself**

`passwd`,`gpasswd`

`chpasswd`

**Password expiration period**

`chage`

`chsh`

```bash
chsh -s <shell-name>
chsh -l
```

- High-level tools
  adduser
  deluser

#### 

#### `id`

```bash
id -u
id -g
id -G
id -n
id -z
```

`/etc/shadow`

- Obsolete commands to convert/unconvert shadow files
  `pwconv`, `pwunconv` , `grpconv`, `grpunconv` exist in `/bin` but not used by users manually.
  `pwck`, `grpck`
  `vipw`, `vigr` exist in `/bin` but not used by users manually.

`/etc/passwd`

**storing password hashes** and **password aging information**.

#### HTTP server

`htpasswd`

`htdigest`

#### Aren’t used widely.

`chfn`

They create

## `sudo`

### Command-line tools

`visudo`
When you edit the following files, you must edit with `visudo`.

`sudoer`

### File syntax

## パーミッションとは

Permissionは英語で「許可」を表す。Linux用語としてのパーミッションも同じ意味であるが、実際に使ってみないとその意義や役割が分からない。それは本稿の中で挟む「演習」を実践してみてほしい。

### Linux上で扱われるパーミッションの種類

兎にも角にも、本稿のポイントは、

> 全てのファイル・ディレクトリに3種類のパーミッションが3者ごとに決められる

ということだ。これだけだと良く分からないので、これをより詳細に見てみよう。

#### 「３種類の」パーミッション

1. ファイルを読む権利(`r`)
たとえば、`cat`コマンドや`more`コマンド、 `less`コマンドでファイルの中身を見る権利の事だ。

1. ファイルに書き込む権利(`w`)
これは、ファイルを開いて内容を編集する権利のことだ。

1. ファイルを実行する権利(`x`)]
`python3 example.py` でも `/bin/zsh example.sh`でも何でもいいが、とにかく実行する権利だ。

> ( )内のアルファベットはそれぞれ、読む(**r**ead)書く(**w**rite)実行する(**ex**ecute)から来ています。

#### 「3者に対する」パーミッション

- user/owner: そのファイルを持っている人(ユーザ)

- group: そのファイルを持っているグループ

- others: その他の人(ユーザ)

#### 「それぞれのファイル」のパーミッション

それぞれのファイルごとに、「3種類の」「3者に対する」パーミッションが存在する。
現在いるディレクトリ傘下のディレクトリ/ファイルの権限を確認する方法は以下の通り。

```
$ ls -l
```

そして、下は実際の僕のLinux上の画面だ。
左の方に`drwxr-xr-x` `-rwx------` `-rw-r--r--` `-rw-r--r--`という見慣れない文字列がある。これこそがパーミッションを表す記号(パーミッションコード)なのだ。次節から、それを分解して見てみよう。

[image: ](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3629535/cf7e6c94-404d-dbfb-2179-2a830b907b34.png)

## パーミッションコード/合言葉は`1`+`3`+`3`+`3`

まず、パーミッションコードは10桁である。分解すると、**`1`**, **`3`**, **`3`**, **`3`** の**4つのカタマリ**に更に分解できる。

#### 1文字目：ファイルの種類

Linuxとは非常におせっかいで、わざわざファイルの種類まで示してくれている。
せっかくなので、ファイルとディレクトリくらいは識別できるようにしておこう。

1. **ファイル**()

1. **ディレクトリ**(`d`)

1. シンボリック(`l`)

1. キャラクタデバイス(`c`)

1. ソケット(`s`)

1. ブロックファイル(`b`)

1. FIFO(`p`)

1. その他(`?`)

#### 2~4/5~7/8~10文字目: ユーザ/グループ/その他のユーザのパーミッション

（以下：復習）

> 「それぞれのファイルに、３種類のパーミッションが、３者ごとに決められる。」

これが基本である。

３種類のパーミッション
→ファイルを読む権利(`r`)・ファイルに書き込む権利(`w`)・ファイルを実行する権利(`x`)

３者に対するパーミッション
→①ユーザに対するパーミッション・➁グループに対するパーミッション・③その他のユーザに対するパーミッション
（以上：復習）

これをもとに、実際のパーミッションコードを読解してみよう。

[image: ](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3629535/bb7759a2-5986-a8bf-5b5e-484b4ceadf4e.png)

#### `drwxr-xr-x`

`d`:ディレクトリである。
`rwx`: ①所有ユーザに、読む権利・書き込む権利・実行する権利がある。
`r-x`: ➁所有グループに、読む権利・実行する権利がある。
`r-x`: ③その他のユーザに、読む権利・実行する権利がある。

#### `rwx------`

- :ファイルである。
`rwx`: ①所有ユーザに、読む権利・書き込む権利・実行する権利がある。
`--`: ➁所有ユーザを除く所有グループには、三つの内いずれの権利もない。
`--`: ③その他のユーザには、三つの内いずれの権利もない。

#### `rw-r--r--`

- : ファイルである。
`rw-`: ①所有ユーザに、読む権利・書き込む権利がある。
`r--`: ➁所有グループに、読む権利のみある。
`r--`: ③その他のユーザに、読む権利のみある。

#### `rw-r--r--`

- : ファイルである。
`rw-`: ①所有ユーザに、読む権利・書き込む権利がある。
`r--`: ➁所有グループに、読む権利のみある。
`r--`: ③その他のユーザに、読む権利のみある。

## 2種類の数字版パーミッションコード(2進数/8進数)

以上まででパーミッションコードの構造が分かった。また、実際にどのような形式でコードが出力されるかも理解した。
ここから、そのパーミッションコードを業務で使うための事項を抑える。具体的には、ファイルやディレクトリのパーミッションコードを確認したり変更したりする段階に入る。そのためには、2進数バージョンと8進数バージョンという、2種類のパーミッションコードを理解する必要がある。
数字版のパーミッションコードでは、最初の一文字目(`d` `-` `c` `l`など)は無視し、残りの9文字の有無で数値化する。

### 2進数バージョン

`r` `w` `x` があったら1、なかったら(`-`)0。

#### `drwxr-xr-x`

`d`: 数字版パーミッションコードでは、最初の文字は無視。
`rwx`: 111
`r-x`: 101
`r-x`: 101

#### `drwxr-xr-x`

`d`: 数字版パーミッションコードでは、最初の文字は無視。
`rwx`: 111
`r-x`: 101
`r-x`: 101

#### `rwx------`

- : 数字版パーミッションコードでは、最初の文字は無視。
`rwx`: 111
`--`: 000
`--`: 000

#### `rw-r--r--`

- : 数字版パーミッションコードでは、最初の文字は無視。
`rw-`: 110
`r--`: 100
`r--`: 100

#### `rw-r--r--`

- : 数字版パーミッションコードでは、最初の文字は無視。
`rw-`: 110
`r--`: 100
`r--`: 100

### 8進数バージョン

8進数バージョンでは、2進数バージョンを全て8進数化する。

#### `rwx------`

- : 数字版パーミッションコードでは、最初の文字は無視。
`rwx`: 111 →7
`r-x`: 101 →5
`r-x`: 101 →5

#### `rw-r--r--`

- : 数字版パーミッションコードでは、最初の文字は無視。
`rw-`: 110 →6
`r--`: 100 →4
`r--`: 100 →4

#### `rw-r--r--`

- : 数字版パーミッションコードでは、最初の文字は無視。
`rw-`: 110 →6
`r--`: 100 →4
`r--`: 100 →4

次に、それらがどのように必要なのか実感するため、まずは業務で使うコマンドを俯瞰しよう。

#### パーミッションコードを確認する

```
$ ls -l [ファイル・ディレクトリ名]
```

これは先ほども確認した。例えば、`main.py`というファイルのパーミッションを知りたい時は、

```
$ ls -l main.py
```

とすればよい。引数無しの以下のコマンド

```
$ ls -l
```

を実行すると、カレントディレクトリすべてのファイル・フォルダのパーミッションコードが列挙されて表示される。

#### パーミッションコードを変更する

```
$ chmod [8進数パーミッションコード] [ファイル・ディレクトリ名]
```

これにより、`[ファイル・ディレクトリ名]`で指定したファイル・ディレクトリの権限設定を、`[8進数パーミッションコード]`のようにすることができる。

例えば、`main.py`というファイルの、所有ユーザと所有グループには「読む・書き換える・実行する」権利を与え、その他のユーザには「読む・実行する」権利を与えるコマンドは以下の通り。

```
$ chmod 775 main.py
```

> 775 → 7-7-5 → 111-111-101 → rwxrwxr-x

## 最後に

やや詰め込み過ぎた感はあったが、Linuxの権限について必要な事項は完全に網羅した。是非とも、実際に自分のLinux環境で色々触り、業務でも使ってみてほしい。
P.S. umaskについても言及する必要がありそうなので、近いうちにこの記事を編集する形で付け足す。

## util-linux

- Available binaries 
```bash
util-linux /usr/bin/
util-linux /usr/bin/addpart
util-linux /usr/bin/agetty
util-linux /usr/bin/bits
util-linux /usr/bin/blkdiscard
util-linux /usr/bin/blkid
util-linux /usr/bin/blkpr
util-linux /usr/bin/blkzone
util-linux /usr/bin/blockdev
util-linux /usr/bin/cal
util-linux /usr/bin/cfdisk
util-linux /usr/bin/chcpu
util-linux /usr/bin/chfn
util-linux /usr/bin/chmem
util-linux /usr/bin/choom
util-linux /usr/bin/chrt
util-linux /usr/bin/chsh
util-linux /usr/bin/col
util-linux /usr/bin/colcrt
util-linux /usr/bin/colrm
util-linux /usr/bin/column
util-linux /usr/bin/copyfilerange
util-linux /usr/bin/coresched
util-linux /usr/bin/ctrlaltdel
util-linux /usr/bin/delpart
util-linux /usr/bin/dmesg
util-linux /usr/bin/eject
util-linux /usr/bin/enosys
util-linux /usr/bin/exch
util-linux /usr/bin/fadvise
util-linux /usr/bin/fallocate
util-linux /usr/bin/fdisk
util-linux /usr/bin/fincore
util-linux /usr/bin/findfs
util-linux /usr/bin/findmnt
util-linux /usr/bin/flock
util-linux /usr/bin/fsck
util-linux /usr/bin/fsck.cramfs
util-linux /usr/bin/fsck.minix
util-linux /usr/bin/fsfreeze
util-linux /usr/bin/fstrim
util-linux /usr/bin/getino
util-linux /usr/bin/getopt
util-linux /usr/bin/hardlink
util-linux /usr/bin/hexdump
util-linux /usr/bin/hwclock
util-linux /usr/bin/ionice
util-linux /usr/bin/ipcmk
util-linux /usr/bin/ipcrm
util-linux /usr/bin/ipcs
util-linux /usr/bin/irqtop
util-linux /usr/bin/isosize
util-linux /usr/bin/kill
util-linux /usr/bin/last
util-linux /usr/bin/lastb
util-linux /usr/bin/lastlog2
util-linux /usr/bin/ldattach
util-linux /usr/bin/linux32
util-linux /usr/bin/linux64
util-linux /usr/bin/logger
util-linux /usr/bin/login
util-linux /usr/bin/look
util-linux /usr/bin/losetup
util-linux /usr/bin/lsblk
util-linux /usr/bin/lsclocks
util-linux /usr/bin/lscpu
util-linux /usr/bin/lsfd
util-linux /usr/bin/lsipc
util-linux /usr/bin/lsirq
util-linux /usr/bin/lslocks
util-linux /usr/bin/lslogins
util-linux /usr/bin/lsmem
util-linux /usr/bin/lsns
util-linux /usr/bin/mcookie
util-linux /usr/bin/mesg
util-linux /usr/bin/mkfs
util-linux /usr/bin/mkfs.bfs
util-linux /usr/bin/mkfs.cramfs
util-linux /usr/bin/mkfs.minix
util-linux /usr/bin/mkswap
util-linux /usr/bin/more
util-linux /usr/bin/mount
util-linux /usr/bin/mountpoint
util-linux /usr/bin/namei
util-linux /usr/bin/newgrp
util-linux /usr/bin/nologin
util-linux /usr/bin/nsenter
util-linux /usr/bin/partx
util-linux /usr/bin/pg
util-linux /usr/bin/pipesz
util-linux /usr/bin/pivot_root
util-linux /usr/bin/prlimit
util-linux /usr/bin/readprofile
util-linux /usr/bin/rename
util-linux /usr/bin/renice
util-linux /usr/bin/resizepart
util-linux /usr/bin/rev
util-linux /usr/bin/rfkill
util-linux /usr/bin/rtcwake
util-linux /usr/bin/runuser
util-linux /usr/bin/script
util-linux /usr/bin/scriptlive
util-linux /usr/bin/scriptreplay
util-linux /usr/bin/setarch
util-linux /usr/bin/setpgid
util-linux /usr/bin/setpriv
util-linux /usr/bin/setsid
util-linux /usr/bin/setterm
util-linux /usr/bin/sfdisk
util-linux /usr/bin/su
util-linux /usr/bin/sulogin
util-linux /usr/bin/swaplabel
util-linux /usr/bin/swapoff
util-linux /usr/bin/swapon
util-linux /usr/bin/switch_root
util-linux /usr/bin/taskset
util-linux /usr/bin/tunelp
util-linux /usr/bin/uclampset
util-linux /usr/bin/ul
util-linux /usr/bin/umount
util-linux /usr/bin/uname26
util-linux /usr/bin/unshare
util-linux /usr/bin/utmpdump
util-linux /usr/bin/uuidd
util-linux /usr/bin/uuidgen
util-linux /usr/bin/uuidparse
util-linux /usr/bin/vigr
util-linux /usr/bin/vipw
util-linux /usr/bin/waitpid
util-linux /usr/bin/wall
util-linux /usr/bin/wdctl
util-linux /usr/bin/whereis
util-linux /usr/bin/wipefs
util-linux /usr/bin/write
util-linux /usr/bin/zramctl
```



fdisk

cfdisk

sfdisk



addpart

delpart

resizepart

partx



blkid

findfs

lsblk



blockdev

blkzone

blkpr



blkdiscard

fstrim



wipefs



mkfs

mkfs.bfs

mkfs.cramfs

mkfs.minix



fsck

fsck.cramfs

fsck.minix



fsfreeze



isosize



mount

umount

findmnt

mountpoint



losetup



mkswap

swaplabel

swapon

swapoff



zramctl



pivot_root

switch_root



eject



lscpu

chcpu



lsmem

chmem



lsirq

irqtop



chrt

ionice

renice

uclampset



taskset

coresched



choom



prlimit



waitpid



setsid

setpgid



kill



setarch

linux32

linux64

uname26



fincore

fadvise



fallocate



copyfilerange



exch



getino



enosys



unshare

nsenter

lsns



setpriv



runuser

su



lsfd



lslocks

flock



ipcmk

ipcrm

ipcs

lsipc



login

agetty

sulogin



nologin



chfn

chsh



newgrp



vipw

vigr



last

lastb

lastlog2



lslogins



wall

write

mesg



ctrlaltdel



dmesg



hwclock

rtcwake



lsclocks



rfkill



wdctl



ldattach



tunelp



readprofile



logger



setterm



mcookie



cal



col

colcrt

colrm

column

ul



more

pg



hexdump



rev



look



getopt



rename



hardlink



whereis



namei



script

scriptreplay

scriptlive



utmpdump



uuidgen

uuidd

uuidparse



pipesz



bits
