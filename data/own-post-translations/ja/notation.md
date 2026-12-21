---
title: SQLの表記法
---

## 概要
以下の違いを区別しない。
- 空白
  - インデント
  - 改行
- 大文字・小文字

## 空白とインデント

- 半角（ASCII）スペースはいくつあっても同一に扱われる。1個のスペースと10個のスペースは同じ効果を持つ。
- 改行とインデントはエンジンによって無視され、人間にとっての可読性のためだけに存在する。
- **全角（Unicode）スペース（　）は、ほとんどのSQLエンジンにおいて空白として認識されず**、構文エラーの原因となる。これは文書からコピーした場合や、日本語IMEを有効にしたまま入力した場合によく現れる。
- キーワードと識別子を区切るには、少なくとも1個の半角スペースが必要である（例：`SELECT id`は有効であるが、`SELECTid`は無効である）。

## カンマ

カンマは、列リスト、値リストまたは式リストの各項目を区切るために**必須**である。カンマは構文要素であり、任意の書式ではない。

カンマの位置については2つの慣習がある。

```sql
-- Trailing comma (most common)
SELECT
    id,
    name,
    email
FROM users;

-- Leading comma (preferred by some for diff readability)
SELECT
    id
  , name
  , email
FROM users;
```


いずれのスタイルも構文上有効である。どちらか一方を選び、プロジェクト内で一貫して適用すること。


---


## セミコロン


| 状況                                      | セミコロンは必要か                |
| -------------------------------------------- | ---------------------------------- |
| 単一のクエリ（ほとんどの環境）             | 任意                           |
| 1回の実行における複数のクエリ            | 文の終端記号として必須 |
| 手続き型SQL（PL/pgSQL、ストアドプロシージャ） | ブロック内で必須             |

**ベストプラクティス：** 常にセミコロンを付けること。セミコロンは曖昧さを防ぎ、すべての環境で機能し、複数の文を一度に送信する場合には必ず必要となる。

## 引用符


| 引用符の種類            | 用途                                                           |
| --------------------- | ------------------------------------------------------------------ |
| 単一引用符`'...'` | 文字列リテラルおよび日付値（SQL標準）                     |
| 二重引用符`"..."` | 識別子（列名・テーブル名）の引用。文字列値には**使用しない** |

```sql
-- Correct
WHERE purchased_at = '2017-07-01'

-- Avoid: double quotes for string values (fails in PostgreSQL)
WHERE purchased_at = "2017-07-01"
```


---


## WHERE句とAND / OR
SQLクエリには`WHERE`句を**1つ**しか含めることができない。複数の絞り込み条件は、その単一の句の中で`AND`または`OR`を用いて結合しなければならない。

```sql
-- Incorrect: two WHERE clauses
SELECT *
FROM purchases
WHERE price = 1000
WHERE purchased_at = '2017-07-01';  -- syntax error

-- Correct: one WHERE clause with AND
SELECT *
FROM purchases
WHERE price = 1000
AND purchased_at = '2017-07-01';
```


---


## まとめ


| 要素             | 構文上必須か        | 備考                                  |
| ------------------- | ------------------------------ | -------------------------------------- |
| インデント         | いいえ                             | 可読性のために使用する                    |
| スペースの数    | いいえ（トークン間に最低1個）      | 半角スペースはいくつでもよい |
| 全角スペース   | —                              | 決して使用しない。エラーの原因となる               |
| カンマ              | はい（リスト項目間）       | 後置・前置のいずれのスタイルも有効   |
| セミコロン          | 状況による                    | 常に推奨                     |
| 単一引用符       | はい（文字列・日付リテラル） | 二重引用符よりも優先する              |
| 単一のWHERE句 | はい                            | 複数の条件にはAND / ORを用いる   |


# エイリアス
テーブル名および列名に使用できる。

## 基本構文
```sql
SELECT alias.column
FROM table_name alias;

-- The AS keyword is optional but improves readability
SELECT alias.column
FROM table_name AS alias;
```

## エイリアスを使用する理由

- **入力が短くなる**：`orders.order_date`の代わりに`o.order_date`と書ける。
- **列の曖昧さを解消する**：2つのテーブルが同じ列名を持つ場合（例：両方に`id`や`name`がある場合）に不可欠である。
- **可読性**：長く、複数のテーブルにわたるクエリを追いやすくする。

## テーブル名が同じ文字で始まる場合
`c`のような1文字のエイリアスは、複数のテーブルが同じ頭文字を持つ場合に曖昧になる。以下に3つの実践的な方策を示す。

### 方策1：意味のある複数文字のエイリアスを使用する（推奨）
短いが説明的で、互いに明確に区別できる略語を選ぶ。
```sql
-- Schema
CREATE TABLE customers   (id INT, name VARCHAR(100));
CREATE TABLE categories  (id INT, name VARCHAR(100));
CREATE TABLE coupons     (id INT, code VARCHAR(50));

-- Query
SELECT cust.name, cat.name, coup.code
FROM customers  cust
JOIN categories cat  ON cust.id = cat.id
JOIN coupons    coup ON cust.id = coup.id;
```
これは実運用のコードにおいて最も一般的な慣習である。

### 方策2：2文字の略語を使用する
名前が似すぎていて3文字のエイリアスでは区別できない場合は、先頭の2文字を使用する。
```sql
SELECT cu.name, ca.name, co.code
FROM customers  cu
JOIN categories ca ON cu.id = ca.id
JOIN coupons    co ON cu.id = co.id;
```


簡潔で一貫性があるが、方策1ほど一見して意味が分かるものではない。


### 方策3：完全なテーブル名を使用する（エイリアスなし）


クエリが短い場合や文書化を目的として書かれる場合には、完全な名前を用いることですべての曖昧さが取り除かれる。


```sql
SELECT customers.name, categories.name, coupons.code
FROM customers
JOIN categories ON customers.id = categories.id
JOIN coupons    ON customers.id = coupons.id;
```


より冗長であるが、誤読の余地をまったく残さない。


---


## 方策の比較


| 方策         | 例               | 適した場面                            |
| ---------------- | --------------------- | ----------------------------------- |
| 意味のあるエイリアス | `cust`、`cat`、`coup` | ほとんどの状況（明確かつ簡潔） |
| 2文字のエイリアス | `cu`、`ca`、`co`      | 類似したテーブル名が多い場合            |
| 完全なテーブル名  | `customers`           | 短いクエリまたは文書化      |


---


## 列エイリアス


エイリアスは列にも適用でき、2つのテーブルに同名の列がある場合に特に有用である。


```sql
SELECT
    cust.name AS customer_name,
    cat.name  AS category_name
FROM customers  cust
JOIN categories cat ON cust.id = cat.id;
```


`AS customer_name`と`AS category_name`がなければ、両方の列は結果において単に`name`として表示され、区別できなくなる。


---


## 黄金律

> エイリアスはクエリを**読みやすく**するものであるべきであり、読みにくくするものであってはならない。スキーマに不慣れな人が`c`の意味を調べる必要があるならば、そのエイリアスは益よりも害をもたらしている。
