---
title: 例外処理
---

> 些細なエラーによってシステム全体が停止してしまうという不幸な事態を防ぐために行う。

```jsx
try {
	// もし例外が発生した場合、エラーの内容が`catch`の引数にnon-primitive dataとして格納される。
	// 複数行の処理の場合、エラー(regardless of explicit/implicit error)が起きた行以降の処理はされない。
} catch(exceptionIdentifier) {
	// Tryブロックで例外が発生した時に行う処理
	// Tryブロックで生じた例外の内容`exceptionIdentifier`はコンソールに表示するなりDOMに書くなり自由に使える。
	// また、Objectなのでエラーコードの特定の内容だけ取得することもできる
} finally {
	// この時、「例外識別子」というnon-primitive typeのデータが渡される。
}
```

処理の実行

`try`内の処理が成功した場合

1. `finally`内の処理が実行される
2. `throw Identifier;`により明示的に例外を発生させる。
    1. このとき、Identifierはエラーオブジェクトを取得する

`try`内の処理が失敗した場合

1. `exceptionIdentifier`がエラーメッセージを非プリミティブなデータとして受け取る
2. `catch`内の処理が実行される
3. `finally`内の処理が実行される

```mermaid
graph LR
    Start((Start))
    TryStep["Proceed to the next step in the try block"]
    ExceptionOccurred{"Exception occurred?"}
    EndOfTry{"End of try block?"}
    CatchBlock["Execute catch block"]
    FinallyBlock["Execute finally block"]
    End((End))

    Start --> TryStep
    TryStep --> ExceptionOccurred
    ExceptionOccurred -- Yes --> CatchBlock
    ExceptionOccurred -- No --> EndOfTry
    CatchBlock --> FinallyBlock
    EndOfTry -- Yes --> FinallyBlock
    EndOfTry -- No --> TryStep
    FinallyBlock --> End

```

`throw`

- JavaScriptでは、`throw`を使うことで、開発者が意図的に例外を発生させることができる。
    
    ```jsx
    function test() {
        console.log("Before throwing an error");
        throw new Error("This is an error thrown outside of a try block.");
        console.log("This line will never be executed.");
    }
    
    test();
    console.log("This line will also not be executed.");
    
    // Before throwing an error
    // Uncaught Error: This is an error thrown outside of a try block.
    ```
    
    `throw`が`try`の外にある場合、その後に続くデータがエラーメッセージとして表示される。`throw`の後にはどのような型のデータでも置くことができる。
    
- `try`内で`throw`の後に置かれた識別子（データ型を問わない）は、`catch`内の処理の引数として渡される。
    
    `throw`の後には`Error`オブジェクトを置くこともできる。
    
    ```jsx
    try {
    	throw errorValue;
    } catch(error){
    		// `error` can be used as variable/constant with value `errorValue`
    }
    ```
    

`try`内の処理が成功した場合

`try`内の処理が失敗した場合

- 例
    
    ```jsx
    try {
        const num = "3";
    
        if(typeof num !=="number"){
            throw "numは数値じゃないみたいじゃのぉ";
        }
        console.log(`${num}x5=${num*5}`);
    } catch(error){
        console.error(error);
    }
    
    // numは数値じゃないみたいじゃのぉ
    // undefined
    ```
    
    > 上記のコードでは、文字列に数値を掛けることはできないため、`console.log()`が例外を返す。
    > 
    
    ```jsx
    try {
        const num = 3;
    
        if(typeof num !=="number"){
            throw "numは数値じゃないみたいじゃのぉ";
        }
        console.log(`${num}x5=${num*5}`);
    } catch(error){
        console.error(error);
    }
    
    // 3x5=15
    // undefined
    ```
    
    > 上記のコードでは、`console.log()`は成功した。
    >
