---
title: 初期化
genre: programming
---

```jsx
class MyClass {
	constructor(myInput1, myInput2, myInput3){
		this.myKey1 = myInput1;
		this.mykey2 = myInput2;
		this.mykey3 = myInput3;
	}
	myMethod(myParam1, myParam2, myParam3){
		// Processing
	}
}
```

### クラスを使わない場合

```jsx
const John = {
	name: "John",
	password: "John-pwd", 
	age: 19, 
	login(){
		console.log(`Login[${this.username}/${this.password}]`);
	}
}

const Alice = {
	name: "Alice",
	password: "Alice-pwd", 
	age: 22,
	login(){
		console.log(`Login[${this.username}/${this.password}]`);
	}
}
```

### クラスを使う場合

```jsx
class User {
	constructor(username, password){
		this.username = username;
		this.password = password;
		this.age = age;
	}
	
	login(){
		console.log(`Login[${this.username}/${this.password}`]);
	}
}

const John = new User("John", "John-pwd", 19);
const Alice = new User("Alice", "Alice=pwd", 22);
```

コードの重複部分が排除され、保守が容易になる。

オブジェクトの生成を容易にする。

# インスタンス化

```jsx
// With inputs
const myInstanceObject = new MyClass(input1, input2, input3, ..., inputN);

// No inputs
const myInstanceObject = new MyClass;
```

1. `new` を付けることで、`constructor` が実行される。
2. `constructor` 関数の実行後、`this` が `new` 演算子の出力として返される。
3. コンストラクタ
    1. `this.prop`
    2. console.log(obj.prop);
