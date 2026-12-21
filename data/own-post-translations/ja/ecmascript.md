---
title: ECMAScript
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
