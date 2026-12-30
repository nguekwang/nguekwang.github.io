---
title: 命令的（Imperative）スタイルと宣言的（Declarative）スタイル
genre: programming
---

JavaScriptで宣言的（declarative）と命令的（imperative）なスタイルのコードを書く方法を示す。

## 命令的（Imperative）スタイル

命令的なスタイルでは、どのように実行するかに重点を置いている。手続き的にステップを記述する。

例えば、配列内のすべての数値を2倍にする場合：

```javascript
const numbers = [1, 2, 3, 4, 5];
const doubledNumbers = [];
for (let i = 0; i < numbers.length; i++) {
  doubledNumbers.push(numbers[i] * 2);
}
console.log(doubledNumbers);  // [2, 4, 6, 8, 10]
```

## 宣言的（Declarative）スタイル

宣言的なスタイルでは、「何を」行うかに重点を置き、処理の詳細（どのように）は隠されている。高レベルの抽象化を使用する。

上記と同じ処理を宣言的に書くと：

```javascript
const numbers = [1, 2, 3, 4, 5];
const doubledNumbers = numbers.map(num => num * 2);
console.log(doubledNumbers);  // [2, 4, 6, 8, 10]
```

`map` メソッドを使うことで、どのように処理するかではなく、何をしたいのかに集中している。

## 1 フィルタリング（配列の中で特定の条件に一致する要素を抽出）

### 命令的スタイル

命令的なスタイルでは、ループを使って条件を満たす要素を手動で収集する。

```javascript
const numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9];
const evenNumbers = [];
for (let i = 0; i < numbers.length; i++) {
  if (numbers[i] % 2 === 0) {
    evenNumbers.push(numbers[i]);
  }
}
console.log(evenNumbers);  // [2, 4, 6, 8]
```

### 宣言的スタイル

宣言的なスタイルでは、`filter` メソッドを使って条件を簡潔に記述する。

```javascript
const numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9];
const evenNumbers = numbers.filter(num => num % 2 === 0);
console.log(evenNumbers);  // [2, 4, 6, 8]
```

## 2 合計の計算

### 命令的スタイル

命令的スタイルでは、手動で加算を行う。

```javascript
const numbers = [1, 2, 3, 4, 5];
let sum = 0;
for (let i = 0; i < numbers.length; i++) {
  sum += numbers[i];
}
console.log(sum);  // 15
```

### 宣言的スタイル

宣言的スタイルでは、`reduce` メソッドを使って合計を計算する。

```javascript
const numbers = [1, 2, 3, 4, 5];
const sum = numbers.reduce((acc, num) => acc + num, 0);
console.log(sum);  // 15
```

## 3 配列の要素を並べ替え

### 命令的スタイル

命令的スタイルでは、手動で並べ替えのアルゴリズムを実装する必要がある（例えばバブルソートなど）。

```javascript
const numbers = [5, 2, 9, 1, 5, 6];
for (let i = 0; i < numbers.length - 1; i++) {
  for (let j = 0; j < numbers.length - 1 - i; j++) {
    if (numbers[j] > numbers[j + 1]) {
      let temp = numbers[j];
      numbers[j] = numbers[j + 1];
      numbers[j + 1] = temp;
    }
  }
}
console.log(numbers);  // [1, 2, 5, 5, 6, 9]
```

### 宣言的スタイル

宣言的スタイルでは、`sort` メソッドを使って簡単に並べ替える。

```javascript
const numbers = [5, 2, 9, 1, 5, 6];
const sortedNumbers = numbers.sort((a, b) => a - b);
console.log(sortedNumbers);  // [1, 2, 5, 5, 6, 9]
```

## 4 配列の要素を文字列に結合

### 命令的スタイル

命令的スタイルでは、文字列を手動で連結する。

```javascript
const words = ["Hello", "world", "from", "JavaScript"];
let sentence = "";
for (let i = 0; i < words.length; i++) {
  sentence += words[i] + " ";
}
console.log(sentence.trim());  // "Hello world from JavaScript"
```

### 宣言的スタイル

宣言的スタイルでは、`join` メソッドを使って簡潔に記述する。

```javascript
const words = ["Hello", "world", "from", "JavaScript"];
const sentence = words.join(" ");
console.log(sentence);  // "Hello world from JavaScript"
```

これらの例を通して、命令的スタイルが詳細な手続きに焦点を当て、宣言的スタイルが「何をしたいか」に焦点を当てていることがわかる。
