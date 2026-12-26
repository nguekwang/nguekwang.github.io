---
title: キーボード操作型ブラウザ
genre: linux
---

## qutebrowserの入手可能性


### Gentoo


**パッケージ：** `www-client/qutebrowser`


**インストール：**


```bash
emerge --ask www-client/qutebrowser
```


**詳細：**

- PythonとQtを基盤とする、キーボード操作型でvim風のブラウザ
- USEフラグ：adblock（デフォルトで有効）、widevine、pdf
- Pythonターゲット：python3_11、python3_12、python3_13
- Wiki：[https://wiki.gentoo.org/wiki/Qutebrowser](https://wiki.gentoo.org/wiki/Qutebrowser)

### Void Linux


**パッケージ：** `qutebrowser`


**インストール：**


```bash
xbps-install -S qutebrowser
```


**注：** Voidでは、Mesaの更新後にQtWebEngineで問題が生じるとの報告が一部の利用者から寄せられている。依存関係（python3-PyQt5-webengine、python3-PyQt5-webchannel）を手動で管理する必要がある場合がある。


## 最新の代替ブラウザ（キーボード操作型）


### Nyxt Browser（最も新しい）


**説明：** Lispベースで、Vimキーバインドも備えたEmacs風のブラウザであり、高度なプログラミングが可能である


**特徴：**

- 完全にキーボードで操作可能
- QtWebEngineまたはGTK+/WebKit2を使用
- Common Lispで拡張可能
- 高度なカスタマイズとプログラミングが可能

**ウェブサイト：** [https://nyxt-browser.com/](https://nyxt-browser.com/)


### Vimb


**説明：** Vimキーバインドを備えた、WebKitベースの軽量ブラウザ


**特徴：**

- 最小限の構成で高速
- キーボードのみによるナビゲーション
- WebKit + GTK
- 簡潔な設定
- 少ないリソース消費

### Jumanji


**説明：** キーボード操作を重視したインターフェースを持つ小型のウェブブラウザ


**特徴：**

- libwebkitとGTK+を使用
- vimperatorに着想を得ている
- 最小限のインターフェース
- キーボード中心のナビゲーション

## ブラウザ拡張機能（実用的な代替手段）


### Vimium（Firefox/Chrome）


**特徴：**

- 主要ブラウザでVim風のナビゲーションが可能
- 専用ブラウザよりもリソース消費が少ない
- 使い慣れたブラウザのまま、キーボードによる操作が可能になる
- インストールと設定が容易

### Surfingkeys（Firefox/Chrome）


**特徴：**

- 高度なVim風の操作
- 高いカスタマイズ性
- 上級者向けの豊富な機能

### その他の拡張機能

- **Link Hints**：ヒント表示機能のみ
- **Vimmatic**：Vim風のショートカット

## 推奨

- 問題なく使えている場合は**qutebrowserを使い続ける**。現在も活発に保守されており、堅牢である。
- Lispによる拡張性を備え、高度なプログラミングが可能な最新の代替手段としては**Nyxtを試す**。
- キーボードで操作できるFirefox/Chromeを使いたい場合は**Vimiumを使う**（日常的な使用には最も実用的である）。
- 軽量で最小限の代替手段としては**Vimbを試す**。

## 関連資料

- qutebrowser：[https://qutebrowser.org/](https://qutebrowser.org/)
- qutebrowser GitHub：[https://github.com/qutebrowser/qutebrowser](https://github.com/qutebrowser/qutebrowser)
- Nyxt Browser：[https://nyxt-browser.com/](https://nyxt-browser.com/)
- Vimium：Firefox/Chromeの拡張機能ストアで入手可能
