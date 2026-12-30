---
title: Firefox の設定方針
genre: web
---

新しいプロファイルやマシンをセットアップする際に、Firefox をどのように設定すべきかをまとめた個人用の参照メモである（実際に設定を行う自動化スクリプトとは独立したものである）。

## プライバシー

- テレメトリーを無効化
- トラッキング防止：厳格
- HTTPS-Only モードを有効化
- Pocket を無効化
- Firefox Studies を無効化

## UI/UX

- コンパクトモード
- ブックマークツールバーを表示
- アニメーションを無効化
- 最後のタブを閉じてもウィンドウを閉じない
- 起動時に前回のセッションを復元

## パフォーマンス

- ハードウェアアクセラレーションを有効化
- WebRender を有効化
- コンテンツプロセス数を最適化

## 拡張機能（標準セット）

1. **uBlock Origin**：広告ブロッカー
2. **Tree Style Tab**：垂直タブ
3. **Bitwarden**：パスワードマネージャー
4. **Dark Reader**：ダークモード
5. **Vim Vixen**：Vim のキーバインド
6. **Multi-Account Containers**：コンテナータブ
7. **Privacy Badger**：トラッカーのブロック

## コンテナー

| ID | 名前 | 色 | アイコン | 用途 |
| --- | --- | --- | --- | --- |
| 1 | 個人 | 青 | 指紋 | 個人利用 |
| 2 | 仕事 | オレンジ | ブリーフケース | 業務 |
| 3 | 銀行 | 緑 | ドル | 銀行・金融 |
| 4 | ショッピング | ピンク | カート | 買い物 |
| 6 | 開発 | 紫 | フェンス | 開発作業 |
| 7 | ソーシャルメディア | ターコイズ | チル | SNS |
| 8 | ゲーム | 赤 | ギフト | ゲーム |
| 9 | 調査 | 黄 | 木 | 調査・研究 |
| 10 | 一時 | ツールバー | フルーツ | 単発・一時利用 |

## Wayland 向けの調整

Wayland 環境で描画の問題が生じた場合は、`user.js` に以下を記述して試す。

```javascript
user_pref("gfx.webrender.all", true);
user_pref("widget.wayland.use-vaapi", true);
```

## Tree Style Tab：標準のタブバーを非表示にする

`userChrome.css` に以下を記述する（`about:config` で `toolkit.legacyUserProfileCustomizations.stylesheets = true` を設定する必要がある）。

```css
#TabsToolbar {
  visibility: collapse !important;
}
```

## パスワード

この設定方針では管理しない。Firefox 内蔵の `logins.json` ではなく、Bitwarden などの専用パスワードマネージャーを使用する。

## 参考資料

- Firefox Enterprise ポリシーテンプレート：https://github.com/mozilla/policy-templates
- userChrome.css リファレンス：https://www.userchrome.org/
- about:config リファレンス：https://kb.mozillazine.org/About:config_entries
