---
title: ECMAScript
genre: programming
---

ECMAScriptは、JavaScript言語の標準化された中核部分である。いかなるホスト環境にも依存せず、構文、型システム及び組み込みオブジェクトを定義する。ブラウザは`../web-api/`にあるWeb APIを、サーバは`es-tools/node-js/`にあるNode.jsのAPIを追加する。このディレクトリは言語そのものを扱う。

## トピック

分類の軸は各サブディレクトリが記述する言語の部分であり、プログラムが保持する値から、プログラムを実行するツールへと順に並べている。

| パス | トピック |
| --- | --- |
| `data/` | 値及びコレクションの宣言と評価の方法 |
| `data-type/` | 型システム：プリミティブ型及びオブジェクト |
| `operator/` | 演算子、その優先順位及び結合性 |
| `structure/` | 制御フロー：逐次、分岐、反復、例外 |
| `json/` | JSON記法 |
| `sync-async/` | メインスレッドにおける同期実行及び非同期実行 |
| `es-tools/` | 言語を取り巻くランタイム及びツール群：Node.js、Bun、Vanilla.js |
| `external/` | 外部参考資料：言語の歴史、ドキュメント、Webフレームワーク |
| `verb/` | 演算子に関する参考資料 |

## 構文に関するノート

言語の構文に関する単一ファイルのノートは、この階層に置いている。

| ファイル | トピック |
| --- | --- |
| `stx-identifier.md` | 識別子及び命名 |
| `stx-data-type.md`、`stx-n-datatype.md` | 型の構文 |
| `stx-operator.md` | 演算子の構文 |
| `stx-method.md` | メソッドの構文 |
| `stx-scope.md` | スコープ：グローバル、スクリプト、関数、ブロック、モジュール |
| `orthographic-rules.md` | 正書法の規則 |
| `pkg-module.md`、`pkg-importion.md` | モジュール、インポート及びエクスポート |
| `es-api.md` | 3つのAPI体系：ECMAScript、Web及びNode.js |
| `typescript.md` | TypeScript：型付きのスーパーセット |

## 注記

`reorganize-docs-issue.md`は、このサブツリーを更に再構成するための継続中の提案である。現在の構成より前に作成されたものであり、記録として保存している。

## ECMAScriptのAPIについて

## 3種類ある
- ECMAScript APIはどこでも動く。
- Web APIはブラウザで動く。
- Node.js APIはサーバで動く。

## ECMAScript API
Array API - 配列の操作（map、filter、reduce等）
Object API - オブジェクトの操作及び検査
Promise API - 非同期処理の扱い
String API - 文字列操作のメソッド
Date API - 日付及び時刻の操作
Math API - 数学的演算
RegExp API - 正規表現によるパターンマッチング
JSON API - JSONデータの解析及び文字列化
Proxy API - オブジェクト操作の傍受及びカスタマイズ
Reflect API - メタプログラミングの操作
Symbol API - 一意の識別子の作成
Map/Set/WeakMap/WeakSet API - 高度なデータ構造

## Web API
### ドキュメント及びDOMの操作：
DOM API - HTML要素の操作
HTML5 API - HTML関連の各種機能
Shadow DOM API - カプセル化されたDOMツリー

### ネットワーク及び通信：
Fetch API - HTTPリクエストの送信
WebSocket API - リアルタイムの双方向通信
XMLHttpRequest API - 従来のHTTPリクエスト
Beacon API - サーバへのデータ送信（アナリティクス）
Server-Sent Events API - サーバからのプッシュ通知

### ストレージ：
Web Storage API（localStorage/sessionStorage） - クライアント側のデータ保存
IndexedDB API - クライアント側のデータベース
Cache API - オフライン利用のためのリソースのキャッシュ
Cookie API - HTTP Cookieの管理

### グラフィックス及びメディア：
Canvas API - 2D描画
WebGL API - 3Dグラフィックス
Web Audio API - 音声の処理及び合成
WebRTC API - リアルタイムの音声・映像通信
Media Stream API - カメラ・マイクへのアクセス
Media Source Extensions API - 高度なメディアストリーミング

### ブラウザの機能：
History API - ブラウザのナビゲーション履歴
GeolocationAPI - ユーザの位置情報の取得
Notification API - デスクトップ通知
Clipboard API - クリップボードへのアクセス
File API - ファイル内容の読取り
Drag and Drop API - ドラッグ・アンド・ドロップ操作
Fullscreen API - 全画面モードの制御
Page Visibility API - ページが表示されているかどうかの検出
Battery Status API - バッテリ情報
Vibration API - デバイスの振動

### パフォーマンス及びワーカ：
Web Workers API - バックグラウンドスレッド
Service Worker API - オフライン機能及びキャッシュ
Performance API - パフォーマンスの監視
Intersection Observer API - 要素の可視性の検出
Mutation Observer API - DOMの変更の監視
Resize Observer API - 要素のサイズ変更の監視

### セキュリティ及び認証：
Web Crypto API - 暗号処理
Credential Management API - 認証情報の管理
Web Authentication API（WebAuthn） - パスワードレス認証

### デバイス及びセンサ：
Gamepad API - ゲームコントローラの入力
Device Orientation API - デバイスの向きのセンサ
Ambient Light Sensor API - 光センサのデータ

## Node.js API
- File System API（fs） - ファイル操作
- HTTP/HTTPS API - サーバの作成及びリクエストの送信
- Path API - ファイルパスの操作
- Process API - プロセスの情報及び制御
- Buffer API - バイナリデータの処理
- Stream API - ストリーミングによるデータ処理
- Events API - イベントエミッタ
- Child Process API - プロセスの生成
- Crypto API - 暗号関数
- OS API - オペレーティングシステムのユーティリティ

## 歴史

- Netscape Navigator（JavaScript）
- Internet Explorer（JScript）
は非互換だったため、仕様を統一するためにECMAScriptが誕生した。

- ECMAScriptは言語仕様のこと。
    
    ECMAScriptに則って作られた言語がJavaScript。
    
    - JavaScriptのバージョン表
        
        
        | リリース年 | バージョン | 通称 |
        | --- | --- | --- |
        | 2009 | 第5版 | ES5 |
        | 2011 | 第5.1版 | ES5 |
        | 2015 | 第6版 | ES2015（ES6） |
        | 2016 | 第7版 | ES2016（ES7） |
        | 2017 | 第8版 | ES2017（ES8） |
        | 2018 | 第9版 | ES2018（ES9） |
        | 2019 | 第10版 | ES2019（ES10） |
        | 2020 | 第11版 | ES2020（ES11） |
        | 2021 | 第12版 | ES2021（ES12） |
        | 2022| 第13版 | ES2022（ES13） |
    - ECMAScriptの仕様策定プロセス
        
        
        | ステージ | 通称 | 概要 |
        | --- | --- | --- |
        | ステージ0 | Strawman | アイデアの段階 |
        | ステージ1 | Proposal | 機能の提案・検討 |
        | ステージ2 | Draft | 暫定的な仕様 |
        | ステージ3 | Candidate | テスト・実装 |
        | ステージ4 | Finished | 仕様の確定 |

## 外部参考資料

このナレッジベースの外部から取得した資料：言語の歴史、公式ドキュメント及びその言語の上に構築されたWebフレームワーク。

| パス | トピック |
| --- | --- |
| `history.md` | JavaScriptの歴史 |
| `documentation.md` | MDNのJavaScriptサイトの構成、JavaScriptのランディングページ、チュートリアル |
| `mdn-js-reference.md` | MDNリファレンスの抜粋：式と演算子、標準組み込みオブジェクト |
| `doc-mozilla.md` | JavaScriptとは何か、どのように実行されるか、JavaScript及びECMAScriptという用語（注記付き） |
| `doc-mozilla-learning-path.md` | MDNが推奨する学習パス、リファレンス及びJavaScript技術の概要（DOM API、実装、シェル、ツール） |
| `dev-web/` | JavaScriptの上に構築されたWebフレームワーク |
