---
title: ECMAScriptのAPIについて
---

## 3種類ある
- ECMAScript APIはどこでも動く。
- Web APIはブラウザで動く。
- Node.js APIはサーバで動く。

## ECMAScript API
Array API：配列の操作（map、filter、reduceなど）
Object API：オブジェクトの操作と検査
Promise API：非同期処理の扱い
String API：文字列操作のメソッド
Date API：日付と時刻の操作
Math API：数学的演算
RegExp API：正規表現によるパターンマッチング
JSON API：JSONデータの解析と文字列化
Proxy API：オブジェクト操作への介入とカスタマイズ
Reflect API：メタプログラミング操作
Symbol API：一意な識別子の生成
Map/Set/WeakMap/WeakSet API：高度なデータ構造

## Web API
### ドキュメントとDOMの操作：
DOM API：HTML要素の操作
HTML5 API：HTML関連の各種機能
Shadow DOM API：カプセル化されたDOMツリー

### ネットワークと通信：
Fetch API：HTTPリクエストの送信
WebSocket API：リアルタイムの双方向通信
XMLHttpRequest API：従来のHTTPリクエスト
Beacon API：サーバへのデータ送信（アナリティクス）
Server-Sent Events API：サーバからのプッシュ通知

### ストレージ：
Web Storage API（localStorage/sessionStorage）：クライアント側のデータ保存
IndexedDB API：クライアント側のデータベース
Cache API：オフライン利用のためのリソースのキャッシュ
Cookie API：HTTPクッキーの管理

### グラフィックスとメディア：
Canvas API：2D描画
WebGL API：3Dグラフィックス
Web Audio API：音声の処理と合成
WebRTC API：リアルタイムの音声・映像通信
Media Stream API：カメラ・マイクへのアクセス
Media Source Extensions API：高度なメディアストリーミング

### ブラウザ機能：
History API：ブラウザのナビゲーション履歴
GeolocationAPI：ユーザの位置情報の取得
Notification API：デスクトップ通知
Clipboard API：クリップボードへのアクセス
File API：ファイル内容の読み込み
Drag and Drop API：ドラッグアンドドロップ操作
Fullscreen API：全画面モードの制御
Page Visibility API：ページが表示されているかどうかの検出
Battery Status API：バッテリー情報
Vibration API：デバイスの振動

### パフォーマンスとワーカー：
Web Workers API：バックグラウンドスレッド
Service Worker API：オフライン機能とキャッシュ
Performance API：パフォーマンスの監視
Intersection Observer API：要素の可視性の検出
Mutation Observer API：DOMの変更の監視
Resize Observer API：要素のサイズ変更の監視

### セキュリティと認証：
Web Crypto API：暗号処理
Credential Management API：認証情報の管理
Web Authentication API（WebAuthn）：パスワードレス認証

### デバイスとセンサー：
Gamepad API：ゲームコントローラーの入力
Device Orientation API：デバイスの向きのセンサー
Ambient Light Sensor API：照度センサーのデータ

## Node.js API
- File System API（fs）：ファイル操作
- HTTP/HTTPS API：サーバの作成とリクエストの送信
- Path API：ファイルパスの操作
- Process API：プロセスの情報と制御
- Buffer API：バイナリデータの扱い
- Stream API：ストリーミングによるデータ処理
- Events API：イベントエミッター
- Child Process API：プロセスの生成
- Crypto API：暗号機能
- OS API：オペレーティングシステムのユーティリティ
