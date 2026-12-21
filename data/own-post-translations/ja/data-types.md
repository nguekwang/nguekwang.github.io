---
title: SQLデータ型 — 完全リファレンス
---

SQLデータ型の包括的なリファレンスを、カテゴリ別に整理して示す。SQL標準の型と、主要ベンダー固有の拡張の両方を扱う。

---

##  数値型

### 整数型

| 型 | サイズ | 範囲（符号付き） | 備考 |
| --- | --- | --- | --- |
| `TINYINT` | 1バイト | -128～127/0～255 | MySQL固有。SQL標準には含まれない |
| `SMALLINT` | 2バイト | -32,768～32,767 | SQL-92標準 |
| `MEDIUMINT` | 3バイト | -8,388,608～8,388,607 | MySQL固有 |
| `INT` / `INTEGER` | 4バイト | 約±21億 | SQL-86標準 |
| `BIGINT` | 8バイト | 約±920京 | 大規模データ向け |

### 真数型

| 型 | 説明 | 備考 |
| --- | --- | --- |
| `DECIMAL(p,s)` | 固定小数点、正確 | SQL-92。金融データに不可欠 |
| `NUMERIC(p,s)` | DECIMALと同じ | SQL-92。ほとんどのDBで動作は同一 |
| `NUMBER(p,s)` | Oracleの汎用数値型 | INT、FLOAT、DECIMALを包含。Oracle固有 |
| `MONEY` | 通貨値 | SQL Server固有 |
| `SMALLMONEY` | より狭い範囲の通貨値 | SQL Server固有 |

### 浮動小数点型

| 型 | サイズ | 備考 |
| --- | --- | --- |
| `FLOAT(n)` | 4または8バイト | 近似値。丸め誤差が生じ得る |
| `REAL` | 4バイト | ほとんどのデータベースでFLOATと同等 |
| `DOUBLE` / `DOUBLE PRECISION` | 8バイト | より高精度の浮動小数点数。近似値 |

> **金額には浮動小数点型を使用しないこと。** 代わりに`DECIMAL`を使用する。

---

##  文字・文字列型

| 型 | 説明 | 備考 |
| --- | --- | --- |
| `CHAR(n)` | 固定長文字列 | 空白で埋められる。SQL-86 |
| `VARCHAR(n)` | 可変長文字列 | 最も一般的に使用される。SQL-92 |
| `VARCHAR2(n)` | 可変長文字列 | VARCHARを改良したOracle固有の型 |
| `NCHAR(n)` | 固定長Unicode | SQL-99。多言語データ向け |
| `NVARCHAR(n)` | 可変長Unicode | SQL-99。国際的なアプリケーション向け |
| `TEXT` | 大容量テキスト（固定の上限なし） | MySQL/PostgreSQL |
| `TINYTEXT` | 最大255バイト | MySQL固有 |
| `MEDIUMTEXT` | 最大16 MB | MySQL固有 |
| `LONGTEXT` | 最大4 GB | MySQL固有 |
| `CLOB` | 文字ラージオブジェクト（Character Large Object） | Oracle/DB2。SQL-99標準 |
| `STRING` | 文字列型の別名 | BigQuery、Hive |

---

##  日付・時刻型

| 型 | 格納内容 | 備考 |
| --- | --- | --- |
| `DATE` | 年、月、日 | SQL-92標準 |
| `TIME` | 時、分、秒 | SQL-92標準 |
| `TIME WITH TIME ZONE` | 時刻＋タイムゾーンオフセット | SQL-92 |
| `DATETIME` | 日付＋時刻（タイムゾーンなし） | MySQL。グローバルなアプリケーションでは避ける |
| `TIMESTAMP` | 日付＋時刻（Unixベース） | SQL-92。タイムゾーンに関する動作は実装により異なる |
| `TIMESTAMP WITH TIME ZONE` | 日付＋時刻＋タイムゾーン | SQL-99。グローバルな用途に推奨 |
| `INTERVAL` | 期間・時間幅 | SQL-92。例：'3 months'、'2 days' |
| `YEAR` | 年のみ | MySQL固有 |
| `SMALLDATETIME` | 日付＋時刻（分単位の精度） | SQL Server固有 |
| `DATETIME2` | 高精度の日付＋時刻 | SQL Server 2008以降 |
| `DATETIMEOFFSET` | 日付＋時刻＋タイムゾーンオフセット | SQL Server固有 |

---

##  バイナリ型

| 型 | 説明 | 備考 |
| --- | --- | --- |
| `BINARY(n)` | 固定長バイナリ | CHARに相当するバイナリ型 |
| `VARBINARY(n)` | 可変長バイナリ | VARCHARに相当するバイナリ型 |
| `BLOB` | バイナリラージオブジェクト（Binary Large Object） | 画像、ファイル、音声。SQL-99 |
| `TINYBLOB` | 最大255バイト | MySQL固有 |
| `MEDIUMBLOB` | 最大16 MB | MySQL固有 |
| `LONGBLOB` | 最大4 GB | MySQL固有 |
| `BYTEA` | バイト配列 | PostgreSQL固有 |
| `RAW(n)` | 生のバイナリデータ | Oracle固有 |
| `IMAGE` | バイナリデータ（レガシー） | SQL Server。VARBINARY(MAX)に置き換えられた |

---

## ブール型

| 型 | 値 | 備考 |
| --- | --- | --- |
| `BOOLEAN` / `BOOL` | TRUE/FALSE/NULL | SQL-99標準。MySQLではTINYINT(1)として格納される |
| `BIT` | 0/1 | SQL Server、MySQL。ベンダー固有 |
| `BIT(n)` | nビットのビット列 | SQL-92標準 |

---

##  半構造化型・複合型

_これらの型は、2010年代にNoSQLとビッグデータの台頭に伴って広く用いられるようになった。_

| 型 | 説明 | 対応製品 |
| --- | --- | --- |
| `JSON` | ネイティブなJSON格納 | MySQL 5.7以降、PostgreSQL 9.2以降、SQL Server 2016以降 |
| `JSONB` | バイナリJSON（インデックス処理が高速） | PostgreSQL固有 |
| `XML` | XML文書の格納 | SQL:2003標準 |
| `ARRAY` | 値の順序付きリスト | PostgreSQL、BigQuery |
| `STRUCT` / `ROW` | 名前と型を持つフィールド（レコードに類似）。ROWはSQL標準 | BigQuery、PostgreSQL |
| `MAP` | キーと値のペア | BigQuery、Hive、Spark SQL |
| `VARIANT` | スキーマに柔軟な半構造化データ | Snowflake固有 |
| `OBJECT` | JSONオブジェクト（スキーマオンリード） | Snowflake固有 |

---

##  特殊型・最新の型

### ID・自動採番

| 型 | 説明 | 備考 |
| --- | --- | --- |
| `UUID` / `UNIQUEIDENTIFIER` | 128ビットのグローバル一意ID | PostgreSQL（UUID）、SQL Server（UNIQUEIDENTIFIER） |
| `SERIAL` | 自動採番整数 | PostgreSQL。SEQUENCEの簡略表記 |
| `AUTOINCREMENT` | 自動採番整数 | SQLite |
| `IDENTITY` | 自動採番（標準） | SQL:2003のGENERATED ALWAYS AS IDENTITYによる |

### 列挙型

| 型 | 説明 | 備考 |
| --- | --- | --- |
| `ENUM` | 事前定義された文字列値の集合 | MySQL、PostgreSQL |
| `SET` | 事前定義されたリストから選ぶ複数の値 | MySQL固有 |

### ネットワーク・アドレス

| 型 | 説明 | 備考 |
| --- | --- | --- |
| `INET` | IPv4またはIPv6アドレス | PostgreSQL固有 |
| `CIDR` | IPネットワークアドレス | PostgreSQL固有 |
| `MACADDR` | MACアドレス | PostgreSQL固有 |

### 空間・地理

| 型 | 説明 | 備考 |
| --- | --- | --- |
| `GEOMETRY` | 汎用的な空間データ | PostGIS、MySQL、SQL Server |
| `GEOGRAPHY` | 測地系の空間データ（地球の曲率を考慮） | PostGIS、SQL Server、BigQuery |
| `POINT` | 単一の座標 | 空間型ファミリーの一部 |
| `LINESTRING` | 点の連なり | 空間型ファミリーの一部 |
| `POLYGON` | 閉じた図形 | 空間型ファミリーの一部 |

### AI・機械学習

| 型 | 説明 | 備考 |
| --- | --- | --- |
| `VECTOR` | 高次元の浮動小数点配列 | pgvector（PostgreSQL）、MySQL 9以降、SQL Server 2025 |

_AI/MLパイプラインにおける類似検索のため、埋め込みベクトルを格納するのに用いられる。_

### SQL Server固有の手続き用型

| 型 | 説明 |
| --- | --- |
| `HIERARCHYID` | ツリー階層内の位置を表す |
| `TABLE` | プロシージャ内で使用するテーブル値変数 |
| `CURSOR` | データベースカーソルへの参照 |
| `SQL_VARIANT` | さまざまなSQL Serverデータ型の値を格納する |

---

##  型の互換性マトリクス

| カテゴリ | MySQL | PostgreSQL | SQL Server | Oracle | BigQuery | Snowflake |
| --- | --- | --- | --- | --- | --- | --- |
| 整数 | OK | OK | OK | OK | OK | OK |
| DECIMAL | OK | OK | OK | OK | OK | OK |
| VARCHAR | OK | OK | OK | OK | OK | OK |
| BOOLEAN | OK | OK | NG（BITを使用） | NG | OK | OK |
| JSON | OK（5.7以降） | OK | OK（2016以降） | OK（12c以降） | OK | OK |
| ARRAY | NG | OK | NG | NG | OK | OK |
| UUID | NG（ネイティブ型なし） | OK | OK | NG | NG | OK |
| VECTOR | OK（9以降） | OK（pgvector） | OK（2025） | OK（23ai） | NG | OK |

---

##  型選択の基本原則

1. **利便性より精度** — 金額には`DECIMAL`を使用し、決して`FLOAT`を使用しない
2. **Unicodeを基本とする** — テキストには、UTF-8照合順序の`NVARCHAR`/`VARCHAR`を優先する
3. **タイムゾーンへの配慮** — グローバルなアプリケーションには`TIMESTAMP WITH TIME ZONE`を使用する
4. **必要十分な最小の型** — `INT`で足りる場合に`BIGINT`を使用しない
5. **JSONか列か** — クエリ対象のフィールドには構造化された列を優先し、`JSON`は真に柔軟なスキーマにのみ使用する
6. **AIワークロードにはVECTOR** — RAGや類似検索のためにMLの埋め込みを格納する場合は`VECTOR`型を使用する

---

##  移植性に関する注意

- ベンダー固有の型は実務で広く使用されているが、SQL実装間で一様に移植できるわけではない。
- 一部の型はベンダー拡張として生まれ、後に部分的に標準化された（例：`JSON`、`UUID`）が、ベンダー固有のままの型もある。
- 移植性のあるSQLを書く際は、標準型（SQL-92/99/2003）を優先し、ベンダー固有の別名を避ける。

# SQLデータ型 — 歴史的変遷


本ページでは、リレーショナルデータベースの黎明期からクラウドとAIの現代に至るまでの、SQLデータ型の歴史をたどる。


---


## 1970年代 — リレーショナルデータベースの誕生


Edgar F. Coddは1970年、IBMにおいてリレーショナルモデルを提唱した。初期のプロトタイプ（System R、INGRES）は数値型と文字型の原始的なサポートを導入し、これが今日のSQL型の概念上の祖先となった。

- 基本的な整数型と浮動小数点型が登場
- 固定長文字列（`CHAR`の前身）が導入される
- 正式な標準はまだなく、各ベンダーがそれぞれ異なる方法を採っていた

---


## 1986年 — SQL-86（最初のANSI標準）


米国規格協会（ANSI）が最初のSQL標準を公表した。


**標準化された中核的な型：**

- `CHAR(n)` — 固定長文字列
- `INTEGER` / `INT` — 整数
- `SMALLINT` — より小さな整数
- `FLOAT` / `REAL` — 浮動小数点数
- `DECIMAL(p,s)` / `NUMERIC(p,s)` — 真数
> これによりベンダーに共通の基盤がもたらされたが、多くのベンダーは独自の型でこれを拡張した。

---


## 1989年 — SQL-89（小規模な改訂）


整合性制約を明確化し、曖昧な点を修正した小規模な改訂である。主要な新データ型は追加されなかったが、標準を強化した。


---


## 1992年 — SQL-92（SQL2）：重要な節目


最も影響の大きかった改訂である。現代のSQLの型体系は、その多くがここに根ざしている。


**追加された新しい型：**

- `VARCHAR(n)` — 可変長文字列
- `DATE` — 暦日（年、月、日）
- `TIME` — 時刻
- `TIMESTAMP` — 日付と時刻の組み合わせ
- `INTERVAL` — 2つの時点間の期間
- `BIT(n)` / `BIT VARYING(n)` — ビット列
- `NCHAR(n)` / `NVARCHAR(n)` — 各国語文字集合（Unicodeサポートの始まり）
- `DOUBLE PRECISION` — より高精度の浮動小数点数
> SQL-92は事実上の基盤となった。現代のデータベースの多くは、今なおこれに準拠している。

---


## 1999年 — SQL-99（SQL3）


SQLは純粋なリレーショナル言語から、オブジェクト指向や複雑なデータをサポートする方向へと進化した。


**追加された新しい型：**

- `BOOLEAN` — 真偽値（ついに標準化された）
- `BLOB` — バイナリラージオブジェクト（画像、ファイルなど）
- `CLOB` — 文字ラージオブジェクト（大容量テキスト）
- `ARRAY` — 値の順序付きコレクション
- `ROW` — 複合型・構造体に類する型
- `REF` — 参照型（オブジェクトリレーショナル）
> PostgreSQLとOracleが、標準を超えたイノベーションを主導し始めた。

---


## 2003年 — SQL:2003


SQLとXMLの統合、および自動生成機能の追加に重点が置かれた。


**主な内容：**

- `XML`型 — ネイティブなXML格納
- `GENERATED ALWAYS AS IDENTITY` — 標準化された自動採番
- 多重集合（マルチセット）型の導入
- ウィンドウ関数の正式化（データの処理方法に影響）

---


## 2006年 — SQL:2006


XQueryのサポートによりXMLとの統合を深化させた。主にXMLを多用する用途向けの、ニッチな改訂である。


---


## 2008年 — SQL:2008

- `TRUNCATE TABLE`の標準化
- `FETCH FIRST n ROWS`/`OFFSET`句の追加
- 型に関する軽微な改良

---


## 2011年 — SQL:2011


**時制データ**のサポート、すなわちデータの過去の状態の格納と照会を導入した。


**新しい概念：**

- `PERIOD FOR`構文
- `AS OF SYSTEM TIME`クエリ
- 双時制テーブル（アプリケーション時間＋システム時間）

---


## 2010年代 — NoSQLとビッグデータの時代


インターネット規模のデータが爆発的に増加するにつれ、リレーショナルデータベースは新たな課題に直面した。新たな型体系を備えた新しいプラットフォームが登場した。


**主な変化：**

- **JSON**のネイティブサポートが追加された（2012年のPostgreSQL 9.2、2015年のMySQL 5.7）
- インデックス処理の高速化のため、PostgreSQL 9.4（2014年）で**JSONB**（バイナリJSON）が導入された
- PostgreSQLで**ARRAY**型が実用的になった
- クラウドデータウェアハウス（BigQuery、Redshift、Snowflake）が`STRUCT`、`ARRAY`、`MAP`、`VARIANT`を導入した
- 主キーの型として`UUID`が一般的になった
- 空間型（`GEOMETRY`、`GEOGRAPHY`）がPostGISを通じて標準化された

---


## 2016年 — SQL:2016


ついに**JSON**がSQL仕様の一部として標準化された。

- `JSON_VALUE()`、`JSON_QUERY()`、`JSON_TABLE()`関数
- 半構造化データが、標準において第一級の扱いを受けるようになる

---


## 2020年代 — クラウド、AI、ベクトルの時代


AIと機械学習の台頭により、データ型のイノベーションに新たな波が生まれた。


**主な進展：**

- **`VECTOR`**型（PostgreSQL向けpgvector拡張、2021年） — AI/MLの類似検索のための高次元埋め込みを格納する
- Snowflakeの**`VARIANT`**/**`OBJECT`** — スキーマに柔軟な半構造化ストレージ
- BigQueryの`JSON`ネイティブ型（2022年）
- MySQL、SQL Server、クラウドデータベースにベクトル検索機能が追加された
- グローバルなSaaSアプリケーションにおいて、**`TIMESTAMP WITH TIME ZONE`**が極めて重要になる

---


## 年表のまとめ


| 年 | 標準・出来事 | 導入された主な型 |
| --- | --- | --- |
| 1970年代 | Coddのリレーショナルモデル | 概念上の整数型、文字型 |
| 1986年 | SQL-86（ANSI） | CHAR、INTEGER、FLOAT、DECIMAL |
| 1992年 | SQL-92 | VARCHAR、DATE、TIME、TIMESTAMP、INTERVAL |
| 1999年 | SQL-99 | BOOLEAN、BLOB、CLOB、ARRAY、ROW |
| 2003年 | SQL:2003 | XML、IDENTITY |
| 2011年 | SQL:2011 | 時制型・双時制型 |
| 2012～2015年 | ベンダーによるイノベーション | JSON、JSONB、UUID |
| 2016年 | SQL:2016 | JSONの標準化 |
| 2021年以降 | AI/ML時代 | VECTOR、VARIANT、OBJECT |
