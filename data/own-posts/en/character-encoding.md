---
title: character-encoding
genre: computers
---

## Character Encodings — many more exist:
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

- ISO-8859-1 (Latin-1), ISO-8859-2, ...
- UTF-16, UTF-32
- EUC-JP, EUC-KR
- GBK / GB18030 (Simplified Chinese)
- Big5 (Traditional Chinese)
- Windows-1252
- EBCDIC (IBM mainframes)
- KOI8-R (Cyrillic)
  
## Line Endings — the three you listed (CRLF, LF, CR) are essentially the complete set of widely-used ones. There are a few niche additions:
- NEL (Next Line, U+0085) — EBCDIC/IBM systems
- LS (Line Separator, U+2028) — Unicode standard
- PS (Paragraph Separator, U+2029) — Unicode standard

## Encoding

### Character code

UCS-2

UCS-4

UTF-8

UTF-16

Unicode

EUC

S-JIS

EBCDIC

ASCII

Representation of multimedia

## character-encoding supplement

This post fills in the empty headings of [character-encoding](../character-encoding/). The original post is kept as it was written.

## Character set and encoding

- A character set (coded character set) gives each character a number, its code point. Unicode gives `A` the code point U+0041 and `あ` U+3042.
- An encoding (character encoding form and scheme) decides which bytes store that number. UTF-8 stores U+3042 as the three bytes `E3 81 82`, and UTF-16 as the two bytes `30 42`.

Unicode is the character set. UTF-8, UTF-16 and UTF-32 are its encodings.

## The encodings in the original post

| Name | What it is | Bytes per character |
| --- | --- | --- |
| ASCII | 128 characters: English letters, digits, symbols, control codes. Standardised in the US in 1963 | 1 (7 bits used) |
| EBCDIC | IBM's 8-bit code for its mainframes, not compatible with ASCII. Still used on IBM z/OS | 1 |
| EUC | Extended Unix Code: ASCII plus a national character set in bytes with the top bit set. EUC-JP for Japanese, EUC-KR for Korean | 1 to 3 (EUC-JP) |
| Shift_JIS | Microsoft and ASCII Corporation's Japanese code. Kanji bytes avoid the single-byte katakana range, but their second byte can look like an ASCII character such as `\` | 1 or 2 |
| UCS-2 | The original 16-bit form of Unicode. Only covers U+0000 to U+FFFF and cannot store emoji or other supplementary characters. Replaced by UTF-16 | 2 |
| UCS-4 | Each character as a 32-bit number. Now the same as UTF-32 | 4 |
| UTF-8 | Unicode in 1 to 4 bytes. ASCII text is unchanged. The usual encoding of the web | 1 to 4 |
| UTF-16 | Unicode in 16-bit units. Characters above U+FFFF use two units (a surrogate pair). Used inside Windows, Java and JavaScript strings | 2 or 4 |
| UTF-32 | Unicode with every character in one 32-bit unit | 4 |

UCS-8 and UCS-16 in the original headings are not standard names. UCS (ISO/IEC 10646) defined only UCS-2 and UCS-4. The 8-bit and 16-bit Unicode forms are called UTF-8 and UTF-16.

UTF stands for Unicode Transformation Format (in ISO/IEC 10646, UCS Transformation Format): a way to turn code points into bytes.

## Byte order

UTF-16 and UTF-32 store numbers wider than one byte, so the byte order matters. UTF-16BE puts the high byte first, and UTF-16LE the low byte first. A file can start with U+FEFF, the byte order mark (BOM), to say which: `FE FF` means big-endian and `FF FE` little-endian. UTF-8 has no byte order, but some Windows tools still write `EF BB BF` at the start of a UTF-8 file.

## Line endings

| Name | Bytes | Used by |
| --- | --- | --- |
| LF | `0A` | Linux, macOS, other Unix systems |
| CRLF | `0D 0A` | Windows, and the line ending of HTTP and email headers |
| CR | `0D` | Classic Mac OS (up to version 9) |

Git can convert between them with the `core.autocrlf` setting or a `.gitattributes` file.

## Sources

- [The Unicode Standard, chapter 3: Conformance (encoding forms)](https://www.unicode.org/versions/latest/core-spec/chapter-3/)
- [Unicode FAQ: UTF-8, UTF-16, UTF-32 and BOM](https://www.unicode.org/faq/utf_bom.html)
- [RFC 3629: UTF-8](https://www.rfc-editor.org/rfc/rfc3629)
- [RFC 2781: UTF-16](https://www.rfc-editor.org/rfc/rfc2781)
- [WHATWG Encoding Standard](https://encoding.spec.whatwg.org/)
- [Git documentation: gitattributes](https://git-scm.com/docs/gitattributes)
