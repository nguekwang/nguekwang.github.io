---
title: select-programming-languages
genre: programming
---

OSS
[https://hnavi.co.jp/knowledge/blog/oss/#title2](https://hnavi.co.jp/knowledge/blog/oss/#title2)
free rental server
[https://www.sungrove.co.jp/free-rental-server/](https://www.sungrove.co.jp/free-rental-server/)

メソッド
ITの分野では、オブジェクト指向プログラミングにおけるオブジェクトに対する手続きのことや、通信プロトコルにおける要求の種類などのことをメソッドということが多い

コンストラクタ

**データ中心アプローチ（DOA）：考える優先順位が「データ」->「処理」**

**プロセス中心アプローチ（POA）：考える優先順位が「処理」->「データ」**

通常、アプリケーション設計とデータベース設計は同時並行で行われます。今回は、きれいなデータベース設計を行うためのデータモデリングについて“王道”と“実際”という観点から解説しました。

ツールの登場が“王道”の手順を変えることはままあります。例えば、昔の会計では仕訳入力->仕訳帳->総勘定元帳->試算表->精算表->決算書という手順が王道で、簿記試験でもこれに沿った問題が出ていました。でも会計システムの登場により、仕訳入力するだけで、必要に応じて各種の帳票がさっと出力できるようになっています。

システムを積極的に活用して業務効率を飛躍的に上げる、現代のエンジニアにとってそんなスキルも重要なのだと思います。

仕様書の書き方
[https://qiita.com/ko1/items/9f5f1a2683ea54f12362](https://qiita.com/ko1/items/9f5f1a2683ea54f12362)

オブジェクト指向 カプセルとメッセージ

スクラッチ開発をする
スクラッチ開発をすることで、POSレジを自作することができます。スクラッチ開発とは、既存のプログラムを使わずにゼロからシステムを作り上げる手法のことです。

厳密にいえば、既存のテンプレートなどを一部流用しつつ、自分でソフトウェアを作り上げることをスクラッチ開発と言い、全く既存のシステムなどを用いずにゼロから作り上げることをフルスクラッチ開発と言います。

スクラッチ開発をすることで、独自性の高いシステムを構築することができ、メーカー製のPOSにはない斬新な仕組みを組み込むことが可能です。また、メーカーに依存しないので、システムの打ち切りなどに遭う心配はありません。

スクラッチ開発の流れは以下の通りです。

1. 要件定義
2. 設計
3. 開発
4. テスト

# general-purpose software(system)

web developmentのback-endとして`rails-like`な言語・プラットフォームがある。

[構造化プログラミング](https://ja.wikipedia.org/wiki/構造化プログラミング)

[関数型プログラミングとは？開発言語の種類、メリット解説！｜itトレンド](https://it-trend.jp/development_tools/article/32-0053)
`Rails-like`

元はクライアントサイドだけど、バックエンドも作れる

|  | Julia | Python |
| --- | --- | --- |
| 実行速度 | 高速 | やや遅い |
| ライブラリの種類 | 限定的 | 非常に豊富 |
| 外部連携 | | ^ |
- 引数の評価のタイミング(非正格関数 or 正格関数)
    
    [正格関数と非正格関数について - ogxwx’s blog](https://ogxwx.hatenablog.com/entry/2019/05/18/183427)
    
- type-driven, data-driven, event-driven
    
    
    [データ駆動型とは？意味・定義 | ITトレンド用語 | ドコモビジネス | NTTコミュニケーションズ](https://www.ntt.com/bizon/glossary/j-t/data-driven.html)
    
- 手続き型言語
- コンパイラ、インタプリタ、JIT、中間
- Functional
- Imperative programming
- Declarative programming

# 結論: 名詞的なものを記述するのがオブジェクト指向、動詞的なものを記述するのが手続型
## 日本人テックブロガーは説明が下手くそすぎる
プログラミングは、実際に手を動かしてみないと分からない要素が多いのは事実だ。とはいえ、「インタプリタ」と「コンパイラ」の用語の説明は、全く難しい話ではない。なのに、日本人テックブロガーは「もっと厳密にはこういう仕組みで動いてて...」という初心者が全く欲していない情報まで付け加えてしまう。簡潔に「インタプリタはこう！」「コンパイラはこう！」と言い切った文献は見つけられなかった。

## ズバリ結論
インタプリタ->翻訳と実行を**同時に**行う。
コンパイラ->翻訳と実行を**分けて**行う。
これだけだ。
#### インタプリタ言語
例えばPythonは、Visual Studio Codeの実行ボタンを押したり、ターミナルで`python3 main.py`と打つだけで実行される。実はこの時、Pythonから機械が理解できる「機械語」への**翻訳**と、**実行**を同時に行ってくれているのだ。
#### コンパイラ言語
例えばJavaは、コードを書き終わってすぐはまだ実行できない。
* まず「機械語」への**翻訳**を行う。`javac Main.java`を実行すると、機械語に翻訳された`Main.class`というファイルが作られる。
* 次に「機械語」に翻訳されたコードを**実行**を行う。`java Main`で、翻訳された`Main.class`が実行される。

## インタプリタ言語とコンパイラ言語で"Hello World!"を表示させてみよう
これを実感してもらうために、インタプリタ言語であるShellと、コンパイラ言語であるC言語で"Hello World!"を表示させてみる。この二つにした理由は、ほとんど環境構築をせずに実行できるからだ。

#### 0 ターミナルを開く
ターミナルの開き方が分からない人は、以下の記事でできるようになっておいてほしい。
https://qiita.com/yunaimatsu/items/ef407e1325e0f537d0a0

#### 1 必要なファイル等を作る
* Bash（インタプリタ言語）用のフォルダを作る。
* そのフォルダの中に`hello_world.sh`というファイルを作る（Windowsは`hello_world.bat`というファイルを作る）。
* C言語（コンパイラ言語）用のフォルダを作る。
* そのフォルダの中に`hello_world.c`というファイルを作る。

これらの作業を一発でするためには、(以下)このコマンドをターミナルにコピペして`Enter`。

(以下)**Mac, Linux**用
```
mkdir bash c && touch bash/hello_world.sh c/hello_world.c
```
(以下)**Windows**用
```
mkdir bash; mkdir c; New-Item -ItemType file -Path bash/hello_world.bat; New-Item -ItemType file -Path c/hello_world.c
```
### 2 インタプリタ言語で"Hello World!"
まず、**翻訳**と**実行**を同時にやってくれるインタプリタ言語で"Hello World!"を表示させよう。
* ①`bash`フォルダの中の、`hello_world.sh`（Windowsの人は`hello_world.bat`）を開く。
`![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3629535/8090f51b-1fed-1a8a-22fe-fef3778e2690.png)`
* (2)Hello World!を表示させるコードをコピペ

(以下)**Mac, Linux**用コード
```

```
(以下)**Windows**用コード
```
@echo off
echo Hello World!
```

### 3 コンパイル言語で"Hello World!"
* `bash`フォルダの中の、`hello_world.c`を開く。
`![image.png](https://qiita-image-store.s3.ap-northeast-1.amazonaws.com/0/3629535/8090f51b-1fed-1a8a-22fe-fef3778e2690.png)`
* Hello World!を表示させるコードをコピペ
```
#include <stdio.h>

int main() {
    printf("Hello, World!\n");
    return 0;
}
```

## Linuxを使おう、英語のテックブログやGithub CopilotなどのAIでプログラミングを学ぶようにしよう

A conceptual comparison of two foundational paradigms in data modeling, with focus on structure, philosophy, and practical trade-offs.

---

## Overview

| Dimension | Relational Model | Object-Oriented Model |
| --- | --- | --- |
| Origin | E.F. Codd, 1970 | Emerged from OOP languages (1980s–90s) |
| Core unit | Table (relation) | Object (instance of a class) |
| Data representation | Rows and columns | Attributes and methods encapsulated in objects |
| Relationships | Foreign keys, joins | Object references / pointers |
| Schema flexibility | Fixed schema | Flexible; inheritance and polymorphism |
| Query language | SQL | OQL, or language-native APIs |
| Typical systems | PostgreSQL, MySQL, Oracle | db4o, ObjectDB, Versant |

---

## 1 Relational Model

### Core Philosophy

The relational model treats all data as **relations** — two-dimensional tables consisting of rows (tuples) and columns (attributes). Introduced by E.F. Codd in his 1970 paper, it is grounded in **set theory** and **first-order predicate logic**.

### Key Characteristics

- **Atomicity of values**: Each cell holds a single, indivisible value (1NF).
- **Schema-first design**: Structure is defined before data is stored.
- **Declarative querying**: SQL lets you specify *what* you want, not *how* to retrieve it.
- **Referential integrity**: Relationships are enforced via foreign key constraints.
- **Normalization**: Data is decomposed to minimize redundancy (1NF -> BCNF).

### Strengths

- Mature ecosystem with decades of tooling, optimization, and standards.
- Strong consistency guarantees (ACID transactions).
- Excellent for structured, tabular data with well-defined relationships.
- SQL is universally understood and portable across platforms.

### Limitations

- **Object-relational impedance mismatch**: Mapping complex OOP class hierarchies to flat tables is awkward and often requires ORMs (e.g., SQLAlchemy, Hibernate).
- Poor fit for deeply nested or graph-like data.
- Schema changes can be disruptive in production environments.

---

## 2 Object-Oriented Model

### Core Philosophy

The object-oriented data model stores data as **objects** — the same constructs used in object-oriented programming. Each object bundles **state** (attributes) and **behavior** (methods), and objects are organized through **class hierarchies**.

### Key Characteristics

- **Encapsulation**: Data and logic are co-located within an object.
- **Inheritance**: Classes can extend other classes, reusing structure and behavior.
- **Polymorphism**: Different object types can respond to the same interface differently.
- **Object identity**: Each object has a unique identity (OID) independent of its values.
- **Complex types**: Supports nested objects, collections, and user-defined types natively.

### Strengths

- Natural fit for complex domain models (e.g., CAD, multimedia, scientific data).
- No impedance mismatch — objects persist as-is, no translation layer needed.
- Reusability through class hierarchies and composition.
- Better suited for graph-like and recursive structures.

### Limitations

- Ad-hoc querying is less powerful and standardized than SQL.
- Smaller ecosystem; fewer large-scale production deployments.
- Weaker support for cross-object aggregations and analytical queries.
- Schema evolution (versioning objects over time) can be complex.

---

## 3 The Impedance Mismatch Problem

One of the most practically important differences is the **object-relational impedance mismatch** — the friction that arises when an application written in an OOP language (Python, Java, etc.) interacts with a relational database.

| OOP Concept | Relational Equivalent | Mismatch |
| --- | --- | --- |
| Class | Table | Class hierarchies don't map cleanly to flat tables |
| Object instance | Row | A single object may span multiple tables |
| Object reference | Foreign key | References are navigated differently (pointer vs. join) |
| Collection (list, set) | Junction table | Requires extra schema ceremony |
| Inheritance | Table-per-class / single table | All strategies involve trade-offs |

ORMs (Object-Relational Mappers) like **SQLAlchemy**, **Django ORM**, and **Hibernate** exist precisely to bridge this gap — but they introduce their own complexity and performance considerations.

---

## 4 Object-Relational Model (Hybrid)

Modern relational databases have adopted features from the object-oriented world, giving rise to the **object-relational model**:

- **PostgreSQL**: Supports user-defined types, table inheritance, arrays, JSON/JSONB, and composite types.
- **Oracle**: Object types, nested tables, and REFs.

This hybrid approach allows structured querying via SQL while supporting richer, more complex data types — reducing (but not eliminating) the impedance mismatch.

---

## 5 When to Use Which

| Use Case | Recommended Model |
| --- | --- |
| Transactional business data (orders, users, payments) | Relational |
| Analytical / reporting workloads | Relational |
| Complex domain objects with deep hierarchies | Object-Oriented |
| Engineering / CAD / scientific simulation data | Object-Oriented |
| Mixed workloads with rich types | Object-Relational (PostgreSQL) |
| Highly connected data (social graphs, knowledge graphs) | Graph DB (Neo4j) — neither model fits well |

---

## Summary

The relational model excels at **structured, tabular data** with well-defined relationships and benefits from SQL's expressive querying and a mature tooling ecosystem. The object-oriented model is a natural fit when **data complexity mirrors OOP class structures** — reducing the translation layer between application and storage.

In practice, the relational model dominates general-purpose production systems, while object-oriented databases occupy specialized niches. The object-relational hybrid (PostgreSQL being the prime example) represents a pragmatic middle ground increasingly adopted by modern data teams.

---

> **Related pages:** RDB — The Backbone of Data · SQL Data Types — Complete Reference · Database Normalization
> 

Two foundational paradigms for organizing and representing data — each with distinct philosophical roots and practical trade-offs.

---

## What Is a Data Model?

A **data model** defines how data is structured, stored, and manipulated. It determines what kinds of entities can exist, how they relate to one another, and what operations are valid. The relational model and the object-oriented model represent two competing answers to this question.

---

## The Relational Model

Proposed by E.F. Codd in 1970, the relational model organizes all data into **tables** (formally called *relations*). Each table consists of rows (tuples) and columns (attributes). Relationships between entities are expressed through shared keys — not physical pointers.

### Core Principles

- **Data is flat.** Every entity is a row in a table. Complex hierarchies must be decomposed into multiple tables and reconstructed via joins.
- **Identity through values.** Two rows are the same if their key values match. There is no notion of object identity separate from data content.
- **Set-oriented operations.** SQL operates on entire sets of rows at once, not individual records. This makes it declarative — you describe *what* you want, not *how* to get it.
- **Schema is explicit and enforced.** Column types, constraints, and relationships are defined upfront and enforced by the database engine.
- **Normalization.** Data is organized to eliminate redundancy and preserve consistency (see: Database Normalization).

### Strengths

- Mature, well-understood theory (relational algebra, SQL)
- Excellent for structured, tabular data with stable schemas
- Strong consistency guarantees via ACID transactions
- Powerful querying across arbitrary combinations of data

### Weaknesses

- **Object-relational impedance mismatch.** Mapping complex object graphs (inheritance, composition) to flat tables is awkward and requires ORMs.
- Less natural for hierarchical or graph-shaped data
- Schema changes can be expensive in production systems

---

## The Object-Oriented Model

The object-oriented (OO) model emerged from programming languages like Smalltalk and C++ in the 1980s. It represents data as **objects** — self-contained units that encapsulate both state (attributes) and behavior (methods).

### Core Principles

- **Encapsulation.** An object bundles its data and the operations that act on it. External code interacts through a defined interface, not raw data fields.
- **Identity.** Every object has a unique identity (OID — Object Identifier) independent of its attribute values. Two objects can be equal in content yet remain distinct entities.
- **Inheritance.** Objects can inherit structure and behavior from parent classes, enabling reuse and polymorphism.
- **Complex types.** Objects can contain other objects, lists, and nested structures natively — no decomposition required.
- **Persistence as an extension.** In object-oriented databases (OODBs), objects are stored directly without transformation.

### Strengths

- Natural fit for complex, hierarchical, or graph-shaped data
- No impedance mismatch — the database speaks the same language as the application code
- Supports rich, user-defined types
- Easier to model real-world domains with inheritance and polymorphism

### Weaknesses

- Querying is less standardized and often less expressive than SQL
- Weaker theoretical foundations compared to relational algebra
- Limited ecosystem, tooling, and industry adoption relative to RDBMS
- Encapsulation can make ad-hoc analysis harder

---

## Side-by-Side Comparison

| Dimension | Relational Model | Object-Oriented Model |
| --- | --- | --- |
| Fundamental unit | Table (relation) / Row (tuple) | Object (instance of a class) |
| Identity | Value-based (primary key) | Object identity (OID), independent of values |
| Data structure | Flat, normalized tables | Nested, hierarchical, graph-shaped objects |
| Behavior | Separated (logic lives in application or procedures) | Encapsulated within the object (methods) |
| Relationships | Foreign keys + joins | Direct object references / pointers |
| Inheritance | Not natively supported (workarounds required) | Core feature of the model |
| Schema | Explicit, enforced upfront | Defined by class hierarchy; can be more flexible |
| Query language | SQL (declarative, set-based) | OQL or navigational access (object-by-object) |
| Theoretical basis | Relational algebra, set theory | Object-oriented programming theory |
| Typical use cases | Transactional systems, analytics, reporting | CAD/CAM, telecom, scientific data, complex domains |
| Impedance mismatch | Yes — requires ORM to bridge to OOP languages | No — model mirrors application objects directly |

---

## The Impedance Mismatch Problem

One of the most practically significant differences is the **object-relational impedance mismatch** — the friction that arises when using a relational database from an object-oriented application.

Relational databases think in terms of tables and rows. Object-oriented languages think in terms of objects with inheritance, collections, and references. Translating between the two requires a mapping layer (ORM — Object-Relational Mapper), which adds complexity, can produce inefficient queries, and sometimes obscures what the database is actually doing.

The OO model sidesteps this entirely: the persistence layer stores exactly what the application layer creates.

---

## The Object-Relational Compromise

In practice, neither model "won" outright. Most modern relational databases have adopted object-oriented extensions:

- **User-defined types (UDTs)** allow custom composite types within tables
- **Inheritance** is partially supported in systems like PostgreSQL
- **JSON/JSONB columns** allow semi-structured, nested data within a relational schema
- **Arrays and nested records** are available in BigQuery, Snowflake, and others

These hybrid systems are sometimes called **Object-Relational Database Management Systems (ORDBMSs)**.

---

## Summary

The relational model excels at structured, queryable, consistent data with a stable schema — and it dominates enterprise and analytical workloads. The object-oriented model excels at complex, deeply nested domains where the application and database should speak the same language — but has seen limited mainstream adoption outside of niche use cases.

Understanding both models clarifies not just database design, but why ORMs exist, why NoSQL emerged, and how modern hybrid databases try to get the best of both worlds.
.
# serviceability

- Comment_out
    
    `![Untitled](../images/untitled.png)`
    
    
    `![Untitled](../images/untitled-2.png)`
    
    
    
- dead_code
    
    IDEでデッドコード消せ、仕様変わって復活してバグ起こすから
    
- magic number
    
    数字は説明せずに使ってはダメ！
    
    定数として、数字を覆い隠して使え
    
- ありがた迷惑先回り
    
    おせっかいで変に先回りしたら返って害になる。
    
- 型執着
    
    意味の違う複数の値は、別の変数に格納せよ
    
- global_variable
    
    
- コピペ
- マズローのハンマー
    
    新しい技術使ってみたくなる病
    
    プログラミングはあくまで問題解決の一つであり、より保守性高い設計をするべき。そもそもプログラミングしないで良くなる代替案ないか？
    

[【徹底解説】『良いコード/悪いコードで学ぶ設計入門』の要約と活用方法](https://zenn.dev/nameless_sn/articles/point_mino_techbook)

UML book by [Martin Fowler](https://martinfowler.com/)
