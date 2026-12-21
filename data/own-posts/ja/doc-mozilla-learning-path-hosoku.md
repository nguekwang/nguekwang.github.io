---
title: doc-mozilla-learning-path の補足
genre: programming
---

[doc-mozilla-learning-path](../doc-mozilla-learning-path/) の書きかけの部分を補う記事である。元の記事は書いたときのまま残している。元の記事の「関数自体を変数として定義することができる」は【未完了】のままで、関数ファクトリの説明が空になっている。

## 第一級関数

JavaScript の関数は、数や文字列と同じ「値」として扱える。これを第一級関数 (first-class function) と呼ぶ。値なので、次の3つができる。

1. 変数に入れる (元の記事の `let greet = function () { ... }`)
2. 他の関数に引数として渡す (元の記事の `executeFunction(greet)`)
3. 他の関数の返り値として返す (元の記事の例では空になっていたところ)

## 関数を返り値として返す

```js
function makeAdder(x) {
  return function (y) {
    return x + y;
  };
}

const add5 = makeAdder(5);
console.log(add5(2)); // 7
```

`makeAdder(5)` を呼ぶと、「受け取った数に5を足す関数」が返ってくる。

## 関数ファクトリ

上の `makeAdder` のように、設定を受け取って、その設定を覚えた関数を作って返す関数を、関数ファクトリと呼ぶ。同じ形の関数を、設定だけ変えて何個でも作れる。

```js
const add10 = makeAdder(10);
console.log(add5(1)); // 6
console.log(add10(1)); // 11
```

元の記事のクロージャの例 `createGreeter` も、挨拶の言葉を受け取って関数を返す関数ファクトリである。

## クロージャとの関係

`add5` が呼ばれるときには `makeAdder` の実行は終わっているのに、`x` の値5を覚えている。関数は、作られた場所の外側の変数への参照を持ち続けるからである。この「関数と、それが作られた場所の変数の組」をクロージャと呼ぶ。関数ファクトリは、クロージャを使って設定を覚えさせている。

## 出典

- [MDN: 第一級関数](https://developer.mozilla.org/ja/docs/Glossary/First-class_Function)
- [MDN: クロージャ](https://developer.mozilla.org/ja/docs/Web/JavaScript/Guide/Closures)
