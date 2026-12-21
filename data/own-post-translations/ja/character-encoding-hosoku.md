---
title: 「character-encoding」の補足
---

本稿は、[character-encoding](../character-encoding/)の空欄の見出しを補うものである。元の記事は執筆時のまま残している。

## 文字集合と符号化方式

- 文字集合（符号化文字集合）は、各文字に番号、すなわち符号位置を割り当てる。Unicodeは、`A`に符号位置U+0041を、`あ`にU+3042を割り当てている。
- 符号化方式（文字符号化形式及び文字符号化スキーム）は、その番号をどのバイト列で格納するかを定める。UTF-8はU+3042を3バイトの`E3 81 82`として格納し、UTF-16は2バイトの`30 42`として格納する。

Unicodeは文字集合であり、UTF-8、UTF-16及びUTF-32はその符号化方式である。

## 元の記事に挙げた符号化方式

| 名称 | 概要 | 1文字当たりのバイト数 |
| --- | --- | --- |
| ASCII | 英字、数字、記号及び制御コードから成る128文字。1963年に米国で標準化された | 1（7ビットを使用） |
| EBCDIC | IBMが自社のメインフレーム用に定めた8ビットのコードで、ASCIIとの互換性はない。現在もIBM z/OSで使用されている | 1 |
| EUC | Extended Unix Code。ASCIIに加え、最上位ビットを立てたバイトで各国の文字集合を表す。日本語用のEUC-JP、韓国語用のEUC-KRがある | 1～3（EUC-JP） |
| Shift_JIS | Microsoft社とアスキー社による日本語のコード。漢字のバイトは1バイトのカタカナの範囲を避けているが、その2バイト目が`\`のようなASCII文字に見えることがある | 1又は2 |
| UCS-2 | Unicodeの当初の16ビット形式。U+0000からU+FFFFまでしか扱えず、絵文字その他の追加文字を格納できない。UTF-16に置き換えられた | 2 |
| UCS-4 | 各文字を32ビットの数値で表す。現在はUTF-32と同一である | 4 |
| UTF-8 | Unicodeを1～4バイトで表す。ASCIIのテキストは変わらない。ウェブで一般的に用いられる符号化方式である | 1～4 |
| UTF-16 | Unicodeを16ビット単位で表す。U+FFFFを超える文字は2単位（サロゲートペア）を用いる。Windows、Java及びJavaScriptの文字列の内部で使用されている | 2又は4 |
| UTF-32 | Unicodeの全ての文字をそれぞれ1個の32ビット単位で表す | 4 |

元の記事の見出しにあるUCS-8及びUCS-16は、標準の名称ではない。UCS（ISO/IEC 10646）が定めたのはUCS-2及びUCS-4のみである。8ビット及び16ビットのUnicodeの形式は、UTF-8及びUTF-16と呼ばれる。

UTFはUnicode Transformation Format（ISO/IEC 10646ではUCS Transformation Format）の略であり、符号位置をバイト列に変換する方式をいう。

## バイト順

UTF-16及びUTF-32は1バイトより幅の広い数値を格納するため、バイト順が問題となる。UTF-16BEは上位バイトを先に置き、UTF-16LEは下位バイトを先に置く。ファイルの先頭にU+FEFF、すなわちバイト順マーク（BOM）を置くことで、そのどちらであるかを示すことができる。`FE FF`はビッグエンディアンを、`FF FE`はリトルエンディアンを意味する。UTF-8にはバイト順がないが、一部のWindowsのツールは現在もUTF-8のファイルの先頭に`EF BB BF`を書き込む。

## 改行コード

| 名称 | バイト | 使用される環境 |
| --- | --- | --- |
| LF | `0A` | Linux、macOS、その他のUnix系システム |
| CRLF | `0D 0A` | Windows、並びにHTTP及び電子メールのヘッダーの改行 |
| CR | `0D` | 旧Mac OS（バージョン9まで） |

Gitは、`core.autocrlf`の設定又は`.gitattributes`ファイルによって、これらを相互に変換することができる。

## 出典

- [The Unicode Standard 第3章：Conformance（符号化形式）](https://www.unicode.org/versions/latest/core-spec/chapter-3/)
- [Unicode FAQ：UTF-8、UTF-16、UTF-32及びBOM](https://www.unicode.org/faq/utf_bom.html)
- [RFC 3629：UTF-8](https://www.rfc-editor.org/rfc/rfc3629)
- [RFC 2781：UTF-16](https://www.rfc-editor.org/rfc/rfc2781)
- [WHATWG Encoding Standard](https://encoding.spec.whatwg.org/)
- [Gitドキュメント：gitattributes](https://git-scm.com/docs/gitattributes)
