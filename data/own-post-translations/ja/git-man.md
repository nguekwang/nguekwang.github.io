---
title: git(1) マニュアルページ
---

----
----
----
----
----
----




書式
     git [-v | --version] [-h | --help] [-C <path>] [-c <name>=<value>]
         [--exec-path[=<path>]] [--html-path] [--man-path] [--info-path]
         [-p | --paginate | -P | --no-pager] [--no-replace-objects] [--no-lazy-fetch]
         [--no-optional-locks] [--no-advice] [--bare] [--git-dir=<path>]
         [--work-tree=<path>] [--namespace=<name>] [--config-env=<name>=<envvar>]
         <command> [<args>]



オプション
     -v, --version
         git プログラムの由来である Git スイートのバージョンを表示する。

         このオプションは内部的に git version ... に変換され、git-version(1) コマンドと同じオプションを受け付ける。--help
         も指定された場合は、--version よりも --help が優先される。

     -h, --help
         書式と、最もよく使われるコマンドの一覧を表示する。オプション --all または -a が指定された場合は、利用可能なすべてのコマンドを
         表示する。Git コマンドの名前が指定された場合、このオプションはそのコマンドのマニュアルページを表示する。

         マニュアルページの表示方法を制御するためのその他のオプションも利用できる。git --help ... は内部的に git help ... に
         変換されるため、詳細は git-help(1) を参照のこと。

     -C <path>
         git が現在の作業ディレクトリではなく <path> で起動されたかのように実行する。複数の -C オプションが指定された場合、
         後続の絶対パスでない -C <path> はそれぞれ直前の -C <path> からの相対パスとして解釈される。<path> が存在するが空である
         場合（例：-C ""）、現在の作業ディレクトリは変更されない。

         このオプションは、--git-dir や --work-tree のようにパス名を受け取るオプションに影響を与え、それらのパス名は -C オプション
         によって決まる作業ディレクトリからの相対パスとして解釈される。例えば、次の呼び出しは等価である。

             git --git-dir=a.git --work-tree=b -C c status
             git --git-dir=c/a.git --work-tree=c/b status

     -c <name>=<value>
         設定パラメータをコマンドに渡す。指定された値は設定ファイルの値を上書きする。<name> は git config で列挙されるのと同じ
         形式（サブキーをドットで区切る）で指定することが想定されている。

         git -c foo.bar ... のように = を省略することも可能であり、その場合 foo.bar は真偽値 true に設定される（設定ファイル
         における [foo]bar と同様である）。等号を含めつつ値を空にした場合（git -c foo.bar= ... など）、foo.bar は空文字列に
         設定され、git config --type=bool はこれを false に変換する。

     --config-env=<name>=<envvar>
         -c <name>=<value> と同様に設定変数 <name> に値を与えるが、<envvar> は値の取得元となる環境変数の名前である。-c と
         異なり、値を直接空文字列に設定する短縮形はなく、代わりに環境変数自体を空文字列に設定する必要がある。<envvar> が環境に
         存在しない場合はエラーとなる。等号を含む <name> との曖昧さを避けるため、<envvar> に等号を含めることはできない。

         これは、一時的な設定オプションを git に渡したいが、他のプロセスがコマンドライン（例：/proc/self/cmdline）を読み取れる
         一方で環境（例：/proc/self/environ）は読み取れないオペレーティングシステム上でそれを行う場合に有用である。この挙動は
         Linux ではデフォルトであるが、使用しているシステムではそうでない場合がある。

         これは、機密情報が値の一部となる http.extraHeader のような変数についてはセキュリティを高める可能性があるが、機密情報が
         キーの一部となりうる url.<base>.insteadOf などについてはその限りではない点に注意すること。

     --exec-path[=<path>]
         Git のコアプログラムがインストールされている場所へのパス。これは環境変数 GIT_EXEC_PATH を設定することによっても制御
         できる。パスが指定されない場合、git は現在の設定を表示して終了する。

     --html-path
         Git の HTML 文書がインストールされているパスを、末尾のスラッシュなしで表示して終了する。

     --man-path
         このバージョンの Git のマニュアルページの manpath（man(1) を参照）を表示して終了する。

     --info-path
         このバージョンの Git を説明する Info ファイルがインストールされているパスを表示して終了する。

     -p, --paginate
         標準出力が端末である場合、すべての出力を less（設定されていれば $PAGER）にパイプする。これは pager.<cmd> 設定
         オプションを上書きする（後述の「設定の仕組み」の節を参照）。

     -P, --no-pager
         Git の出力をページャにパイプしない。

     --git-dir=<path>
         リポジトリ（「.git」ディレクトリ）へのパスを設定する。これは環境変数 GIT_DIR を設定することによっても制御できる。
         絶対パスでも、現在の作業ディレクトリからの相対パスでもよい。

         このオプション（または環境変数 GIT_DIR）を用いて「.git」ディレクトリの場所を指定すると、「.git」サブディレクトリを持つ
         ディレクトリを探すリポジトリ探索（リポジトリと作業ツリーの最上位はこの方法で発見される）が無効になり、現在位置が作業ツリー
         の最上位であると Git に伝えることになる。作業ツリーの最上位ディレクトリにいない場合は、--work-tree=<path> オプション
         （または環境変数 GIT_WORK_TREE）を用いて、作業ツリーの最上位がどこであるかを Git に伝える必要がある。

         git が <path> で起動されたかのように実行したいだけであれば、git -C <path> を使用すること。

     --work-tree=<path>
         作業ツリーへのパスを設定する。絶対パスでも、現在の作業ディレクトリからの相対パスでもよい。これは環境変数 GIT_WORK_TREE
         および設定変数 core.worktree を設定することによっても制御できる（より詳しい議論については git-config(1) の
         core.worktree を参照）。

     --namespace=<path>
         Git の名前空間を設定する。詳細は gitnamespaces(7) を参照。環境変数 GIT_NAMESPACE を設定することと等価である。

     --bare
         リポジトリをベアリポジトリとして扱う。GIT_DIR 環境が設定されていない場合は、現在の作業ディレクトリに設定される。

     --no-replace-objects
         置換参照を用いて Git オブジェクトを置き換えることをしない。これは環境変数 GIT_NO_REPLACE_OBJECTS を任意の値で
         export することと等価である。詳細は git-replace(1) を参照。

     --no-lazy-fetch
         欠落しているオブジェクトを promisor リモートから必要に応じて取得しない。オブジェクトがローカルで利用可能かどうかを確認
         するために git cat-file -e <object> と併用すると有用である。これは環境変数 GIT_NO_LAZY_FETCH を 1 に設定することと
         等価である。

     --no-optional-locks
         ロックを必要とする任意の操作を実行しない。これは GIT_OPTIONAL_LOCKS を 0 に設定することと等価である。

     --no-advice
         すべての助言ヒントの表示を無効にする。

     --literal-pathspecs
         pathspec を文字どおりに扱う（すなわち、グロブも pathspec マジックも用いない）。これは環境変数 GIT_LITERAL_PATHSPECS を
         1 に設定することと等価である。

     --glob-pathspecs
         すべての pathspec に「glob」マジックを追加する。これは環境変数 GIT_GLOB_PATHSPECS を 1 に設定することと等価である。
         個々の pathspec でグロブを無効にするには、pathspec マジック「:(literal)」を用いればよい。

     --noglob-pathspecs
         すべての pathspec に「literal」マジックを追加する。これは環境変数 GIT_NOGLOB_PATHSPECS を 1 に設定することと等価で
         ある。個々の pathspec でグロブを有効にするには、pathspec マジック「:(glob)」を用いればよい。

     --icase-pathspecs
         すべての pathspec に「icase」マジックを追加する。これは環境変数 GIT_ICASE_PATHSPECS を 1 に設定することと等価である。

     --list-cmds=<group>[,<group>...]
         コマンドをグループごとに一覧表示する。これは内部的・実験的なオプションであり、将来変更または削除される可能性がある。
         サポートされているグループは次のとおりである：builtins、parseopt（parse-options を使用する組み込みコマンド）、
         deprecated（非推奨の組み込みコマンド）、main（libexec ディレクトリ内のすべてのコマンド）、others（$PATH 内にある
         git- 接頭辞を持つその他すべてのコマンド）、list-<category>（command-list.txt のカテゴリを参照）、nohelpers（ヘルパー
         コマンドを除外する）、alias および config（設定変数 completion.commands からコマンド一覧を取得する）。

     --attr-source=<tree-ish>
         gitattributes を作業ツリーではなく <tree-ish> から読み込む。gitattributes(5) を参照。これは環境変数
         GIT_ATTR_SOURCE を設定することと等価である。

Git コマンド
     本書では Git を以下に分類する。
**高レベル（「磁器」）コマンド**
**低レベル（「配管」）コマンド**

コマンドエイリアスの定義については、git-config(1) を参照し、alias.* の説明を確認すること。
     独自の「git」サブコマンドをインストールするには、本マニュアルの環境変数 PATH の説明を参照のこと。

<details markdown='1'><summary><h2>高レベルコマンド（磁器）</h2></summary>
     磁器コマンドを、主要コマンドといくつかの補助的なユーザーユーティリティとに分ける。

   主要な磁器コマンド
     git-add(1)
         ファイルの内容をインデックスに追加する。

     git-am(1)
         メールボックスから一連のパッチを適用する。

     git-archive(1)
         指定されたツリーからファイルのアーカイブを作成する。

     git-backfill(1)
         部分クローンにおいて欠落しているオブジェクトをダウンロードする。

     git-bisect(1)
         二分探索を用いて、バグを混入させたコミットを特定する。

     git-branch(1)
         ブランチを一覧表示、作成または削除する。

     git-bundle(1)
         アーカイブによってオブジェクトおよび参照を移動する。

     git-checkout(1)
         ブランチを切り替える、または作業ツリーのファイルを復元する。

     git-cherry-pick(1)
         既存のいくつかのコミットによって導入された変更を適用する。

     git-citool(1)
         git-commit のグラフィカルな代替手段。

     git-clean(1)
         追跡されていないファイルを作業ツリーから削除する。

     git-clone(1)
         リポジトリを新しいディレクトリにクローンする。

     git-commit(1)
         変更をリポジトリに記録する。

     git-describe(1)
         利用可能な参照に基づいて、オブジェクトに人間が読める名前を付ける。

     git-diff(1)
         コミット間、コミットと作業ツリー間などの変更を表示する。

     git-fetch(1)
         別のリポジトリからオブジェクトおよび参照をダウンロードする。

     git-format-patch(1)
         電子メールで送付するためのパッチを準備する。

     git-gc(1)
         不要なファイルを整理し、ローカルリポジトリを最適化する。

     git-grep(1)
         パターンに一致する行を表示する。

     git-gui(1)
         Git のための移植性の高いグラフィカルインターフェース。

     git-history(1)
         実験的：履歴を書き換える。

     git-init(1)
         空の Git リポジトリを作成する、または既存のリポジトリを再初期化する。

     git-log(1)
         コミットログを表示する。

     git-maintenance(1)
         Git リポジトリのデータを最適化するためのタスクを実行する。

     git-merge(1)
         2 つ以上の開発履歴を統合する。

     git-mv(1)
         ファイル、ディレクトリまたはシンボリックリンクを移動または名前変更する。

     git-notes(1)
         オブジェクトのノートを追加または確認する。

     git-pull(1)
         別のリポジトリまたはローカルブランチから取得し、統合する。

     git-push(1)
         関連するオブジェクトとともにリモートの参照を更新する。

     git-range-diff(1)
         2 つのコミット範囲（例：ブランチの 2 つのバージョン）を比較する。

     git-rebase(1)
         別のベースの先端の上にコミットを再適用する。

     git-reset(1)
         HEAD またはインデックスを既知の状態に設定する。

     git-restore(1)
         作業ツリーのファイルを復元する。

     git-revert(1)
         既存のいくつかのコミットを取り消す。

     git-rm(1)
         作業ツリーおよびインデックスからファイルを削除する。

     git-shortlog(1)
         git log の出力を要約する。

     git-show(1)
         各種のオブジェクトを表示する。

     git-sparse-checkout(1)
         作業ツリーを追跡対象ファイルの一部に絞り込む。

     git-stash(1)
         変更のある作業ディレクトリの変更を退避させる。

     git-status(1)
         作業ツリーの状態を表示する。

     git-submodule(1)
         サブモジュールを初期化、更新または確認する。

     git-switch(1)
         ブランチを切り替える。

     git-tag(1)
         タグを作成、一覧表示、削除または検証する。

     git-worktree(1)
         複数の作業ツリーを管理する。

     gitk(1)
         Git リポジトリブラウザ。

     scalar(1)
         大規模な Git リポジトリを管理するためのツール。

   補助コマンド
     操作系：

     git-config(1)
         リポジトリまたはグローバルのオプションを取得・設定する。

     git-fast-export(1)
         Git データのエクスポーター。

     git-fast-import(1)
         高速な Git データインポーターのためのバックエンド。

     git-filter-branch(1)
         ブランチを書き換える。

     git-mergetool(1)
         マージ競合を解決するためにマージ競合解決ツールを実行する。

     git-pack-refs(1)
         効率的なリポジトリアクセスのためにヘッドおよびタグをパックする。

     git-prune(1)
         到達不能なすべてのオブジェクトをオブジェクトデータベースから削除する。

     git-reflog(1)
         reflog 情報を管理する。

     git-refs(1)
         参照への低レベルアクセス。

     git-remote(1)
         追跡対象リポジトリの集合を管理する。

     git-repack(1)
         リポジトリ内のパックされていないオブジェクトをパックする。

     git-replace(1)
         オブジェクトを置き換えるための参照を作成、一覧表示、削除する。

     照会系：

     git-annotate(1)
         ファイルの各行にコミット情報で注釈を付ける。

     git-blame(1)
         ファイルの各行を最後に変更したリビジョンと作成者を表示する。

     git-bugreport(1)
         ユーザーがバグ報告を提出するための情報を収集する。

     git-count-objects(1)
         パックされていないオブジェクトの数とそのディスク使用量を数える。

     git-diagnose(1)
         診断情報の zip アーカイブを生成する。

     git-difftool(1)
         一般的な差分ツールを用いて変更を表示する。

     git-fsck(1)
         データベース内のオブジェクトの接続性と妥当性を検証する。

     git-help(1)
         Git に関するヘルプ情報を表示する。

     git-instaweb(1)
         作業中のリポジトリを gitweb で即座に閲覧する。

     git-merge-tree(1)
         インデックスや作業ツリーに触れずにマージを実行する。

     git-rerere(1)
         競合したマージについて記録された解決を再利用する。

     git-show-branch(1)
         ブランチとそのコミットを表示する。

     git-verify-commit(1)
         コミットの GPG 署名を検査する。

     git-verify-tag(1)
         タグの GPG 署名を検査する。

     git-version(1)
         Git のバージョン情報を表示する。

     git-whatchanged(1)
         各コミットが導入した差分とともにログを表示する。

     gitweb(1)
         Git のウェブインターフェース（Git リポジトリのウェブフロントエンド）。

   他者との連携
     これらのコマンドは、外部の SCM と連携したり、電子メールによるパッチを介して他者とやり取りしたりするためのものである。

     git-archimport(1)
         GNU Arch リポジトリを Git にインポートする。

     git-cvsexportcommit(1)
         単一のコミットを CVS のチェックアウトにエクスポートする。

     git-cvsimport(1)
         皆が嫌ってやまない別の SCM からデータを救出する。

     git-cvsserver(1)
         Git のための CVS サーバーエミュレーター。

     git-imap-send(1)
         標準入力から一連のパッチを IMAP フォルダに送信する。

     git-p4(1)
         Perforce リポジトリからインポートし、またこれに提出する。

     git-quiltimport(1)
         quilt のパッチセットを現在のブランチに適用する。

     git-request-pull(1)
         保留中の変更の要約を生成する。

     git-send-email(1)
         一連のパッチを電子メールとして送信する。

     git-svn(1)
         Subversion リポジトリと Git との間の双方向操作。

   reset、restore および revert
     名前の似た 3 つのコマンド、git reset、git restore および git revert がある。

     •   git-revert(1) は、他のコミットによる変更を取り消す新しいコミットを作成するためのものである。

     •   git-restore(1) は、インデックスまたは別のコミットから作業ツリー内のファイルを復元するためのものである。このコマンドは
         ブランチを更新しない。このコマンドは、別のコミットからインデックス内のファイルを復元するためにも使用できる。

     •   git-reset(1) は、ブランチを更新するためのものであり、ブランチにコミットを追加または削除するために先端を移動する。この
         操作はコミット履歴を変更する。

         git reset はインデックスを復元するためにも使用でき、この点で git restore と重複する。
</details>

## 低レベルコマンド（配管）
     Git は独自の磁器層を備えているが、その低レベルコマンドは代替となる磁器の開発を支えるのに十分なものである。そのような磁器の開発者は、まず git-update-index(1) と git-read-tree(1) について読むところから始めるとよい。

     これらの低レベルコマンドのインターフェース（入力、出力、オプションの集合および意味論）は、磁器レベルのコマンドよりもはるかに
     安定していることが意図されている。これらのコマンドは主にスクリプトでの使用を目的としているためである。一方、磁器コマンドの
     インターフェースは、エンドユーザーの体験を向上させるために変更されることがある。

     以下の説明では、低レベルコマンドを次のように分類する。
1. オブジェクトを操作するコマンド（リポジトリ、インデックスおよび作業ツリー内）
2. オブジェクトを照会・比較するコマンド
3. リポジトリ間でオブジェクトおよび参照を移動するコマンド

### 1 操作コマンド
     git-apply(1)
         パッチをファイルおよび／またはインデックスに適用する。

     git-checkout-index(1)
         インデックスから作業ツリーにファイルをコピーする。

     git-commit-graph(1)
         Git の commit-graph ファイルを書き込み、検証する。

     git-commit-tree(1)
         新しいコミットオブジェクトを作成する。

     git-hash-object(1)
         オブジェクト ID を計算し、任意でファイルからオブジェクトを作成する。

     git-index-pack(1)
         既存のパックアーカイブに対するパックインデックスファイルを構築する。

     git-merge-file(1)
         3 方向のファイルマージを実行する。

     git-merge-index(1)
         マージが必要なファイルに対してマージを実行する。

     git-mktag(1)
         追加の検証を伴ってタグオブジェクトを作成する。

     git-mktree(1)
         ls-tree 形式のテキストからツリーオブジェクトを構築する。

     git-multi-pack-index(1)
         マルチパックインデックスを書き込み、検証する。

     git-pack-objects(1)
         オブジェクトのパックアーカイブを作成する。

     git-prune-packed(1)
         すでにパックファイルに含まれている余分なオブジェクトを削除する。

     git-read-tree(1)
         ツリー情報をインデックスに読み込む。

     git-replay(1)
         実験的：新しいベースの上でコミットを再生する。ベアリポジトリでも動作する。

     git-symbolic-ref(1)
         シンボリック参照を読み取り、変更、削除する。

     git-unpack-objects(1)
         パックアーカイブからオブジェクトを展開する。

     git-update-index(1)
         作業ツリー内のファイルの内容をインデックスに登録する。

     git-update-ref(1)
         参照に格納されたオブジェクト名を安全に更新する。

     git-write-tree(1)
         現在のインデックスからツリーオブジェクトを作成する。

### 2 照会コマンド
     git-cat-file(1)
         リポジトリオブジェクトの内容または詳細を提供する。

     git-cherry(1)
         上流にまだ適用されていないコミットを見つける。

     git-diff-files(1)
         作業ツリーとインデックスのファイルを比較する。

     git-diff-index(1)
         ツリーを作業ツリーまたはインデックスと比較する。

     git-diff-pairs(1)
         与えられた blob の組の内容とモードを比較する。

     git-diff-tree(1)
         2 つのツリーオブジェクトを通じて見つかった blob の内容とモードを比較する。

     git-for-each-ref(1)
         各参照に関する情報を出力する。

     git-for-each-repo(1)
         リポジトリの一覧に対して Git コマンドを実行する。

     git-format-rev(1)
         実験的：必要に応じてリビジョンを整形する。

     git-get-tar-commit-id(1)
         git-archive を用いて作成されたアーカイブからコミット ID を抽出する。

     git-last-modified(1)
         実験的：ファイルが最後に変更された時期を表示する。

     git-ls-files(1)
         インデックスおよび作業ツリー内のファイルに関する情報を表示する。

     git-ls-remote(1)
         リモートリポジトリ内の参照を一覧表示する。

     git-ls-tree(1)
         ツリーオブジェクトの内容を一覧表示する。

     git-merge-base(1)
         マージのためにできるだけ良い共通祖先を見つける。

     git-name-rev(1)
         与えられたリビジョンのシンボリック名を見つける。

     git-pack-redundant(1)
         冗長なパックファイルを見つける。

     git-repo(1)
         リポジトリに関する情報を取得する。

     git-rev-list(1)
         コミットオブジェクトを時系列の逆順に一覧表示する。

     git-rev-parse(1)
         パラメータを抽出し、加工する。

     git-show-index(1)
         パックアーカイブのインデックスを表示する。

     git-show-ref(1)
         ローカルリポジトリ内の参照を一覧表示する。

     git-unpack-file(1)
         blob の内容を含む一時ファイルを作成する。

     git-var(1)
         Git の論理変数を表示する。

     git-verify-pack(1)
         パックされた Git アーカイブファイルを検証する。

     一般に、照会コマンドは作業ツリー内のファイルに触れない。

### 3 リポジトリの同期
     git-daemon(1)
         Git リポジトリのための非常に簡素なサーバー。

     git-fetch-pack(1)
         別のリポジトリから欠落しているオブジェクトを受信する。

     git-http-backend(1)
         HTTP 上の Git のサーバー側実装。

     git-send-pack(1)
         Git プロトコルを介して別のリポジトリにオブジェクトをプッシュする。

     git-update-server-info(1)
         dumb サーバーを支援するための補助情報ファイルを更新する。

     以下は上記のコマンドが使用するヘルパーコマンドであり、エンドユーザーが通常これらを直接使用することはない。

     git-http-fetch(1)
         HTTP を介してリモート Git リポジトリからダウンロードする。

     git-http-push(1)
         HTTP/DAV を介して別のリポジトリにオブジェクトをプッシュする。

     git-receive-pack(1)
         リポジトリにプッシュされたものを受信する。

     git-shell(1)
         Git 専用の SSH アクセスのための制限付きログインシェル。

     git-upload-archive(1)
         git-archive にアーカイブを送り返す。

     git-upload-pack(1)
         パックしたオブジェクトを git-fetch-pack に送り返す。

   内部ヘルパーコマンド
     これらは他のコマンドが使用する内部ヘルパーコマンドであり、エンドユーザーが通常これらを直接使用することはない。

     git-check-attr(1)
         gitattributes の情報を表示する。

     git-check-ignore(1)
         gitignore／除外ファイルをデバッグする。

     git-check-mailmap(1)
         連絡先の正規の名前と電子メールアドレスを表示する。

     git-check-ref-format(1)
         参照名が適切な形式であることを確認する。

     git-column(1)
         データを列形式で表示する。

     git-credential(1)
         ユーザーの認証情報を取得・保存する。

     git-credential-cache(1)
         パスワードを一時的にメモリに保存するためのヘルパー。

     git-credential-store(1)
         認証情報をディスクに保存するためのヘルパー。

     git-fmt-merge-msg(1)
         マージコミットのメッセージを生成する。

     git-hook(1)
         Git フックを実行する。

     git-interpret-trailers(1)
         コミットメッセージ内の構造化情報を追加または解析する。

     git-mailinfo(1)
         単一の電子メールメッセージからパッチと作成者情報を抽出する。

     git-mailsplit(1)
         簡易な UNIX mbox 分割プログラム。

     git-merge-one-file(1)
         git-merge-index とともに使用する標準ヘルパープログラム。

     git-patch-id(1)
         パッチの一意な ID を計算する。

     git-sh-i18n(1)
         シェルスクリプト用の Git の i18n セットアップコード。

     git-sh-setup(1)
         共通の Git シェルスクリプトセットアップコード。

     git-stripspace(1)
         不要な空白を削除する。

     git-url-parse(1)
         git の URL の構成要素を解析し、抽出する。

ガイド
     以下の文書ページは、Git の概念に関するガイドである。

     gitcore-tutorial(7)
         開発者向けの Git コアチュートリアル。

     gitcredentials(7)
         Git にユーザー名とパスワードを提供する。

     gitcvs-migration(7)
         CVS ユーザーのための Git。

     gitdiffcore(7)
         diff 出力の調整。

     giteveryday(7)
         日常的な Git のための有用な最小限のコマンド群。

     gitfaq(7)
         Git の使用に関するよくある質問。

     gitglossary(7)
         Git 用語集。

     gitnamespaces(7)
         Git の名前空間。

     gitremote-helpers(7)
         リモートリポジトリとやり取りするためのヘルパープログラム。

     gitsubmodules(7)
         あるリポジトリを別のリポジトリ内にマウントする。

     gittutorial(7)
         Git のチュートリアル入門。

     gittutorial-2(7)
         Git のチュートリアル入門：第 2 部。

     gitworkflows(7)
         Git を用いた推奨ワークフローの概要。

リポジトリ、コマンドおよびファイルのインターフェース
     この文書では、ユーザーが直接操作することが想定されているリポジトリおよびコマンドのインターフェースについて論じる。基準の詳細
     については、git-help(1) の --user-formats を参照のこと。

     gitattributes(5)
         パスごとの属性の定義。

     gitcli(7)
         Git のコマンドラインインターフェースと規約。

     githooks(5)
         Git が使用するフック。

     gitignore(5)
         意図的に追跡しないファイルのうち、無視するものを指定する。

     gitmailmap(5)
         作成者／コミッターの名前および／または電子メールアドレスを対応付ける。

     gitmodules(5)
         サブモジュールのプロパティの定義。

     gitrepository-layout(5)
         Git リポジトリのレイアウト。

     gitrevisions(7)
         Git におけるリビジョンおよび範囲の指定。

ファイル形式、プロトコルおよびその他の開発者向けインターフェース
     この文書では、ファイル形式、ネットワーク上のプロトコルおよびその他の git の開発者向けインターフェースについて論じる。
     git-help(1) の --developer-interfaces を参照のこと。

     gitformat-bundle(5)
         バンドルファイルの形式。

     gitformat-chunk(5)
         チャンクベースのファイル形式。

     gitformat-commit-graph(5)
         Git の commit-graph 形式。

     gitformat-index(5)
         Git のインデックス形式。

     gitformat-pack(5)
         Git のパック形式。

     gitformat-signature(5)
         Git の暗号署名の形式。

     gitprotocol-capabilities(5)
         プロトコル v0 および v1 のケイパビリティ。

     gitprotocol-common(5)
         各種プロトコルに共通する事項。

     gitprotocol-http(5)
         Git の HTTP ベースのプロトコル。

     gitprotocol-pack(5)
         パックがネットワーク上でどのように転送されるか。

     gitprotocol-v2(5)
         Git ワイヤプロトコル バージョン 2。

設定の仕組み
     Git は、リポジトリごとおよびユーザーごとのカスタマイズを保存するために単純なテキスト形式を用いる。そのような設定ファイルは
     次のようなものである。

         #
         # A '#' or ';' character indicates a comment
         #

         ; core variables
         [core]
                 ; Don't trust file modes
                 filemode = false

         ; user identity
         [user]
                 name = "Junio C Hamano"
                 email = "gitster@pobox.com"

     さまざまなコマンドが設定ファイルを読み込み、それに応じて動作を調整する。一覧および設定の仕組みの詳細については git-config(1)
     を参照のこと。

識別子の用語
     <object>
         任意の種類のオブジェクトのオブジェクト名を示す。

     <blob>
         blob オブジェクト名を示す。

     <tree>
         ツリーオブジェクト名を示す。

     <commit>
         コミットオブジェクト名を示す。

     <tree-ish>
         ツリー、コミットまたはタグのオブジェクト名を示す。<tree-ish> 引数を取るコマンドは、最終的には <tree> オブジェクトを
         操作対象とするが、<tree> を指す <commit> オブジェクトおよび <tag> オブジェクトを自動的に参照解決する。

     <commit-ish>
         コミットまたはタグのオブジェクト名を示す。<commit-ish> 引数を取るコマンドは、最終的には <commit> オブジェクトを操作
         対象とするが、<commit> を指す <tag> オブジェクトを自動的に参照解決する。

     <type>
         オブジェクトの種類が必要であることを示す。現在は blob、tree、commit、tag のいずれかである。

     <file>
         ファイル名を示す。ほとんどの場合、GIT_INDEX_FILE が記述するツリー構造のルートからの相対パスである。

シンボリック識別子
     任意の <object> を受け付ける Git コマンドでは、次のシンボリック表記も使用できる。

     HEAD
         現在のブランチのヘッドを示す。

     <tag>
         有効なタグ名（すなわち refs/tags/<tag> 参照）。

     <head>
         有効なヘッド名（すなわち refs/heads/<head> 参照）。

     オブジェクト名の表記方法のより完全な一覧については、gitrevisions(7) の「SPECIFYING REVISIONS」の節を参照のこと。

ファイル／ディレクトリ構造
     gitrepository-layout(5) の文書を参照のこと。

     各フックの詳細については githooks(5) を参照のこと。

     より上位の SCM は、$GIT_DIR 内に追加の情報を提供・管理する場合がある。

用語
     gitglossary(7) を参照のこと。

「環境変数」以降は [git-man-environment.md](../git-man-environment/) に分割した。
