---
title: Object[Collection]
genre: programming
---

Executable: No

Object: A container for key-value pairs.

`{
    key0: "value0",
    key1: "value1",
    key2: "value2",
    ...
    keyN: "valueN"
}`

- The base type for all non-primitive data types.
- It can store collections of data and more complex entities.

- Memory
    
    変数を管理する入れ物のようなもの。変数宣言では変数ごとに値の場所（アドレス）を管理していた。オブジェクトでは複数の値を一つのまとまり（構造体）として管理できる。
    
    

### Object

- **Initialize(Define)**
    
    To use object, we need to initialize(enable function available) object.
    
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
    
    
    As for key name, we don’t necessarily encompass with quotes as long as it conforms to valid identifier naming rules
    
    ```jsx
    let person = {
      "full name": "Alice Smith", // Spaces require quotes
      "age#": 25, // Special characters require quotes
      "1stLanguage": "English" // Starting with a number requires quotes
    };
    ```
    
- **Obtain(Display)**
    
    ```jsx
    console.log(myObject.myKey1);
    console.log(myObject["myKey1"]);
    ```
    
    
    - Notation
        
        Property names (keys) are typically treated as strings, even though they are not explicitly written with quotes in this object literal syntax.
        
        変数・定数をオブジェクトの中のキーに組み込む、或いはプロパティの指定に変数を使用する場合は**Bracket notation**を、他の場合は簡潔に書ける**Dot notation**で書ける。
        
        ES6から
        
- **Edit(Change)**
    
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
    
    
- **Add**
    
    ```jsx
    myObject.newKey = "newValue";
    myObject["newKey"] = "newValue";
    
    console.log(myObject);
    console.log(myObject.myKey1);
    console.log(myObject["myKey1"]);
    ```
    
    
- **Delete**
    
    ```jsx
    delete myObject.myKey1;
    delete myObject["myKey1"];
    
    console.log(myObject);
    console.log(myObject.myKey1);
    console.log(myObject["myKey1"]);
    ```
    
    
    

### Method(Subset of Object)

- **Initialize(Define)**
    
    ```jsx
    let myObject = {
    	myFunction: function([parameter]){
    		// Processing
    	}
    };
    ```
    
- **Execute**
    
    ```jsx
    myObject.myFunction("parameter");
    ```
    
- **Edit(Change)**
    
    ```jsx
    myObject.myFunction = function(){};
    ```
    
- **Add**
    
    ```jsx
    myObject.newFunction = function(){};
    ```
    
- **Delete**
    
    ```jsx
    delete myObject.myFunction;
    delete myObject["myFunction"];
    ```
    

---

- Omitted Syntax(Although available from ES6, it is rarely used)
    1. You can omit operator `function`
    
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
    
    1. Use identifiers (variable names or constant names) directly as property names.
    
    ```jsx
    // Instead of writing this
    const obj = { val: val, fn: fn };
    
    // You can write
    const obj = { val, fn };
    ```

---

# Built-in object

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

- An object that represents dates and times.
- Provides methods to manipulate date and time.

1. 引数なし、現在時刻
2. 1970.01.01.0:00からのミリ秒
- GMT
- UTC
- JST

### Present time

### 1970/1/1 0P.M

### YYYY-MM-DDTHH:mm:ss.sssTZD

### RFC2822

```jsx
const localTime = new Date(")
```

# Method

## Dynamic

| Method | Return Value | Description |
| --- | --- | --- |
| `getDate()` | `dateInt` | Returns the day of the Date object (as an integer). |
| `getUTCDate()` | `dayInt` | Returns the day of the week of the Date object (as an integer). 0 (Sunday) to 6 (Saturday). |
| `getDay()` | `dayInt` | Returns the day of the week of the Date object (as an integer). |
| `getMonth()` | `monthInt` | Returns the month of the Date object (as an integer). 0 (January) to 11 (December). |
| `getUTCMonth()` | `monthInt` | Returns the month of the Date object (as an integer in UTC time). |
| `getFullYear()` | `yyyy` | Returns the year of the Date object as a 4-digit number. |
| `getUTCFullYear()` | `yyyy` | Returns the year of the Date object in UTC as a 4-digit number. |
| `getYear()` | `yearInt` | Returns the year minus 1900 (deprecated; use `getFullYear()` instead). |
| `getHours()` | `hourInt` | Returns the hours of the Date object (as an integer). |
| `getUTCHours()` | `hourInt` | Returns the hours of the Date object in UTC (as an integer). |
| `getMinutes()` | `minuteInt` | Returns the minutes of the Date object (as an integer). |
| `getUTCMinutes()` | `minuteInt` | Returns the minutes of the Date object in UTC (as an integer). |
| `getSeconds()` | `minuteInt` | Returns the seconds of the Date object (as an integer). |
| `getUTCSeconds()` | `minuteInt` | Returns the seconds of the Date object in UTC (as an integer). |
| `getMilliseconds()` | `msInt` | Returns the milliseconds of the Date object (as an integer). |
| `getUTCMilliseconds()` | `msInt` | Returns the milliseconds of the Date object in UTC (as an integer). |
| `getTime()` | `ms` | Returns the number of milliseconds since the Unix Epoch (January 1, 1970). |
| `getTimezoneOffset()` | `tzOffset` | Returns the difference in minutes between the UTC and local time (e.g., JST: -540). |
| `toString()` | `datetimeStr` | Returns the Date object as a string (local time format). |
| `toISOString()` | `datetimeStr` | Returns the Date object as a string in ISO8601 format. |
| `toJSON()` | `jsonStr` | Converts the Date object to a JSON string (similar to `toISOString()`). |
| `toDateString()` | `dateStr` | Returns the Date object as a string in the "Day Month Date Year" format. |
| `toTimeString()` | `timeStr` | Returns the time portion of the Date object as a string. |
| `toLocaleString(locales, options)` | `datetimeStr` | Returns the Date object as a localized string. Example: `(new Date()).toLocaleString("ja-JP", { timeZone: "UTC" })` results in "2021/5/4 10:53:40". |
| `toLocaleDateString(locales, options)` | `dateStr` | Returns the date portion of the Date object as a localized string. |
| `toLocaleTimeString(locales, options)` | `timeStr` | Returns the time portion of the Date object as a localized string. |
| `toUTCString()` | `utcDatetimeStr` | Converts the Date object to a string in UTC format. Example: `(new Date("2021-05-04T02:35:00")).toUTCString()` results in "Mon, 03 May 2021 17:35:00 GMT". |

```jsx

```

## Static

# Method

---

# RegExp

`/ab+c/`

**RegExp (Regular Expression)**
- An object for defining patterns in text.
- Used for pattern matching and text manipulation tasks.

---

# Window(global)

globalのため、`window`は書かないでもよい。

全てのWeb APIが格納されている。

---

# Wrapper Object

プリミティブ値は、単なる値のため、オブジェクトのようにメソッドなどは保持していない。ただ、プロパティが記述された場合は、そのプリミティブ値に対応するラッパーオブジェクトのメソッドやプロパティにアクセスできる。

 `String`オブジェクトとして宣言することも可能。

ラッパーオブジェクトで扱えるメソッドは、
