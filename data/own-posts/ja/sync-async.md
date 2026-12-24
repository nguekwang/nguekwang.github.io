---
title: Synchronous and Asynchronous processing
genre: programming
---

# Thread

フローチャートにおいて、ある試行において実際にたどった処理のこと。
Here are the transcriptions of the three images:

ブラウザ上で JavaScript のコードが実行されるスレッドは、メインスレッドと呼びます。メインスレッドは、あくまで1つのスレッド（シングルスレッド）のため、並列してコードを実行することはありません。
そのため、メインスレッド上で JavaScript のコードが実行される場合には、必ず実行中の処理の完了を待ってから次の処理が実行されるという決まりがあります（図13.2）。また、1つの処理を複数のスレッドに分けて実行することをマルチスレッドと呼びます。マルチスレッドは並列処理とも呼ばれ、C/C++ や Java などのプログラミング言語で記述できます。

スレッドとは、プログラムの開始から終了までの一連の処理の流れのことです。JavaScript のコードは JavaScript エンジンによって1行ずつ実行されていきますが、その処理の開始から終了までを一本の糸のように表すことができることを「1つのスレッドでコードが実行されている」と表現します（図13.1）。

[The image also contains a flowchart diagram showing:]
- プログラム (Program) section with code:
  ```
  console.log( "処理A" );
  
  if( true ) {
      console.log( "処理B" );
  } else {
      console.log( "処理C" );
  }
  
  console.log( "処理D" );
  ```

- A flowchart showing the execution flow from 開始 (start) through 処理A, 処理B, 処理C, 処理D to 終了 (end), with an if文 (if statement) decision diamond and a note box stating "スレッド：プログラムの実行の流れは一本の糸のように表すことができる" (Thread: The execution flow of a program can be represented like a single thread)

# Synchrouns

# Asynchrouns

## Synchronous and Asynchronous processing の補足

[Synchronous and Asynchronous processing](../sync-async/) の書きかけの部分を補う記事である。元の記事は書いたときのまま残している。元の記事の見出しは Synchrouns と Asynchrouns と書いてあるが、正しい綴りは Synchronous と Asynchronous である。

## 同期処理 (Synchronous)

同期処理は、コードを上から順に1つずつ実行し、今の処理が終わるまで次の処理を始めない実行のしかたである。元の記事のとおり、ブラウザの JavaScript はメインスレッド1本で動くので、時間のかかる処理を同期で書くと、その間は画面の描画やクリックへの反応も止まる。

```js
console.log("処理A");
const start = Date.now();
while (Date.now() - start < 3000) {} // 3秒間メインスレッドを占有する
console.log("処理B"); // 3秒後に出る。その間ページは固まる
```

## 非同期処理 (Asynchronous)

非同期処理は、時間のかかる処理の完了を待たずに次の処理へ進み、完了したときに続きの処理を呼んでもらう実行のしかたである。スレッドは1本のままで、待ち時間の間に他の処理を進められる。

```js
console.log("処理A");
setTimeout(() => {
  console.log("処理C"); // 1秒後に呼ばれる
}, 1000);
console.log("処理B"); // 処理Cより先に出る
```

出力の順番は 処理A、処理B、処理C になる。

## 1本のスレッドで非同期が動く仕組み

- 呼び出し中の関数は、コールスタックに積まれて順に実行される。
- `setTimeout` やネットワークの通信などの待ちは、ブラウザの側 (JavaScript エンジンの外) が引き受ける。
- 待ちが終わると、続きの関数がキュー (タスクキュー) に入る。
- イベントループが、コールスタックが空になるたびにキューから1つ取り出して実行する。
- `Promise` の `then` などは、通常のタスクより先に処理されるマイクロタスクキューに入る。

このため、非同期の続きは、今動いている同期のコードがすべて終わってからでないと動かない。

## 非同期処理の書き方

| 書き方 | 例 |
| --- | --- |
| コールバック関数 | `setTimeout(() => { ... }, 1000)` |
| Promise | `fetch(url).then((res) => res.json())` |
| async と await | `const res = await fetch(url)` |

```js
async function load(url) {
  const res = await fetch(url); // 完了するまでこの関数の続きだけが待つ
  return res.json();
}
```

`await` は、その関数の続きだけを止める。メインスレッド全体は止めない。

## 出典

- [MDN: 非同期 JavaScript 入門](https://developer.mozilla.org/ja/docs/Learn_web_development/Extensions/Async_JS/Introducing)
- [MDN: JavaScript の実行モデル](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Execution_model)
- [MDN: async function](https://developer.mozilla.org/ja/docs/Web/JavaScript/Reference/Statements/async_function)
