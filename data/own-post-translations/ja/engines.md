---
title: エンジン
---

ブラウザは、2つのエンジンを連携させてページを実行する。HTMLとCSSをピクセルに変換するレンダリングエンジンと、スクリプトを実行するJavaScriptエンジンである。本ディレクトリでは、その両方を扱う。

## レンダリングエンジン

レンダリングエンジンは、マークアップとスタイルを解析し、レンダーツリーを構築してレイアウトを行い、描画する。ここでは、各エンジンがどの系統に由来するかを軸とする。

| エンジン | 採用先 | 備考 |
| --- | --- | --- |
| Blink | Chrome、Edge、Opera | 2013年にWebKitからフォーク |
| WebKit | Safari | KHTMLの系統 |
| Gecko | Firefox | Mozillaが開発 |
| Servo | 研究用途、組み込み | Rustで書かれた並列エンジン |
| Goanna | Pale Moon | Geckoのフォーク |
| EdgeHTML | 旧Edge | EdgeのBlink移行に伴い廃止 |
| Trident | 旧Internet Explorer | 廃止 |

## JavaScriptエンジン

JavaScriptエンジンは、通常はジャストインタイムコンパイラを用いて、スクリプトを解析・コンパイル・実行する。各レンダリングエンジンは、それぞれ1つのJavaScriptエンジンと組み合わされている。

| エンジン | 採用先 | 開発元 |
| --- | --- | --- |
| V8 | Chrome、Edge、Node.js | Google |
| JavaScriptCore | Safari | Apple |
| SpiderMonkey | Firefox | Mozilla |

V8はオープンソースであり、そのためChromeを動かすとともに、同じエンジンによってサーバーサイドのNode.jsも動かしている。
