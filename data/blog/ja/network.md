---
title: Network
genre: computers
---

The network APIs let a script exchange data with a server without reloading the page. The axis is the direction and lifetime of the connection.

| API | Direction | Lifetime |
| --- | --- | --- |
| Fetch | Request then response | One exchange |
| XMLHttpRequest | Request then response | One exchange, the legacy predecessor of Fetch |
| Server-Sent Events | Server to client | Long-lived, one-way |
| WebSocket | Both directions | Long-lived, full-duplex |
| Beacon | Client to server | Fire-and-forget, for analytics on unload |

## Files

- `ajax.md` explains asynchronous partial-page updates, the pattern Fetch and XMLHttpRequest serve.
- `web-socket.md` covers the full-duplex WebSocket protocol and its use cases.

---

- ajax
    非同期通信を、「JavaScriptの技術で実行すること」
    Webページ全体を更新することなく「一部分だけ情報を更新する」ことが可能です。
    - 例
        - 「Googleの検索エンジン」
            
            Googleの検索エンジンは、検索したいキーワードをすべて入力せずとも、検索フォームに予測されたキーワードの候補が並びます。この技術にも、Ajaxが利用されているというわけです。この仕組みを単純に解説すれば、キーワードを入力しながらサーバ側でも処理を行い、予測キーワードだけを検索フォームに表示しているのです。
            
        - Google Mapのような地図アプリ
            
            地図をスクロールしながら新しい地図の読み込みを続けることで、滞りなく地図を表示させ続けることができます。仮に、Ajaxの技術を使われていない地図アプリを操作すると、地図をスクロールさせるたびにページ全体を更新する必要があります。
            
        - ショッピングサイトの商品ページ
            
            扱う商品の数が多いショッピングサイトなどは、商品ページの数が増えてしまうケースも珍しくありません。ページを移動するたびに更新の処理が発生しては、ユーザーに多大なストレスを与えてしまいかねません。そんな時にAjaxを使えば、ページを移動させずに商品を次々に表示させることができます。
            
        - 「SNSサービス」
            
            先に挙げた地図アプリと同じく、Ajaxを用いたSNSサービスはブラウザをスクロールするだけで過去のタイムラインをシームレスに表示させることが可能です。
            
    
    | 単語 | 概要 |
    | --- | --- |
    | A（Asynchronous） | 非同期、タイミングを合わせず複数の処理または通信を行う方法 |
    | JA（JavaScript） | Webページに動きをつけるのに使用するプログラミング言語 |
    | X（XML） | 文章の見た目や構造を記述するためのマークアップ言語 |

---

HTTPの、リアルタイム通信を難しくする問題
- 1つのコネクションで1つのリクエストしか送れないこと
- リクエストはクライアント側からしか送ることが出来ないという2つの点が問題となっていました。
Cometと呼ばれる手法を用いてしのいでいたが、どれも無駄が多いことなどから徐々に廃れていった。


- チャットサイトやアプリケーションでは、WebSocketの常時双方をオンラインにしているという特徴を生かし、多くサーバーでWebSocketが活用されています。
個人のプログラマーが独りで制作したチャットサイトなども多く、比較的簡単にWebSocketを利用したチャットサイトを作ることが出来ます。
- アクセス解析サイトなどでも、WebSocketは多くの活用例があります。
- あるサイトやブログなどのアクセス結果をWebSocketを利用し、リアルタイムで参照できるサービスとなっています。アクセス数を気にするブロガーの人や、サイト管理者の方にメリットがあるサービスですね。
- ビデオ通話を行うのと並行して、社内資料のデータを送ったりすることもWebSocketが可能にしています。
WebSocketは、現代のネットでのコミュニケーションが主流となっている時代では、無くてはならない存在であると言えるでしょう。
- オンラインゲームにおいては、ゲームをプレイしながらビデオ通話を行う人も多いですが、実はゲームをプレイしている裏では、WebSocketが大活躍しています。
- Web会議を始める前の人数チェックのカウンターとして利用するケースや、会議中に資料やファイルなどを送る際のプラットフォームとしての活用法などもあります。
- 会議中に発言した内容をWebSocketを利用したサービスでそのまま書き写すことで、会議中の発言をいつでも確認することも可能です。
# Code of WebSocket

**onopen()」：通信が接続された時に実行される・「onerror()」：通信中にエラーが発生した時に実行される・「onmessage()」：サーバーからデータを受信した時に実行される・「onclose()」：通信が切断された時に実行される**

```
//データを送信するメソッド
connection.send();

//通信を切断するメソッド
connection.close();
```

**データを受信するには「onmessage()」、データを送信するには「send()」を使う**

**「ws」と「wss」の違いは「http」「https」の違いとほとんど同じ**

---

# websocket

一旦接続を確立した後はクライアント側からもサーバ側からも能動的にメッセージを送信することができる。

通信に使用するTCP_portや[**プロトコル**](https://e-words.jp/w/%E3%83%97%E3%83%AD%E3%83%88%E3%82%B3%E3%83%AB.html)（通信規約）、メッセージの形式などはHTTPの仕様を踏襲し、HTTPで確立した[**コネクション**](https://e-words.jp/w/%E3%82%B3%E3%83%8D%E3%82%AF%E3%82%B7%E3%83%A7%E3%83%B3.html)をWebSocketに切り替え（[**アップグレード**](https://e-words.jp/w/%E3%82%A2%E3%83%83%E3%83%97%E3%82%B0%E3%83%AC%E3%83%BC%E3%83%89.html)）ることでWebSocket用の通信路を確保する。

- URI scheme
    
    [URIスキームとは - IT用語辞典](https://e-words.jp/w/URIスキーム.html)
    
    「http:」「https:」に代わる[**URIスキーム**](https://e-words.jp/w/URI%E3%82%B9%E3%82%AD%E3%83%BC%E3%83%A0.html)として「ws:」および「wss:」が用意されており、「ws://[**IPアドレス**](https://e-words.jp/w/IP%E3%82%A2%E3%83%89%E3%83%AC%E3%82%B9.html)や[**ドメイン名**](https://e-words.jp/w/%E3%83%89%E3%83%A1%E3%82%A4%E3%83%B3.html#Section_%E3%83%89%E3%83%A1%E3%82%A4%E3%83%B3%E5%90%8D):[**ポート**](https://e-words.jp/w/%E3%83%9D%E3%83%BC%E3%83%88.html)/[**API**](https://e-words.jp/w/API.html)の[**パス**](https://e-words.jp/w/%E3%83%91%E3%82%B9.html)」という記法で接続先を指定する。
    
- Ajax（[**XMLHttpRequest**](https://e-words.jp/w/XMLHttpRequest.html)）
    
    これまでの[**Webページ**](https://e-words.jp/w/Web%E3%83%9A%E3%83%BC%E3%82%B8.html)の受信完了後に任意のタイミングで通信する方式
    
- Comet（[**ロングポーリング**](https://e-words.jp/w/%E3%83%AD%E3%83%B3%E3%82%B0%E3%83%9D%E3%83%BC%E3%83%AA%E3%83%B3%E3%82%B0.html)）
    
    サーバ側からの擬似的なプッシュ通信を行う方式
    

(以上)双方向かつ[**リアルタイム**](https://e-words.jp/w/%E3%83%AA%E3%82%A2%E3%83%AB%E3%82%BF%E3%82%A4%E3%83%A0%E5%87%A6%E7%90%86.html)なシステムの構築にはいずれも不十分。

独自のプロトコルやネイティブクライアントでしか実現が難しかった効率的な双方向通信環境を[**Webアプリケーション**](https://e-words.jp/w/Web%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B1%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3.html)上でシンプルに実装することができるようになる。

- プロトコル仕様
    
    2011年に[**IETF**](https://e-words.jp/w/IETF.html)によってRFC 6455として標準化。
    
- API仕様
    
    2012年に[**W3C**](https://e-words.jp/w/W3C.html)によって「The WebSocket API」として標準化。
    
    API仕様は[**WHATWG**](https://e-words.jp/w/WHATWG.html)による「HTML Standard」の一部に移行したあと、
    
    2021年に改めて「WebSockets Standard」として発行された。
    
    現在は主要なWebブラウザ製品の大半が標準でWebSocket仕様に対応している。
    

The code of WebSocket is written in the form of JavaScript.
