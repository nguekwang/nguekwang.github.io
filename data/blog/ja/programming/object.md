---
title: オブジェクト［コレクション］
---

実行可能：いいえ

オブジェクト：キーと値のペアを格納する入れ物。

`{
    key0: "value0",
    key1: "value1",
    key2: "value2",
    ...
    keyN: "valueN"
}`

- プリミティブではないすべてのデータ型の基本となる型。
- データの集合や、より複雑な実体を格納できる。

- メモリ
    
    変数を管理する入れ物のようなもの。変数宣言では変数ごとに値の場所（アドレス）を管理していた。オブジェクトでは複数の値を一つのまとまり（構造体）として管理できる。
    
    

### オブジェクト

- **初期化（定義）**
    
    オブジェクトを使用するには、オブジェクトを初期化する（機能を使用可能にする）必要がある。
    
    ```jsx
    let myObject = {
    	myKey1: "myValue1",
    	myKey2: "myValue2",
    	myKey3: "myValue3",
    };
    
    console.log(myObject);
    console.log(myObject.myKey1);
    console.log(myObject["myKey1"]);
    ```
    
    
    キー名は、有効な識別子の命名規則に従っている限り、必ずしも引用符で囲む必要はない。
    
    ```jsx
    let person = {
      "full name": "Alice Smith", // Spaces require quotes
      "age#": 25, // Special characters require quotes
      "1stLanguage": "English" // Starting with a number requires quotes
    };
    ```
    
- **取得（表示）**
    
    ```jsx
    console.log(myObject.myKey1);
    console.log(myObject["myKey1"]);
    ```
    
    
    - 表記法
        
        このオブジェクトリテラル構文では引用符を明示的に付けて書かれていないが、プロパティ名（キー）は通常、文字列として扱われる。
        
        変数・定数をオブジェクトの中のキーに組み込む、或いはプロパティの指定に変数を使用する場合は**Bracket notation**を、他の場合は簡潔に書ける**Dot notation**で書ける。
        
        ES6から
        
- **編集（変更）**
    
    オブジェクト名・キー名を編集（`=`の機能を使っているだけ。）
    
    ```jsx
    myObject.newKey = myObject.myKey1;
    myObject[newKey] = myObject.myKey1;
    
    // `=` takes right operand and assigns it to left operand.
    ```
    
    値を編集
    
    ```jsx
    myObject.myKey1 = "newValue1";
    myObject["myKey1"] = "newValue1";
    
    console.log(myObject);
    console.log(myObject.myKey1);
    console.log(myObject["myKey1"]);
    ```
    
    
- **追加**
    
    ```jsx
    myObject.newKey = "newValue";
    myObject["newKey"] = "newValue";
    
    console.log(myObject);
    console.log(myObject.myKey1);
    console.log(myObject["myKey1"]);
    ```
    
    
- **削除**
    
    ```jsx
    delete myObject.myKey1;
    delete myObject["myKey1"];
    
    console.log(myObject);
    console.log(myObject.myKey1);
    console.log(myObject["myKey1"]);
    ```
    
    
    

### メソッド（オブジェクトのサブセット）

- **初期化（定義）**
    
    ```jsx
    let myObject = {
    	myFunction: function([parameter]){
    		// Processing
    	}
    };
    ```
    
- **実行**
    
    ```jsx
    myObject.myFunction("parameter");
    ```
    
- **編集（変更）**
    
    ```jsx
    myObject.myFunction = function(){};
    ```
    
- **追加**
    
    ```jsx
    myObject.newFunction = function(){};
    ```
    
- **削除**
    
    ```jsx
    delete myObject.myFunction;
    delete myObject["myFunction"];
    ```
    

---

- 省略構文（ES6から使用可能だが、ほとんど使われない）
    1. 演算子`function`を省略できる
    
    ```jsx
    // Instead of writing this
    let myObject = {
    	myFunction: function([parameter]){
    		// Processing
    	}
    };
    
    // You can write
    let myObject = {
    	myFunction(){
    		// Processing
    	}
    };
    
    let myVariable = "myValue";
    function myFunction(){
    	// Processing
    };
    ```
    
    1. 識別子（変数名または定数名）をそのままプロパティ名として使用する。
    
    ```jsx
    // Instead of writing this
    const obj = { val: val, fn: fn };
    
    // You can write
    const obj = { val, fn };
    ```

---

# 組み込みオブジェクト

JavaScript engine に予め提供されているオブジェクト群。

windowオブジェクトのようにすでにインスタンス化してあり、そのまま使えるもの

手動でインスタンス化するもの

---

# Date

```jsx
let myVariable = new Date(); // Without parameters, current date(PC configuration) is made as instance.
let myVariable = new Date(); // Milisecond as parameter
let myVariable = new Date("YYYY-MM-DDTHH:mm:ss.sssTZD"); // 
let myVariable = new Date();
let myVariable = new Date
```

- 日付と時刻を表すオブジェクト。
- 日付と時刻を操作するメソッドを提供する。

1. 引数なし、現在時刻
2. 1970.01.01.0:00からのミリ秒
- GMT
- UTC
- JST

### 現在時刻

### 1970/1/1 0P.M

### YYYY-MM-DDTHH:mm:ss.sssTZD

### RFC2822

```jsx
const localTime = new Date(")
```

# メソッド

## 動的

| メソッド | 戻り値 | 説明 |
| --- | --- | --- |
| `getDate()` | `dateInt` | Dateオブジェクトの日を（整数で）返す。 |
| `getUTCDate()` | `dayInt` | Dateオブジェクトの曜日を（整数で）返す。0（日曜日）から6（土曜日）。 |
| `getDay()` | `dayInt` | Dateオブジェクトの曜日を（整数で）返す。 |
| `getMonth()` | `monthInt` | Dateオブジェクトの月を（整数で）返す。0（1月）から11（12月）。 |
| `getUTCMonth()` | `monthInt` | Dateオブジェクトの月を（UTC時刻の整数で）返す。 |
| `getFullYear()` | `yyyy` | Dateオブジェクトの年を4桁の数値で返す。 |
| `getUTCFullYear()` | `yyyy` | Dateオブジェクトの年をUTCで4桁の数値として返す。 |
| `getYear()` | `yearInt` | 年から1900を引いた値を返す（非推奨。代わりに`getFullYear()`を使用する）。 |
| `getHours()` | `hourInt` | Dateオブジェクトの時を（整数で）返す。 |
| `getUTCHours()` | `hourInt` | Dateオブジェクトの時をUTCで（整数で）返す。 |
| `getMinutes()` | `minuteInt` | Dateオブジェクトの分を（整数で）返す。 |
| `getUTCMinutes()` | `minuteInt` | Dateオブジェクトの分をUTCで（整数で）返す。 |
| `getSeconds()` | `minuteInt` | Dateオブジェクトの秒を（整数で）返す。 |
| `getUTCSeconds()` | `minuteInt` | Dateオブジェクトの秒をUTCで（整数で）返す。 |
| `getMilliseconds()` | `msInt` | Dateオブジェクトのミリ秒を（整数で）返す。 |
| `getUTCMilliseconds()` | `msInt` | Dateオブジェクトのミリ秒をUTCで（整数で）返す。 |
| `getTime()` | `ms` | Unixエポック（1970年1月1日）からのミリ秒数を返す。 |
| `getTimezoneOffset()` | `tzOffset` | UTCとローカル時刻との差を分単位で返す（例：JSTでは-540）。 |
| `toString()` | `datetimeStr` | Dateオブジェクトを文字列（ローカル時刻形式）として返す。 |
| `toISOString()` | `datetimeStr` | DateオブジェクトをISO8601形式の文字列として返す。 |
| `toJSON()` | `jsonStr` | DateオブジェクトをJSON文字列に変換する（`toISOString()`と同様）。 |
| `toDateString()` | `dateStr` | Dateオブジェクトを「Day Month Date Year」形式の文字列として返す。 |
| `toTimeString()` | `timeStr` | Dateオブジェクトの時刻部分を文字列として返す。 |
| `toLocaleString(locales, options)` | `datetimeStr` | Dateオブジェクトをローカライズされた文字列として返す。例：`(new Date()).toLocaleString("ja-JP", { timeZone: "UTC" })`の結果は「2021/5/4 10:53:40」となる。 |
| `toLocaleDateString(locales, options)` | `dateStr` | Dateオブジェクトの日付部分をローカライズされた文字列として返す。 |
| `toLocaleTimeString(locales, options)` | `timeStr` | Dateオブジェクトの時刻部分をローカライズされた文字列として返す。 |
| `toUTCString()` | `utcDatetimeStr` | DateオブジェクトをUTC形式の文字列に変換する。例：`(new Date("2021-05-04T02:35:00")).toUTCString()`の結果は「Mon, 03 May 2021 17:35:00 GMT」となる。 |

```jsx

```

## 静的

# メソッド

---

# RegExp

`/ab+c/`

**RegExp（正規表現）**
- テキストのパターンを定義するためのオブジェクト。
- パターンマッチングやテキスト操作の処理に使用される。

---

# Window（グローバル）

globalのため、`window`は書かないでもよい。

全てのWeb APIが格納されている。

---

# ラッパーオブジェクト

プリミティブ値は、単なる値のため、オブジェクトのようにメソッドなどは保持していない。ただ、プロパティが記述された場合は、そのプリミティブ値に対応するラッパーオブジェクトのメソッドやプロパティにアクセスできる。

 `String`オブジェクトとして宣言することも可能。

ラッパーオブジェクトで扱えるメソッドは、
