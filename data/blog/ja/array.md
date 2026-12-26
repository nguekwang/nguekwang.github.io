---
title: Array[コレクション]
genre: programming
---

実行可能：いいえ

1. 値の順序付きコレクションを格納するために用いられる特殊な型のオブジェクト。
2. 値のみ。オブジェクトはプロパティ（キーとバリュー）で格納する。
3. 値に対応した添え字（インデックス）が0から順に振られる。 
4. `Array` には任意の型のデータを追加できる。

# 初期化

`[ 1, 2, 3, 4, 5 ]`

## リテラル

```jsx
const myArray = [ "value1", "value2", "value3", ...];

// 空の配列を作ることも可能
const myEmptyArray = [];

// 配列の中に配列を入れることも可能
const myComplexArray = [
	[ "value00", "value01", "value02", ...],
	[ "value10", "value11", "value12", ...],
	[ "value20", "value21", "value22", ...],
	...
	[ "valueN0", "valueN1", "valueN2", ...] // No comma (`,`) is needed after the last array element.
]
```

## `new Array();`

### 引数が1つの場合

```jsx
const myArray = new Array(arrayLength);
```

### 引数が複数の場合

```jsx
const myArray = new Array("value0", "value1", "value2", ...);
```

# 操作

## 取得

多層階層を成した場合

### ドット記法

```jsx
myArray.property1
```

### ブラケット記法

```jsx
myArray["property1"]
```

### 配列の要素を取得する

```jsx
console.log(myArray[indexNumber]);
console.log(myEmptyArray);
console.log(myComplexArray[indexNumber][indexNumber]);
```

- 例
    
    ```jsx
    const fruits = ["banana", "orange", "grape"];
    
    console.log(fruits[0]);
    // "banana"
    
    console.log(fruits[1]);
    // "orange"
    
    console.log(fruits[2]);
    // "grape"
    ```
    

### 配列の全要素を取得する

```jsx
console.log(myArray);
```

- 例
    
    ```jsx
    const fruits = ["banana", "orange", "grape"];
    
    console.log(fruits);
    // 0: "banana"
    // 1: "orange"
    // 2: "grape"
    ```
    

## 編集（変更）

```jsx
console[indexNumber] = "newValue";
```

## 追加

```jsx
const myArray = [ "value0", "value1", "value2", ...];
myArray.push("newValue");
```

## 削除

# メソッド
