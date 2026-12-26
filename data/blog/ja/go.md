---
title: Go
genre: programming
---

## Basic Code

Go言語のコードの基本構成は、以下のようになります。

```go
goCopy code
package main

import "fmt"

func main() {
    // ここにコードを書く
}
```

1. **`package`**文は、コードがどのパッケージに属するかを示します。**`main`**パッケージは、実行可能なプログラムであることを示します。
2. **`import`**文は、他のパッケージから必要な機能をインポートするために使用されます。**`fmt`**パッケージは、標準出力や標準入力を扱うために使用される一般的なパッケージです。
3. 


1. **`func`**キーワードを使用して、関数を定義します。**`main()`**関数は、プログラムのエントリーポイントであり、プログラムが実行される際に最初に呼び出されます。
2. **`//`**または**`/* */`**を使用して、コメントを追加することができます。コメントは、コードの理解やドキュメンテーションのために役立ちます。
3. **`// ここにコードを書く`**のようにコメントが追加されている部分に、実際のコードを書きます。

以上が、Go言語のコードの基本構成です。

### import


importは、Go言語で他のパッケージを読み込むためのキーワードです。Goでは、標準パッケージやサードパーティのパッケージを使用するために、import文を使います。


例えば、fmtパッケージを読み込む場合、以下のように記述します。複数読み込む際は下のようにします。


```go
import "fmt"

import (
"fmt" 
"math"
)
```


import文によって読み込まれたパッケージは、パッケージ名をプレフィックスとして使用することで、そのパッケージに含まれる関数や変数などを呼び出すことができます。
例えば、fmtパッケージのPrintln関数を呼び出す場合は、以下のようにします。


```go
fmt.Println("Hello, world!")
```


訳：「fmt」パッケージの中の、PrintIn関数を使う


自作パッケージ

### start project

```shell
go mod init example/user/hello
```


```shell
go mod init github.com/spf13/cobra-example
```


```go
module example/user/hello
```


```go
package main

import "fmt"

func main() {
    fmt.Println("Hello, world.")
}
```


モジュールをインストールする。
`go instal`などのコマンドは、カレントディレクトリを含むモジュールの範囲内でしか適用されない。
外からやると、コマンドはエラーを吐くかも。


```shell
go install example/user/hello
```

1. builds the hello command
2. produces an executable binary
3. installs that binary as $HOME/go/bin/hello (or, under Windows, %USERPROFILE%\go\bin\hello.exe).

#### 環境変数


```shell
go env -w GOBIN=/somewhere/else/bin
```


```shell
go env -u GOBIN
```


```shell
export PATH=$PATH:$(dirname $(go list -f '{{.Target}}' .))
hello
```

- `dirname <filename>`はそのファイルが存在するディレクトリのパスを返す。
- `$(<cmd>)`はコマンドの実行結果を返す。
- go list -f '{{.Target}}' .


### GO


What is Package


Basic Code


GO基本的な制御構文


Goルーチン


Server


Synchronous Processing

### Synchronous Processing


同期処理(Synchronous Processing)とは、ある処理が完了するまで、次の処理を開始しない方式のことです。


つまり、1つの処理が終了するまで、次の処理に進むことができません。

- デメリット

    しかし、処理の進行が逐次的であるため、処理速度が遅くなる場合があります。また、ある処理が時間のかかる場合、他の処理が待ち状態になり、プログラム全体のパフォーマンスが低下する可能性があります。

- メリット

    同期処理は、処理の進行を制御しやすく、プログラムのデバッグや保守がしやすいという利点があります。


    同期処理では、処理の流れが一定の順序で進行するため、処理の制御が比較的簡単になります。


```python
def add(a, b):    print("start add")    result = a + b    print("end add")    return result
def main():    print("start main")    sum1 = add(1, 2)    sum2 = add(3, 4)    total = add(sum1, sum2)    print("total =", total)    print("end main")
main()
```


GOでは↓


```go
package main
import "fmt"
func add(a, b int) int {    fmt.Println("start add")    result := a + b    fmt.Println("end add")    return result}
func main() {    fmt.Println("start main")    sum1 := add(1, 2)    sum2 := add(3, 4)    total := add(sum1, sum2)    fmt.Println("total =", total)    fmt.Println("end main")}
```


add関数


main関数



### What is Package


Go言語では、コードをパッケージと呼ばれる単位で分割します。パッケージは、関連するコードをグループ化するために使用され、他のパッケージからインポートすることができます。Go言語のパッケージは、ファイルシステム上のディレクトリに相当し、パッケージ名はディレクトリ名と一致する必要があります。


**`package`**文は、Goファイルの先頭に置かれ、そのファイルが属するパッケージを定義します。パッケージ名は、そのファイルを含むディレクトリ名と一致する必要があります。例えば、以下のディレクトリ構造があるとします。


```plain text
goCopy code
myproject/
    main.go
    utils/
        string_utils.go
        file_utils.go
```


**`main.go`**ファイルでは、**`package main`**というパッケージ宣言をすることによって、**`main`**パッケージに所属することを示します。同様に、**`utils/string_utils.go`**ファイルでは、**`package utils`**というパッケージ宣言をすることによって、**`utils`**パッケージに所属することを示します。


パッケージは、関数、変数、定数、構造体、インターフェースなどの要素を含むことができます。他のパッケージからインポートされたパッケージの要素は、**`パッケージ名.要素名`**のようにしてアクセスされます。例えば、**`fmt`**パッケージから**`Println()`**関数を使用する場合、**`fmt.Println()`**のようにしてアクセスします。

## go.dev ドキュメントページの構成

go.dev (Go 公式サイト) のドキュメントページ一覧と各ページの役割メモ。

### `learn`

色んなページへのリンクが沢山貼ってある。チュートリアルやレファレンス、ドキュメントがかいつまんで貼ってある。

### misc

ブランドや商標の使い方について。

#### `go.env/misc`

#### play/

- play/p/Ztyu2FJaajl
- play/p/kuWTrY0pS4
- play/?v=gotip
- play/p/apNmfVwogK0?v=gotip
- play/p/_-OJV-rwMq

#### Tour


tour/


と打つと自動的に tour/welcomeに遷移する。


tour/list


5ステップへのリンクが同時に表示される。


tour/basics/3


tour/concurrency/1

### conduct

Goコミュニティでの振る舞い方についてまとめてあるページ。

### copyright

ライセンスが書いてあるページ。

`go.env`のサイトに書いてある内容は著作権で守られてるって話！

#### help

Goに関する情報収集や質疑応答ができるプラットフォームの紹介

### project

メモリシステム: Go言語には独自のメモリアクセス・メモリ管理システムがあります。そのため、この1ページを使って、それについて重点的に解説してあります。

#### Go project


Goは一つのOSSを作り上げていく一つのプロジェクト。


そのプロジェクトに参加する方法、貢献する方法が書かれている。

#### tos

##### Term of Service

> 
>
> The Go website (the “Website”) is hosted by Google. By using and/or visiting the Website, you consent to be bound by Google’s general Terms of Service and Google’s general Privacy Policy.
>
>

GoのサイトはGoogleによってホスティングされているので、


サイトを見る時はGoogleのプライバシーポリシーに合意しているとみなされる、と書いてあります。

### ref

(リファレンス)

### Doc

- doc/install
- doc/install/source

---

- doc/code

---

- doc/comment

---

doc/articles/
doc/articles/wiki/part1.go
doc/articles/wiki/part2.go
doc/articles/wiki/part3.go
doc/articles/wiki/final.go
doc/articles/wiki/
doc/articles/go_command
doc/articles/race_detector

---

doc/editors
doc/toolchain
doc/godebug
doc/gccgo_contribute

---

doc/diagnostics

---

doc/gc-guide

---

doc/build-cover

---

doc/pgo
doc/cmd
doc/gdb
doc/asm
doc/faq

---

doc/contribute

---

#### doc/tutorial/[]

- call-module-code

- handle-errors

- random-greeting

- greetings-multiple-people

- add-a-test

- compile-install

- workspaces

- web-service-gin

- generics

- database-access

- fuzz

- getting-started

- create-module

- govulncheck

- govulncheck-ide

---

doc/database/
doc/database/open-handle
doc/database/change-data
doc/database/querying
doc/database/prepared-statements
doc/database/execute-transactions
doc/database/cancel-operations
doc/database/manage-connections
doc/database/sql-injection

---

doc/modules/developing
doc/modules/release-workflow
doc/modules/managing-source
doc/modules/layout
doc/modules/major-version
doc/modules/publishing
doc/modules/version-numbers
doc/modules/gomod-ref
doc/modules/managing-dependencies

---

#### doc/codewalk/[]

- functions

- markov

- sharemem

?fileprint=/doc%2fcodewalk%2fpig.go&amp;lo=0&amp;hi=0

?fileprint=/doc%2fcodewalk%2fpig.go&amp;lo=17&amp;hi=21

?fileprint=/doc%2fcodewalk%2fpig.go&amp;lo=23&amp;hi=24

?fileprint=/doc%2fcodewalk%2fpig.go&amp;lo=26&amp;hi=41

?fileprint=/doc%2fcodewalk%2fpig.go&amp;lo=43&amp;hi=44

?fileprint=/doc%2fcodewalk%2fpig.go&amp;lo=48&amp;hi=53

?fileprint=/doc%2fcodewalk%2fpig.go&amp;lo=56&amp;hi=70

?fileprint=/doc%2fcodewalk%2fpig.go&amp;lo=72&amp;hi=89

?fileprint=/doc%2fcodewalk%2fpig.go&amp;lo=91&amp;hi=94

?fileprint=/doc%2fcodewalk%2fpig.go&amp;lo=110&amp;hi=121
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=6&amp;hi=44
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=77&amp;hi=77
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=76&amp;hi=79
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=82&amp;hi=84
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=60&amp;hi=60
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=63&amp;hi=65
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=88&amp;hi=100
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=89&amp;hi=89
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=90&amp;hi=90
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=92&amp;hi=95
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=96&amp;hi=97
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=98&amp;hi=98
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=68&amp;hi=71
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=103&amp;hi=116
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=107&amp;hi=110
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=111&amp;hi=113
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=115&amp;hi=115
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=119&amp;hi=121
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=123&amp;hi=124
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=126&amp;hi=127
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=128&amp;hi=129
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&amp;lo=0&amp;hi=0
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=0&amp;hi=0
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=26&amp;hi=30
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=60&amp;hi=64
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=86&amp;hi=92
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=66&amp;hi=77
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=94&amp;hi=116
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=95&amp;hi=96
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=98&amp;hi=99
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=101&amp;hi=104
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=106&amp;hi=111
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=113&amp;hi=115
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=79&amp;hi=84
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=32&amp;hi=50
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=36&amp;hi=36
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=37&amp;hi=37
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=38&amp;hi=38
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&amp;lo=39&amp;hi=48

---

#### doc/security/[]

- doc/security/

- doc/security/best-practices

- doc/security/vuln/

- doc/security/vuln/editor

- doc/security/vuln/database

- doc/security/policy

- doc/security/fuzz/

- doc/security/vuln/cna

doc/go1.24
doc/go1.23
doc/go1.22
doc/go1.21
doc/go1.20
doc/go1.19
doc/go1.18
doc/go1.17_spec
doc/go1.17
doc/go1.16
doc/go1.15
doc/go1.14
doc/go1.13
doc/go1.12
doc/go1.11
doc/go1.10
doc/go1.9
doc/go1.8
doc/go1.7
doc/go1.6
doc/go1.5
doc/go1.4
doc/go1.3
doc/go1.2
doc/go1.1
doc/go1
doc/go1compat

---

doc/devel/weekly
doc/devel/pre_go1
doc/manage-install

---

doc/effective_go
doc/
doc/devel/release

### レファレンス

プログラミングの仕様書におけるレファレンスとは、すぐに欲しい情報が出てくる資料のこと。

`go.dev/ref`というページは`404`を返すので注意。

#### `ref/spec`: Go言語自体の仕様書

https://go.dev/ref/spec
> The Go Programming Language Specification

#### `ref/mod`: 

https://go.dev/ref/mod
> Go Modules Reference

#### `ref/mem`: メモリーモデル

Go言語は、goroutineという仕組みを使ってメモリへのアクセスを制御する仕組みのこと。

https://go.dev/ref/mem
> The Go Memory Model

### Solutions

#### Why Go

##### Case Studies

Common problems companies solve with Go.

##### Use Cases

Stories about how and why companies use Go.

##### Security Policy

How Go can help keep you secure by default.

- solutions/
- solutions/case-studies
- solutions/use-cases
- solutions/paypal
- solutions/americanexpress
- solutions/mercadolibre
- solutions/cloud
- solutions/clis
- solutions/webdev
- solutions/devops
- solutions/google/
- solutions/google/coredata
- solutions/google/chrome
- solutions/google/firebase
- solutions/google/sitereliability

### Blog


ブログが上から順に書いてある。


blog/
blog/waza-talk
blog/cgo
blog/pprof
blog/race-detector
blog/json-rpc
blog/declaration-syntax
blog/defer-panic-and-recover
blog/concurrency-timeouts
blog/slices-intro
blog/gif-decoder
blog/error-handling-and-go
blog/json
blog/gob
blog/laws-of-reflection
blog/image
blog/image-draw
blog/using-go-modules
blog/migrating-to-go-modules
blog/publishing-go-modules
blog/v2-go-modules
blog/module-compatibility
blog/wasmexport
blog/go1.24
blog/survey2024-h2-results
blog/protobuf-opaque
blog/15years
blog/alias-names
blog/llmpowered
blog/survey2024-h2
blog/gotelemetry
blog/unique
blog/all
blog/playground
blog/go-brand
blog/open-source
blog/vuln
blog/gopher
blog/errors-are-values
blog/constants
blog/codelab-share
blog/why-generics
blog/ismmkeynote
blog/go15gc
blog/generate
play/p/VSQJN8xkkf-?v=gotip
blog/cover
blog/context
blog/appengine
blog/new-talk-and-tutorials
blog/protobuf
blog/io2010
blog/bossie
blog/smarttwitter
blog/playground-intro
blog/1year
blog/external-libraries
blog/io2011
blog/appengine-ga
blog/functions-codewalk
blog/stable-releases
blog/godoc
blog/sydney-gtug
blog/tour
blog/versioning-proposal
blog/debug-opt
blog/go-developer-network
blog/module-mirror-launch
blog/contributors-summit-2019
blog/go1.13-errors
blog/go1.13
blog/10years
blog/go1.15
blog/generics-next-step
blog/fuzz-beta
blog/strings
blog/first-go-program
blog/io2013-talks-cloud
blog/gofmt
blog/appengine-gopath

### doc/codewalk/[]

- functions
- markov
- sharemem

?fileprint=/doc%2fcodewalk%2fpig.go&lo=0&hi=0


?fileprint=/doc%2fcodewalk%2fpig.go&lo=17&hi=21


?fileprint=/doc%2fcodewalk%2fpig.go&lo=23&hi=24


?fileprint=/doc%2fcodewalk%2fpig.go&lo=26&hi=41


?fileprint=/doc%2fcodewalk%2fpig.go&lo=43&hi=44


?fileprint=/doc%2fcodewalk%2fpig.go&lo=48&hi=53


?fileprint=/doc%2fcodewalk%2fpig.go&lo=56&hi=70


?fileprint=/doc%2fcodewalk%2fpig.go&lo=72&hi=89


?fileprint=/doc%2fcodewalk%2fpig.go&lo=91&hi=94


?fileprint=/doc%2fcodewalk%2fpig.go&lo=110&hi=121
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=6&hi=44
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=77&hi=77
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=76&hi=79
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=82&hi=84
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=60&hi=60
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=63&hi=65
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=88&hi=100
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=89&hi=89
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=90&hi=90
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=92&hi=95
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=96&hi=97
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=98&hi=98
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=68&hi=71
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=103&hi=116
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=107&hi=110
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=111&hi=113
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=115&hi=115
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=119&hi=121
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=123&hi=124
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=126&hi=127
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=128&hi=129
doc/codewalk/?fileprint=/doc%2fcodewalk%2fmarkov.go&lo=0&hi=0
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=0&hi=0
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=26&hi=30
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=60&hi=64
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=86&hi=92
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=66&hi=77
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=94&hi=116
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=95&hi=96
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=98&hi=99
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=101&hi=104
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=106&hi=111
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=113&hi=115
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=79&hi=84
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=32&hi=50
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=36&hi=36
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=37&hi=37
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=38&hi=38
doc/codewalk/?fileprint=/doc%2fcodewalk%2furlpoll.go&lo=39&hi=48

### Src


src/


src/runtime/
src/runtime/runtime-gdb.py
src/runtime/cgocall.go


src/cmd/link/internal/ld/dwarf.go
src/encoding/json/encode.go
src/encoding/gob/doc.go
src/fmt/fmt_test.go
src/archive/
src/arena/
src/bufio/
src/builtin/
src/bytes/
src/cmd/
src/cmp/
src/compress/
src/container/
src/context/
src/crypto/
src/database/
src/debug/
src/embed/
src/encoding/
src/errors/
src/expvar/
src/flag/
src/fmt/
src/go/
src/hash/
src/html/
src/image/
src/index/
src/internal/
src/io/
src/iter/
src/log/
src/maps/
src/math/
src/mime/
src/net/
src/os/
src/path/
src/plugin/
src/reflect/
src/regexp/
src/slices/
src/sort/
src/strconv/
src/strings/
src/structs/
src/sync/
src/syscall/
src/testdata/
src/testing/
src/text/
src/time/
src/unicode/
src/unique/
src/unsafe/
src/vendor/
src/weak/
src/default.tmpl
src/Make.dist
src/README.vendor
src/all.bash
src/all.rc
src/bootstrap.bash
src/buildall.bash
src/clean.bash
src/clean.rc
src/cmp.bash
src/go.mod
src/go.sum
src/make.bash
src/make.rc
src/race.bash
src/run.bash
src/run.rc


### talk

### Go talks


talks/
talks/2009/
talks/2010/
talks/2011/
talks/2012/
talks/2013/
talks/2013/go-sreops.slide
talks/2014/
talks/2015/
talks/2016/
talks/2017/
talks/2019/
talks/2012/waza.slide
talks/2012/concurrency.slide
talks/2012/splash.article
talks/2015/gogo.slide
talks/static/



### Wiki


wiki/
wiki/Conferences
wiki/Learn
wiki/NonEnglish
wiki/GoUserGroups
wiki/LoopvarExperiment
wiki/MinorReleases
wiki/Fuzzing-trophy-case
wiki/IDEsAndTextEditorPlugins
wiki/CoreDumpDebugging
wiki/All
wiki/Questions
wiki/ExperienceReports
wiki/GoTalks
wiki/PGO-Tools
wiki/CodeReview
wiki/Go-Release-Cycle
wiki/Gardening
wiki/GerritBot
wiki/SQLDrivers
wiki/GoUsers
wiki/SuccessStories

## Server

```go
package main
import (    "fmt"    "net/http")
func handler(w http.ResponseWriter, r *http.Request) {    fmt.Fprintf(w, "Hello, %s!", r.URL.Path[1:])}
func main() {    http.HandleFunc("/", handler)    http.ListenAndServe(":8080", nil)}
```

HTTPリクエストを受け取って、HTTPレスポンスを返すサーバを簡単に実装することができます。

上記のコードは、http.HandleFunc関数でルートパス"/"に対するリクエストをhandler関数で処理するように設定しています。

handler関数では、fmt.Fprintf関数を使ってHTTPレスポンスのボディに"Hello, [リクエストURL]"というメッセージを返しています。

最後に、http.ListenAndServe関数でポート番号8080でサーバを起動しています

上記のコードを実行すると、ターミナルでgo run main.goなどとコマンドを実行し、ブラウザでhttp://localhost:8080/[名前]にアクセスすると、"Hello, [名前]!"というメッセージが表示されます。
