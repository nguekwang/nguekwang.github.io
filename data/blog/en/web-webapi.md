---
title: Web API
genre: web
---

Web APIとは、ブラウザがJavaScriptに公開するインターフェースであり、スクリプトはこれを通じてページ、ネットワーク、デバイス及びブラウザのストレージにアクセスできる。`../web-ecmascript/`にある言語コアは、単独ではこれらのいずれにも触れることができない。Web APIは言語とプラットフォームとの橋渡しをするものであり、それゆえ言語の内部ではなく独立したカテゴリーに置かれている。

## 3つのAPIサーフェス

実行中のスクリプトからは、3つの異なるAPI群が見える。分類の軸は、APIがどこで定義され、どこで実行されるかである。

| サーフェス | 定義元 | 実行環境 |
| --- | --- | --- |
| ECMAScript API | ECMAScript仕様 | JavaScriptエンジンが動作するあらゆる環境 |
| Web API | WHATWG / W3C | ブラウザのみ |
| Node.js API | Node.js | サーバーのみ |

ここで扱うのはWeb APIサーフェスのみである。ECMAScript APIは`../web-ecmascript/`で、Node.js APIは`../web-ecmascript/es-tools/web-node-js/`で扱う。

## Web APIのファミリー

Web APIサーフェスは規模が大きいため、各APIが担う関心事ごとにグループ化している。各ファミリーは関心事によって相互に排他的であり、全体としてサーフェス全体を網羅する。

| ディレクトリ | 関心事 | 代表的なAPI |
| --- | --- | --- |
| `dom/` | 文書の読み取りと変更 | DOM、Shadow DOM、Mutation Observer |
| `network/` | サーバーとの通信 | Fetch、XMLHttpRequest、WebSocket、Server-Sent Events、Beacon |
| `storage/` | クライアント側でのデータ保持 | Web Storage、IndexedDB、Cache、Cookie |
| `graphics-and-media/` | 描画とメディア再生 | Canvas、WebGL、Web Audio、WebRTC、Media Streams |
| `browser-control/` | ブラウザと環境の操作 | History、Geolocation、Notification、Clipboard、File、Fullscreen |
| `workers-and-performance/` | メインスレッド外での実行と計測 | Web Workers、Service Workers、Performance、Intersection Observer |
| `security/` | 暗号と認証 | Web Crypto、Credential Management、WebAuthn |
| `device-and-sensors/` | ハードウェアセンサーの読み取り | Gamepad、Device Orientation、Ambient Light |

## 残余

上記のいずれのファミリーにも当てはまらないAPI、及び本ノートの執筆後に追加されたAPIは、関心事が合致するファミリーに属するものとする。いずれにも当てはまらない場合は、APIを無秩序に分類するのではなく、新たなファミリーを設けてこの表を拡張すること。

---

# ブラウザ制御

これらのAPIは、文書ではなくブラウザ自体とその周辺環境を操作する。分類の軸は、各APIがアクセスする環境リソースである。

| API | リソース |
| --- | --- |
| History | セッションのナビゲーションスタックとURL |
| Geolocation | デバイスの位置情報 |
| Notification | デスクトップ通知システム |
| Clipboard | システムのクリップボード |
| File | ユーザーが選択したファイルの内容 |
| Drag and Drop | 要素間及び要素とデスクトップとの間のドラッグ操作 |
| Fullscreen | 要素の全画面表示 |
| Page Visibility | ページが現在表示されているかどうか |

---

# デバイスとセンサー

これらのAPIは、ハードウェアの入力とセンサーを読み取る。分類の軸は入力元である。

| API | 入力元 |
| --- | --- |
| Gamepad | 接続されたゲームコントローラー |
| Device Orientation | デバイスの方向センサー及びモーションセンサー |
| Ambient Light Sensor | 環境光センサー |

---

# グラフィックスとメディア

これらのAPIは、ピクセルを描画し、音声と動画を処理する。分類の軸は、各APIが生成する出力の種類である。

| API | 出力 |
| --- | --- |
| Canvas | 即時モードの2D描画 |
| WebGL | ハードウェアアクセラレーションによる3D描画 |
| Web Audio | 音声の合成と処理グラフ |
| WebRTC | リアルタイムのピアツーピア音声・動画 |
| Media Streams | カメラとマイクへのアクセス |
| Media Source Extensions | メディアバッファのアダプティブストリーミング |

---

# セキュリティ

これらのAPIは、ブラウザ内で暗号処理と認証を行う。分類の軸は、各APIが担うセキュリティ上のタスクである。

| API | タスク |
| --- | --- |
| Web Crypto | ハッシュ化、署名及び暗号化のプリミティブ |
| Credential Management | ユーザー認証情報の保存と取得 |
| Web Authentication（WebAuthn） | ハードウェアキーによるパスワードレス認証 |

---

# ワーカーとパフォーマンス

これらのAPIは、処理をメインスレッドから切り離し、ページの動作を計測する。分類の軸は、APIが別の場所でコードを実行するのか、実行中のページを観測するのかである。

| API | 目的 |
| --- | --- |
| Web Workers | バックグラウンドスレッドでスクリプトを実行する |
| Service Workers | オフラインキャッシュとプッシュのためにリクエストを傍受する |
| Performance | ナビゲーションとリソースの高精度なタイミングを読み取る |
| Intersection Observer | 要素がビューポートに入ったことを検出する |
| Mutation Observer | DOMツリーの変更を監視する |
| Resize Observer | 要素のサイズ変更を監視する |
