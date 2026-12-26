---
title: 文字エンコーディング
genre: computers
---

## 文字エンコーディング——このほかにも多数存在する：
## ASCII
## EBCDIC
## EUC
## S-JIS
## UCS-2
## UCS-4
## UCS-8
## UCS-16
## UTF
## UTF-8
## UTF-16
## Unicode

- ISO-8859-1（Latin-1）、ISO-8859-2、…
- UTF-16、UTF-32
- EUC-JP、EUC-KR
- GBK／GB18030（簡体字中国語）
- Big5（繁体字中国語）
- Windows-1252
- EBCDIC（IBMメインフレーム）
- KOI8-R（キリル文字）
  
## 改行コード——挙げられた3種類（CRLF、LF、CR）が、広く使われているものの実質的にすべてである。ニッチなものとしては、次のようなものもある：
- NEL（Next Line、U+0085）——EBCDIC／IBMシステム
- LS（Line Separator、U+2028）——Unicode標準
- PS（Paragraph Separator、U+2029）——Unicode標準

## エンコーディング

### 文字コード

UCS-2

UCS-4

UTF-8

UTF-16

Unicode

EUC

S-JIS

EBCDIC

ASCII

マルチメディアの表現

## 文字エンコーディングの補足

本記事は、[文字エンコーディング](../character-encoding/)の空の見出しを補うものである。元の記事は執筆時のまま残している。

## 文字集合とエンコーディング

- 文字集合（符号化文字集合）は、各文字に番号、すなわち符号位置を割り当てる。Unicodeは`A`に符号位置U+0041を、`あ`にU+3042を割り当てている。
- エンコーディング（文字符号化形式および文字符号化スキーム）は、その番号をどのようなバイト列で格納するかを定める。UTF-8はU+3042を3バイトの`E3 81 82`として、UTF-16は2バイトの`30 42`として格納する。

Unicodeは文字集合である。UTF-8、UTF-16、UTF-32はそのエンコーディングである。

## 元の記事に挙げられたエンコーディング

| 名称 | 概要 | 1文字あたりのバイト数 |
| --- | --- | --- |
| ASCII | 128文字（英字、数字、記号、制御コード）。1963年に米国で標準化された | 1（7ビットを使用） |
| EBCDIC | IBMが自社のメインフレーム用に定めた8ビットコードで、ASCIIとの互換性はない。現在もIBM z/OSで使われている | 1 |
| EUC | Extended Unix Code。ASCIIに、最上位ビットを立てたバイトで表す各国の文字集合を加えたもの。日本語用のEUC-JP、韓国語用のEUC-KRがある | 1～3（EUC-JP） |
| Shift_JIS | マイクロソフトとアスキーが定めた日本語用コード。漢字のバイトは1バイトカタカナの範囲を避けているが、2バイト目が`\`などのASCII文字と同じ値になることがある | 1または2 |
| UCS-2 | Unicodeの当初の16ビット形式。U+0000からU+FFFFまでしか扱えず、絵文字などの補助文字を格納できない。UTF-16に置き換えられた | 2 |
| UCS-4 | 各文字を32ビットの数値で表す。現在はUTF-32と同一である | 4 |
| UTF-8 | Unicodeを1～4バイトで表す。ASCIIのテキストはそのまま変わらない。ウェブで通常使われるエンコーディングである | 1～4 |
| UTF-16 | Unicodeを16ビット単位で表す。U+FFFFを超える文字は2単位（サロゲートペア）を使う。Windows、Java、JavaScriptの文字列の内部で使われている | 2または4 |
| UTF-32 | すべての文字を32ビットの1単位で表すUnicode | 4 |

元の見出しにあるUCS-8とUCS-16は標準の名称ではない。UCS（ISO/IEC 10646）が定義したのはUCS-2とUCS-4のみである。8ビットおよび16ビットのUnicodeの形式は、UTF-8、UTF-16と呼ばれる。

UTFはUnicode Transformation Format（ISO/IEC 10646ではUCS Transformation Format）の略であり、符号位置をバイト列に変換する方式を指す。

## バイト順

UTF-16とUTF-32は1バイトより大きい数値を格納するため、バイト順が問題となる。UTF-16BEは上位バイトを先に置き、UTF-16LEは下位バイトを先に置く。ファイルの先頭にバイト順マーク（BOM）であるU+FEFFを置いて、どちらであるかを示すことができる。`FE FF`はビッグエンディアンを、`FF FE`はリトルエンディアンを意味する。UTF-8にはバイト順がないが、一部のWindowsツールは現在もUTF-8ファイルの先頭に`EF BB BF`を書き込む。

## 改行コード

| 名称 | バイト | 使用されている環境 |
| --- | --- | --- |
| LF | `0A` | Linux、macOS、その他のUnix系システム |
| CRLF | `0D 0A` | Windows、およびHTTPと電子メールのヘッダーの改行 |
| CR | `0D` | 旧Mac OS（バージョン9まで） |

Gitでは、`core.autocrlf`の設定または`.gitattributes`ファイルによって、これらを相互に変換できる。

## 出典

- [Unicode標準 第3章：適合性（符号化形式）](https://www.unicode.org/versions/latest/core-spec/chapter-3/)
- [Unicode FAQ：UTF-8、UTF-16、UTF-32とBOM](https://www.unicode.org/faq/utf_bom.html)
- [RFC 3629：UTF-8](https://www.rfc-editor.org/rfc/rfc3629)
- [RFC 2781：UTF-16](https://www.rfc-editor.org/rfc/rfc2781)
- [WHATWG Encoding Standard](https://encoding.spec.whatwg.org/)
- [Gitドキュメント：gitattributes](https://git-scm.com/docs/gitattributes)
