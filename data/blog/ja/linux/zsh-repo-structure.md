---
title: zshリポジトリのトップレベル構造
---

対象：https://github.com/zsh-users/zsh
基準コミット：`975572f5c32f15ef078a678d9ed05c4be4e64822`（2026-09-09 18:07:14 -0700、`--depth 1` clone）

## トップレベル一覧（注釈付き）

- [Completion/](#シェルスクリプト資産-補完定義--汎用関数) — OS/ディストリ別・コマンド別の補完定義スクリプト群
  - AIX/ BSD/ Base/ Cygwin/ Darwin/ Debian/ Linux/ Mandriva/ Redhat/ Solaris/ Unix/ X/ Zsh/
- [Config/](#ビルドconfigureシステム) — configure/makeが読み込む共通makeルール断片・インストール補助スクリプト
  - aczshoot.m4 clean.mk config.mk defs.mk.in installfns.sh uninstallfns.sh version.mk
- [Doc/](#配布ドキュメント) — yodl形式のマニュアル原稿一式（zshbuiltins.yo、zshcompsys.yo等）
  - Zsh/ help/ Makefile.in zsh.yo 他
- [Etc/](#プロジェクト管理メタ情報アーカイブ) — 配布物本体ではない補助資料（FAQ原稿・過去ChangeLog・BUGS・TODO等）
- [Functions/](#シェルスクリプト資産-補完定義--汎用関数) — autoload可能な汎用シェル関数（Prompts、VCS_Info、Calendar、MIME、Math、Zftp等）
- [Misc/](#開発支援テストツールサンプル) — 移行支援・サンプル集（bash2zshprompt、compctl-examples、globtests等）
- [Scripts/](#初期設定新規ユーザー支援) — `newuser`：初回起動時の対話的セットアップウィザード本体
- [Src/](#実行時コアc実装) — zsh本体のC実装一式
  - Builtins/ Modules/ Zle/ builtin.c exec.c glob.c 他多数の*.c
- [StartupFiles/](#初期設定新規ユーザー支援) — zshenv/zshrc/zloginの雛形テンプレート
- [Test/](#開発支援テストツールサンプル) — `*.ztst`形式の回帰テストスイート
- [Util/](#開発支援テストツールサンプル) — リリース作業・コードチェック用の開発者ツール（difflog.pl、mkdisttree.sh、zsh-merge-changelog等）

トップレベルに `commit`（Git submodule）エントリは存在しない。全11エントリは `tree`（ディレクトリ）である。

***

## トップレベル全体のMECE構造

分類軸：**配布されるzshという成果物の中で、各エントリがどの実行フェーズ・成果物種別を担うか**（Cで実装され常にリンクされる実行時コア -> シェルスクリプトとして実行時にロードされる拡張資産 -> 新規ユーザー向けの初期設定 -> ビルド/configure -> 配布ドキュメント -> プロジェクト管理・メタ情報 -> 開発支援）。zshはカーネルのような「常駐/起動時/資源ドメイン」の分岐を持たない単一プロセスのシェルであるため、軸は「Cコアかスクリプト資産か」「配布物かメタ情報か」という成果物種別の分岐が主になる。

## 実行時コア（C実装）
`Src/`

zshバイナリそのものを構成する全C実装。パーサ・実行エンジン（`exec.c` `glob.c` `cond.c`等）に加え、組み込みコマンド実装（`Src/Builtins/`）、動的ロード可能な拡張モジュール（`Src/Modules/`：`curses.c` `cap.c` `db_gdbm.c`等）、行編集/補完エンジン（`Src/Zle/`：`compctl.c` `complete.c` `complist.c`等）を内包する。いずれも `.mdd`（module definition）ファイルでビルド対象として登録され、最終的にzsh実行ファイルまたは動的モジュール（`.so`）にコンパイルされる点で共通する。

## シェルスクリプト資産（補完定義 / 汎用関数）
`Completion/` `Functions/`

Cにコンパイルされず、シェルスクリプトのまま配布されzsh起動後にautoload/ロードされる資産群。

## 初期設定・新規ユーザー支援
`StartupFiles/` `Scripts/`

新規/既存ユーザーのシェル環境構築を支援するテンプレートとロジック。

## ビルド・configureシステム
`Config/`

configure/makeが読み込む共通ルール断片とインストール/アンインストール補助スクリプト（`installfns.sh` `uninstallfns.sh`）を格納する。トップレベルの `Makefile.in` `configure.ac` 等（後述の「ファイル分類」を参照）と一体でビルドシステムを構成する。

## 配布ドキュメント
`Doc/`

zshに同梱されるマニュアル・FAQ・man pageの原稿（yodl形式）。`Doc/Makefile.in` を持ち、ビルド/インストール時に実際にドキュメントとして生成・配布される。

## プロジェクト管理・メタ情報/アーカイブ
`Etc/`

配布物本体には含まれない補助資料：バグ追跡メモ（`BUGS`）、貢献者一覧（`CONTRIBUTORS`）、過去バージョンのChangeLog（`ChangeLog-3.0`等）、FAQ原稿、TODO類。「現行の配布ドキュメント」ではなく「プロジェクトの内部・歴史的資料」という点で `Doc/` と分かれる。

## 開発支援（テスト・ツール・サンプル）
`Test/` `Util/` `Misc/`

配布されるシェル機能そのものには関与しない、開発・リリース作業・移行支援のための資産。

***

### 主要な兄弟間の境界線

- **`Completion/` vs `Functions/`**：`Completion/`はコマンド引数の補完ウィジェット定義（コマンドを入力したときのTab補完候補生成）に特化する。`Functions/`はプロンプトテーマ・VCS情報取得・暦計算・MIME判定など、コマンド補完に限らない汎用のautoload関数である。「補完専用」か「汎用機能」かで分かれる。
- **`StartupFiles/` vs `Scripts/`**：`StartupFiles/`はユーザーが自分で `~/.zshrc` 等に配置する静的なテンプレートファイル（`zshenv` `zshrc` `zlogin`）である。`Scripts/newuser`は初回起動時に対話的に質問して設定を生成するウィザードのロジック本体である。「配置される雛形そのもの」か「雛形を生成する対話スクリプト」かで分かれる。
- **`Doc/` vs `Etc/`**：`Doc/`はビルド・インストール時に実際にマニュアルとして生成・配布される現行ドキュメント原稿である。`Etc/`は配布物に含まれないプロジェクト内部資料（過去のChangeLog、FAQ下書き、TODO）である。「配布されるか」「プロジェクトのメタ・アーカイブか」で分かれる。
- **`Test/` vs `Util/` vs `Misc/`**：`Test/`は`*.ztst`形式の自動回帰テストスイートである。`Util/`はリリース作業・コード検査用の開発者ツール（`difflog.pl` `mkdisttree.sh` `zsh-merge-changelog`）である。`Misc/`は他シェルからの移行支援スクリプトやサンプル集（`bash2zshprompt` `compctl-examples`）で、正式なテスト/リリースツールではないが開発者・ユーザー向けの補助アセットである。「自動テスト」か「リリース/開発ツール」か「サンプル・移行支援」かで分かれるが、いずれも配布されるシェル本体の動作には関与しないため、大分類としては同一グループにまとめた。
- **`Config/` vs トップレベルのビルドファイル（`Makefile.in` `configure.ac`等）**：`Config/`はconfigure/makeが `include` する共通ルール断片・インストール補助スクリプトの部品庫である。トップレベルの `Makefile.in` `configure.ac` はビルドシステムのエントリポイントそのものである。「ビルドルールの部品」か「エントリポイント本体」かの違いであるが、同一の「ビルド・configureシステム」大分類にまとめる。
- **`Src/`内部（参考：今回はSrc全体を1エントリとして分類）**：`Src/`直下の`*.c`（パーサ・実行エンジン等の常時静的リンクされるコア） vs `Src/Builtins/`（組み込みコマンド実装） vs `Src/Modules/`（動的ロード可能な拡張モジュール） vs `Src/Zle/`（行編集/補完エンジン）。いずれもC実装であるが、「常に静的リンクされる中核」か「モジュールとして分離コンパイルされる拡張」か「行編集サブシステム」かで機能が分かれる。

***

## トップレベルファイルの分類

トップレベルの20ファイルは「ビルド・configureシステム」「プロジェクト管理・メタ情報」「開発支援（リポジトリ設定）」の3種に分類される。

### ビルド・configureシステム

| ファイル | 役割 |
|--------|------|
| `Makefile.in` | ビルドのエントリポイント。`configure`が`Makefile`を生成する元 |
| `configure.ac` | Autoconf用のconfigureスクリプト定義 |
| `aclocal.m4` `aczsh.m4` | Autoconfが使うマクロ定義（zsh独自マクロを含む） |
| `config.guess` `config.sub` | ビルド/ホストプラットフォームを判定するAutotools標準スクリプト |
| `install-sh` `mkinstalldirs` | インストール処理を行う移植性確保用の補助スクリプト |
| `.preconfig` | `configure`実行前の前処理スクリプト |
| `.distfiles` | 配布（dist）tarballに含めるトップレベルファイルの一覧 |

### プロジェクト管理・メタ情報

| ファイル | 役割 |
|--------|------|
| `README` | リポジトリの簡易ガイド |
| `INSTALL` | ビルド・インストール手順 |
| `LICENCE` | ライセンス全文（zsh独自ライセンス、MIT風） |
| `ChangeLog` | 変更履歴 |
| `NEWS` | バージョンごとの主要変更点の要約 |
| `FEATURES` | 機能一覧 |
| `MACHINES` | 動作確認済みプラットフォーム一覧 |

### 開発支援（リポジトリ設定）

| ファイル | 役割 |
|--------|------|
| `.gitignore` | Gitが無視するファイルパターン |
| `.editorconfig` | エディタ共通のインデント・文字コード設定 |
| `.git-blame-ignore-revs` | `git blame`で無視する大規模整形コミットの一覧 |
